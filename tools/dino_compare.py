#!/usr/bin/env python3
"""dino_compare.py — リファレンス vs レンダーの定量比較パイプライン。

ef OP『悠久の翼』フレームパーフェクト再現プロジェクト用。
目視ではなく複数指標で「どれだけ再現できているか」を測る。目標は
kota の指示により再現率 100%（完全一致）。

指標（すべてペアごと）:
  1. DINOv2 グローバル特徴コサイン類似度（%）… headline 再現率
     再現率% = max(0, cos) * 100
  2. DINOv2 パッチグリッド類似度（ヒートマップ相当の数値グリッド＋最悪パッチ位置）
  3. CLIP 画像特徴コサイン類似度（%）… DINO と別系統の意味的類似度
  4. LPIPS（知覚的距離、0 が完全一致。1-LPIPS も併記）
  5. SSIM（構造的類似度、1 が完全一致）
  6. PSNR（dB、高いほど一致。同一画像では inf）
  7. 平均輝度差（Rec.709 luma の平均値の差、0-255 スケール。絶対値＋符号付き）
  8. 色ヒストグラム相関（RGB 各 64bin の相関の平均、1 が完全一致）

使い方:
  # 1フレーム対
  venv/bin/python dino_compare.py --ref frames/frame_000155.jpg \
      --render production/C002/renders/key_F155.png --frame 155 \
      --out results/C002_F155.json
  # 複数ペア（モデルは1回だけロードして使い回す）
  venv/bin/python dino_compare.py --pair REF.jpg RENDER.png --pair REF2 RENDER2
  # カット指定（render=production/<CUT>/renders/key_F<frame>.png,
  #             ref=frames/frame_<frame:06d>.jpg）
  venv/bin/python dino_compare.py --cut C002:155,163,165 --out results/C002.json
  # ローカルに置いたモデルを使う場合（HF キャッシュが使えない時など）
  venv/bin/python dino_compare.py --cut C002:155 \
      --dino-model tools/models/dinov2-small \
      --clip-model tools/models/clip-vit-base-patch32
  # ヒートマップ PNG も出す場合（既定では出さない。数値グリッドは常に JSON に入る）
  venv/bin/python dino_compare.py --cut C002:155 --heatmap-dir results/heatmaps

堅牢性の方針:
  - モデルは遅延ロード（lazy）され、指標ごとに try/except する。
    1つのモデルが読めなくても他の指標は動く。
  - モデル未取得でダウンロードに失敗した指標は「未測定」としてスキップし、
    SSIM / PSNR / 輝度 / ヒストグラムだけでも結果を出す。
    JSON の各指標には status（ok / skipped / failed）と error が入る。
  - 共有 CPU（1.5 コア・Blender レンダーと並走）への配慮として
    torch スレッド数は既定 2（--threads で変更可）。

モデル: facebook/dinov2-small / openai/clip-vit-base-patch32 / LPIPS alex。
初回は ~/.cache にダウンロードされる。CPU 推論。
"""

import argparse
import json
import math
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import torch
import torch.nn.functional as F
from PIL import Image

BASE = Path(__file__).resolve().parent.parent  # ~/workspace/mv-ef-op
FRAMES_DIR = BASE / "frames"
PRODUCTION_DIR = BASE / "production"
TOOL_VERSION = "1.1.0"

DEFAULT_DINO_MODEL = "facebook/dinov2-small"
DEFAULT_CLIP_MODEL = "openai/clip-vit-base-patch32"
DEFAULT_LPIPS_NET = "alex"

# DINOv2 入力サイズ（14 の倍数、16:9 近似）。グリッドは 21 行 x 37 列。
DINO_W, DINO_H = 518, 294
PATCH = 14
# LPIPS 入力サイズ（16:9）。
LPIPS_W, LPIPS_H = 512, 288
# 画素系指標（SSIM/PSNR/輝度/ヒストグラム）の共通サイズ。CPU 負荷軽減のため縮小。
PIXEL_W, PIXEL_H = 960, 540

IMAGENET_MEAN = torch.tensor([0.485, 0.456, 0.406]).view(1, 3, 1, 1)
IMAGENET_STD = torch.tensor([0.229, 0.224, 0.225]).view(1, 3, 1, 1)


# ---------------------------------------------------------------- models
class Models:
    """DINOv2 / CLIP / LPIPS を必要になった時だけ1回ロードする。

    各モデルの状態は self.status に記録される:
    loaded / skipped / failed（error 付き）/ not_attempted。
    """

    def __init__(self, dino_model=DEFAULT_DINO_MODEL,
                 clip_model=DEFAULT_CLIP_MODEL, lpips_net=DEFAULT_LPIPS_NET,
                 threads=2, offline=False,
                 skip_dino=False, skip_clip=False, skip_lpips=False):
        torch.set_num_threads(threads)
        try:
            torch.set_num_interop_threads(1)
        except RuntimeError:
            pass
        self.dino_model = dino_model
        self.clip_model = clip_model
        self.lpips_net = lpips_net
        self.offline = offline
        self.skip = {"dino": skip_dino, "clip": skip_clip, "lpips": skip_lpips}
        self._dino = None
        self._clip = None
        self._clip_proc = None
        self._lpips = None
        self.status = {
            "dino": {"model": dino_model,
                     "status": "skipped" if skip_dino else "not_attempted"},
            "clip": {"model": clip_model,
                     "status": "skipped" if skip_clip else "not_attempted"},
            "lpips": {"model": f"lpips:{lpips_net}",
                      "status": "skipped" if skip_lpips else "not_attempted"},
        }

    def _load_kwargs(self):
        return {"local_files_only": True} if self.offline else {}

    # -- DINOv2 ------------------------------------------------------------
    def dino(self):
        if self._dino is not None:
            return self._dino
        if self.skip["dino"]:
            return None
        try:
            from transformers import AutoModel

            print(f"[load] DINOv2: {self.dino_model} ...", file=sys.stderr)
            model = AutoModel.from_pretrained(self.dino_model,
                                              **self._load_kwargs()).eval()
            self._dino = model
            self.status["dino"]["status"] = "loaded"
            return model
        except Exception as e:  # noqa: BLE001
            self.status["dino"] = {
                "model": self.dino_model, "status": "failed",
                "error": f"{type(e).__name__}: {e}",
            }
            print(f"[warn] DINOv2 のロードに失敗: {e}", file=sys.stderr)
            return None

    # -- CLIP ---------------------------------------------------------------
    def clip(self):
        if self._clip is not None:
            return self._clip, self._clip_proc
        if self.skip["clip"]:
            return None, None
        try:
            from transformers import CLIPModel, CLIPProcessor

            print(f"[load] CLIP: {self.clip_model} ...", file=sys.stderr)
            model = CLIPModel.from_pretrained(self.clip_model,
                                              **self._load_kwargs()).eval()
            proc = CLIPProcessor.from_pretrained(self.clip_model,
                                                 **self._load_kwargs())
            self._clip, self._clip_proc = model, proc
            self.status["clip"]["status"] = "loaded"
            return model, proc
        except Exception as e:  # noqa: BLE001
            self.status["clip"] = {
                "model": self.clip_model, "status": "failed",
                "error": f"{type(e).__name__}: {e}",
            }
            print(f"[warn] CLIP のロードに失敗: {e}", file=sys.stderr)
            return None, None

    # -- LPIPS --------------------------------------------------------------
    def lpips(self):
        if self._lpips is not None:
            return self._lpips
        if self.skip["lpips"]:
            return None
        try:
            import lpips

            print(f"[load] LPIPS ({self.lpips_net}) ...", file=sys.stderr)
            model = lpips.LPIPS(net=self.lpips_net, verbose=False).eval()
            self._lpips = model
            self.status["lpips"]["status"] = "loaded"
            return model
        except Exception as e:  # noqa: BLE001
            self.status["lpips"] = {
                "model": f"lpips:{self.lpips_net}", "status": "failed",
                "error": f"{type(e).__name__}: {e}",
            }
            print(f"[warn] LPIPS のロードに失敗: {e}", file=sys.stderr)
            return None


# ---------------------------------------------------------------- helpers
def load_rgb(path: Path) -> Image.Image:
    return Image.open(path).convert("RGB")


def dino_features(models: Models, img: Image.Image):
    """(CLS ベクトル, パッチグリッド [rows, cols, dim]) を返す。"""
    im = img.resize((DINO_W, DINO_H), Image.LANCZOS)
    x = torch.from_numpy(np.asarray(im).copy()).permute(2, 0, 1).float().unsqueeze(0) / 255.0
    x = (x - IMAGENET_MEAN) / IMAGENET_STD
    with torch.no_grad():
        out = models.dino()(pixel_values=x)
    tokens = out.last_hidden_state[0]  # [1+N, dim]
    cls = tokens[0]
    rows, cols = DINO_H // PATCH, DINO_W // PATCH
    patches = tokens[1:]
    if patches.shape[0] != rows * cols:
        raise RuntimeError(
            f"patch token 数が想定と違う: got {patches.shape[0]}, expected {rows*cols}"
        )
    grid = patches.reshape(rows, cols, -1)
    return cls, grid


def clip_feature(models: Models, img: Image.Image) -> torch.Tensor:
    model, proc = models.clip()
    inp = proc(images=img, return_tensors="pt")
    with torch.no_grad():
        out = model.get_image_features(pixel_values=inp["pixel_values"])
    # transformers 5.x では get_image_features が BaseModelOutputWithPooling を
    # 返す（旧版はテンソル）。pooler_output が射影済みの画像埋め込み。
    # （正規化はされていないので、コサイン類似度用に単位ベクトル化する）
    if isinstance(out, torch.Tensor):
        feat = out
    elif hasattr(out, "pooler_output") and out.pooler_output is not None:
        feat = out.pooler_output
    elif isinstance(out, (tuple, list)):
        feat = out[1]
    elif hasattr(out, "image_embeds"):
        feat = out.image_embeds
    else:
        raise RuntimeError(f"CLIP の出力形式が想定外: {type(out)}")
    feat = feat / feat.norm(p=2, dim=-1, keepdim=True)
    return feat[0]


def lpips_distance(models: Models, ref: Image.Image, ren: Image.Image) -> float:
    def to_tensor(im: Image.Image) -> torch.Tensor:
        im = im.resize((LPIPS_W, LPIPS_H), Image.LANCZOS)
        x = torch.from_numpy(np.asarray(im).copy()).permute(2, 0, 1).float().unsqueeze(0)
        return x / 127.5 - 1.0

    with torch.no_grad():
        return float(models.lpips()(to_tensor(ref), to_tensor(ren)))


def pixel_metrics(ref: Image.Image, ren: Image.Image):
    """SSIM / PSNR / 輝度差 / 色ヒストグラム相関。960x540 に揃えて測る。"""
    from skimage.metrics import peak_signal_noise_ratio, structural_similarity

    a = np.asarray(ref.resize((PIXEL_W, PIXEL_H), Image.LANCZOS))
    b = np.asarray(ren.resize((PIXEL_W, PIXEL_H), Image.LANCZOS))
    out = {}

    try:
        ssim = structural_similarity(a, b, channel_axis=-1, data_range=255)
        out["ssim"] = {"value": round(float(ssim), 4), "status": "ok"}
    except Exception as e:  # noqa: BLE001
        out["ssim"] = {"value": None, "status": "failed", "error": str(e)}

    try:
        psnr = peak_signal_noise_ratio(a, b, data_range=255)
        out["psnr_db"] = {"value": None if math.isinf(psnr) else round(float(psnr), 2),
                          "status": "ok", "infinite": bool(math.isinf(psnr))}
    except Exception as e:  # noqa: BLE001
        out["psnr_db"] = {"value": None, "status": "failed", "error": str(e)}

    try:
        w = np.array([0.2126, 0.7152, 0.0722])  # Rec.709 luma
        ya = a.astype(np.float64) @ w
        yb = b.astype(np.float64) @ w
        diff = yb - ya
        out["luminance_diff"] = {
            "mean_abs": round(float(np.mean(np.abs(diff))), 2),
            "mean_signed_render_minus_ref": round(float(np.mean(diff)), 2),
            "ref_mean": round(float(ya.mean()), 2),
            "render_mean": round(float(yb.mean()), 2),
            "unit": "0-255 scale",
            "status": "ok",
        }
    except Exception as e:  # noqa: BLE001
        out["luminance_diff"] = {"value": None, "status": "failed", "error": str(e)}

    try:
        corrs = []
        for c in range(3):
            ha, _ = np.histogram(a[..., c], bins=64, range=(0, 256))
            hb, _ = np.histogram(b[..., c], bins=64, range=(0, 256))
            ha = ha.astype(np.float64)
            hb = hb.astype(np.float64)
            if ha.sum() == 0 or hb.sum() == 0:
                corrs.append(0.0)
                continue
            cc = np.corrcoef(ha / ha.sum(), hb / hb.sum())[0, 1]
            corrs.append(0.0 if np.isnan(cc) else float(cc))
        out["hist_corr"] = {
            "value": round(float(np.mean(corrs)), 4),
            "per_channel_rgb": [round(c, 4) for c in corrs],
            "status": "ok",
        }
    except Exception as e:  # noqa: BLE001
        out["hist_corr"] = {"value": None, "status": "failed", "error": str(e)}

    return out


def heatmap_image(sim_map: np.ndarray, out_path: Path, ren: Image.Image):
    """類似度マップ [rows, cols] (0..1想定) をヒートマップ化して保存。
    赤=低類似（悪い）, 緑=高類似（良い）。本体ヒートマップと、
    レンダーへ半透明重ねした overlay の2枚を出す。"""
    rows, cols = sim_map.shape
    norm = np.clip(sim_map, 0.0, 1.0)
    # 簡易カラーマップ: 0→赤, 0.5→黄, 1→緑
    r = np.where(norm < 0.5, 1.0, 2.0 - 2.0 * norm)
    g = np.where(norm < 0.5, 2.0 * norm, 1.0)
    b = np.zeros_like(norm)
    rgb = (np.stack([r, g, b], axis=-1) * 255).astype(np.uint8)
    hm = Image.fromarray(rgb).resize(ren.size, Image.NEAREST)
    hm.save(out_path)
    overlay = Image.blend(ren, hm, 0.45)
    overlay_path = out_path.with_name(out_path.stem + "_overlay" + out_path.suffix)
    overlay.save(overlay_path)
    return out_path, overlay_path


# ---------------------------------------------------------------- compare
def compare_pair(models: Models, ref_path: Path, ren_path: Path,
                 heatmap_dir: Path | None, label: str):
    """1対の画像を全指標で比較する。各指標は独立に try/except され、
    失敗した指標は status=failed/skipped で記録され、他は続行する。"""
    t0 = time.time()
    ref = load_rgb(ref_path)
    ren = load_rgb(ren_path)
    resized = False
    if ren.size != ref.size:
        ren = ren.resize(ref.size, Image.LANCZOS)
        resized = True

    metrics = {}
    unmeasured = []

    # --- 画素系（常に測定）---
    metrics.update(pixel_metrics(ref, ren))

    # --- DINOv2（グローバル＋パッチグリッド）---
    if models.skip["dino"]:
        metrics["dino_global_cos"] = {"value": None, "status": "skipped"}
        metrics["reproduction_rate_pct"] = {"value": None, "status": "skipped"}
        metrics["dino_patch"] = {"status": "skipped"}
        unmeasured += ["dino_global_cos", "reproduction_rate_pct", "dino_patch"]
    else:
        try:
            ref_cls, ref_grid = dino_features(models, ref)
            ren_cls, ren_grid = dino_features(models, ren)
            dino_global = float(F.cosine_similarity(ref_cls, ren_cls, dim=0))
            metrics["dino_global_cos"] = {"value": round(dino_global, 4),
                                          "status": "ok"}
            metrics["reproduction_rate_pct"] = {
                "value": round(max(0.0, dino_global) * 100, 2),
                "definition": "max(0, dino_global_cos) * 100",
                "status": "ok",
            }
            patch_cos = F.cosine_similarity(
                ref_grid.reshape(-1, ref_grid.shape[-1]),
                ren_grid.reshape(-1, ren_grid.shape[-1]),
                dim=-1,
            ).reshape(ref_grid.shape[0], ref_grid.shape[1])
            sim_map = patch_cos.numpy()
            rows, cols = sim_map.shape
            worst_idx = int(np.argmin(sim_map))
            worst_rc = (worst_idx // cols, worst_idx % cols)
            worst_val = float(sim_map[worst_rc])
            # 最悪パッチのおおよそのピクセル領域（元画像座標）
            W, H = ref.size
            px = (
                int(worst_rc[1] * W / cols),
                int(worst_rc[0] * H / rows),
                int((worst_rc[1] + 1) * W / cols),
                int((worst_rc[0] + 1) * H / rows),
            )
            patch_entry = {
                "mean": round(float(sim_map.mean()), 4),
                "min": round(worst_val, 4),
                "worst_patch": {
                    "row": int(worst_rc[0]),
                    "col": int(worst_rc[1]),
                    "score": round(worst_val, 4),
                    "grid": f"{rows}x{cols}",
                    "pixel_bbox_approx": [int(v) for v in px],
                    # DINO 入力（518x294）上の中心座標と元画像に対する割合
                    "x_frac": round(((worst_rc[1] + 0.5) / cols), 3),
                    "y_frac": round(((worst_rc[0] + 0.5) / rows), 3),
                },
                # ヒートマップ相当：全パッチの類似度グリッド（rows x cols）
                "grid": [[round(float(v), 4) for v in row] for row in sim_map],
                "grid_shape": [rows, cols],
                "status": "ok",
            }
            if heatmap_dir is not None:
                hm_path, overlay_path = heatmap_image(
                    sim_map, heatmap_dir / f"{label}_patch_heatmap.png", ren
                )
                patch_entry["heatmap"] = str(hm_path)
                patch_entry["heatmap_overlay"] = str(overlay_path)
            metrics["dino_patch"] = patch_entry
        except Exception as e:  # noqa: BLE001
            err = f"{type(e).__name__}: {e}"
            metrics["dino_global_cos"] = {
                "value": None, "status": "failed", "error": err}
            metrics["reproduction_rate_pct"] = {
                "value": None, "status": "failed", "error": err}
            metrics["dino_patch"] = {"status": "failed", "error": err}
            unmeasured += ["dino_global_cos", "reproduction_rate_pct", "dino_patch"]

    # --- CLIP ---
    if models.skip["clip"]:
        metrics["clip_cos"] = {"value": None, "status": "skipped"}
        metrics["clip_pct"] = {"value": None, "status": "skipped"}
        unmeasured += ["clip_cos", "clip_pct"]
    else:
        try:
            clip_cos = float(
                F.cosine_similarity(clip_feature(models, ref),
                                    clip_feature(models, ren), dim=0))
            metrics["clip_cos"] = {"value": round(clip_cos, 4), "status": "ok"}
            metrics["clip_pct"] = {"value": round(max(0.0, clip_cos) * 100, 2),
                                   "status": "ok"}
        except Exception as e:  # noqa: BLE001
            err = f"{type(e).__name__}: {e}"
            metrics["clip_cos"] = {"value": None, "status": "failed", "error": err}
            metrics["clip_pct"] = {"value": None, "status": "failed", "error": err}
            unmeasured += ["clip_cos", "clip_pct"]

    # --- LPIPS ---
    if models.skip["lpips"]:
        metrics["lpips"] = {"value": None, "status": "skipped"}
        metrics["one_minus_lpips_pct"] = {"value": None, "status": "skipped"}
        unmeasured += ["lpips", "one_minus_lpips_pct"]
    else:
        try:
            lp = lpips_distance(models, ref, ren)
            metrics["lpips"] = {"value": round(lp, 4), "status": "ok"}
            metrics["one_minus_lpips_pct"] = {
                "value": round((1.0 - lp) * 100, 2), "status": "ok"}
        except Exception as e:  # noqa: BLE001
            err = f"{type(e).__name__}: {e}"
            metrics["lpips"] = {"value": None, "status": "failed", "error": err}
            metrics["one_minus_lpips_pct"] = {
                "value": None, "status": "failed", "error": err}
            unmeasured += ["lpips", "one_minus_lpips_pct"]

    elapsed = time.time() - t0
    return {
        "label": label,
        "ref": str(ref_path),
        "render": str(ren_path),
        "render_resized_to_ref": resized,
        "ref_size": list(ref.size),
        "render_size": list(ren.size),
        "metrics": metrics,
        "unmeasured": unmeasured,
        "elapsed_sec": round(elapsed, 2),
    }


# ---------------------------------------------------------------- CLI
def resolve_cut_pairs(cut_specs):
    pairs = []
    for spec in cut_specs:
        cut, _, frames_s = spec.partition(":")
        cut = cut.strip().upper()
        for f_s in frames_s.split(","):
            frame = int(f_s)
            ren = PRODUCTION_DIR / cut / "renders" / f"key_F{frame}.png"
            ref = FRAMES_DIR / f"frame_{frame:06d}.jpg"
            pairs.append((ref, ren, f"{cut}_F{frame}"))
    return pairs


def _fmt_value(metric, fmt="{:.4f}", suffix=""):
    """指標エントリを表示用に整形する。未測定なら理由付きで返す。"""
    if not isinstance(metric, dict):
        return "未測定"
    v = metric.get("value")
    if v is None:
        st = metric.get("status", "?")
        err = metric.get("error", "")
        return f"未測定({st}{': ' + err[:60] if err else ''})"
    return fmt.format(v) + suffix


def print_summary(result):
    m = result["metrics"]
    print(f"\n=== {result['label']} ===")
    print(f"  ref:    {result['ref']}")
    print(f"  render: {result['render']}")
    print(f"  再現率(DINOv2 global): "
          f"{_fmt_value(m.get('reproduction_rate_pct'), '{:.2f}', '%')}"
          f"  (cos={_fmt_value(m.get('dino_global_cos'))})")
    dp = m.get("dino_patch", {})
    if isinstance(dp, dict) and dp.get("status") == "ok":
        w = dp["worst_patch"]
        print(f"  DINOv2 patch: mean={dp['mean']:.4f} min={dp['min']:.4f} "
              f"最悪パッチ row={w['row']} col={w['col']} score={w['score']:.4f} "
              f"(x={w['x_frac']:.2f}, y={w['y_frac']:.2f})")
    else:
        print(f"  DINOv2 patch: {_fmt_value(dp)}")
    print(f"  CLIP cos: {_fmt_value(m.get('clip_cos'))} "
          f"({_fmt_value(m.get('clip_pct'), '{:.2f}', '%')})")
    print(f"  LPIPS:    {_fmt_value(m.get('lpips'))}  (小さいほど一致)")
    print(f"  SSIM:     {_fmt_value(m.get('ssim'))}")
    psnr = m.get("psnr_db", {})
    if isinstance(psnr, dict) and psnr.get("infinite"):
        print("  PSNR:     inf dB（同一画像）")
    else:
        print(f"  PSNR:     {_fmt_value(psnr, '{:.2f}', ' dB')}")
    lum = m.get("luminance_diff", {})
    if isinstance(lum, dict) and lum.get("status") == "ok":
        print(f"  輝度差:   |mean|={lum['mean_abs']:.2f} "
              f"signed(render-ref)={lum['mean_signed_render_minus_ref']:+.2f} "
              f"(ref={lum['ref_mean']:.1f} render={lum['render_mean']:.1f}, 0-255)")
    else:
        print(f"  輝度差:   {_fmt_value(lum)}")
    print(f"  色ヒストグラム相関: {_fmt_value(m.get('hist_corr'))}")
    if result["unmeasured"]:
        print(f"  未測定: {', '.join(result['unmeasured'])}")


def main(argv=None):
    ap = argparse.ArgumentParser(
        description="リファレンスと Blender レンダーを複数指標で定量比較する。")
    ap.add_argument("--ref", help="リファレンス画像パス（単一ペア用）")
    ap.add_argument("--render", help="レンダー画像パス（単一ペア用）")
    ap.add_argument("--frame", type=int, default=None,
                    help="フレーム番号（単一ペア用・JSON の frame 欄）")
    ap.add_argument("--pair", nargs=2, action="append", metavar=("REF", "RENDER"),
                    help="リファレンスとレンダーのペア（複数指定可）")
    ap.add_argument("--cut", action="append", metavar="CUT:FRAMES",
                    help="例: --cut C001:110 --cut C002:155,163,165（複数指定可）")
    ap.add_argument("--label", action="append",
                    help="--pair のラベル（ペアと同順、同数）")
    ap.add_argument("--out", type=Path, default=None, help="結果 JSON のパス")
    ap.add_argument("--heatmap-dir", type=Path, default=None,
                    help="ヒートマップ PNG の出力先（指定時のみ生成）")
    ap.add_argument("--skip-dino", action="store_true", help="DINOv2 を使わない")
    ap.add_argument("--skip-clip", action="store_true", help="CLIP を使わない")
    ap.add_argument("--skip-lpips", action="store_true", help="LPIPS を使わない")
    ap.add_argument("--dino-model", default=DEFAULT_DINO_MODEL,
                    help="DINOv2 モデルIDまたはローカルパス")
    ap.add_argument("--clip-model", default=DEFAULT_CLIP_MODEL,
                    help="CLIP モデルIDまたはローカルパス")
    ap.add_argument("--lpips-net", default=DEFAULT_LPIPS_NET,
                    help="LPIPS ネットワーク（既定 alex）")
    ap.add_argument("--threads", type=int, default=2,
                    help="torch スレッド数（既定 2・共有 CPU 配慮）")
    ap.add_argument("--offline", action="store_true",
                    help="HF モデルはキャッシュのみ使う（ダウンロードしない）")
    args = ap.parse_args(argv)

    pairs = []
    if args.pair:
        labels = args.label or []
        for i, (ref, ren) in enumerate(args.pair):
            label = labels[i] if i < len(labels) else f"pair{i+1}"
            pairs.append((Path(ref), Path(ren), label))
    if args.cut:
        pairs.extend(resolve_cut_pairs(args.cut))
    if args.ref or args.render:
        if not (args.ref and args.render):
            ap.error("--ref と --render は両方指定してください")
        label = f"F{args.frame}" if args.frame is not None else "single"
        pairs.append((Path(args.ref), Path(args.render), label))
    if not pairs:
        ap.error("--pair / --cut / --ref+--render のいずれかを指定してください")

    for ref, ren, label in pairs:
        for p in (ref, ren):
            if not p.exists():
                print(f"[error] {label}: ファイルが無い: {p}", file=sys.stderr)
                return 1

    out_path = args.out or (
        Path(__file__).resolve().parent
        / "results"
        / f"compare_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    )
    heatmap_dir = args.heatmap_dir
    if heatmap_dir is not None:
        heatmap_dir.mkdir(parents=True, exist_ok=True)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    models = Models(
        dino_model=args.dino_model, clip_model=args.clip_model,
        lpips_net=args.lpips_net, threads=args.threads, offline=args.offline,
        skip_dino=args.skip_dino, skip_clip=args.skip_clip,
        skip_lpips=args.skip_lpips,
    )

    results = []
    for ref, ren, label in pairs:
        print(f"[compare] {label}: {ref.name} vs {ren.name} ...", file=sys.stderr)
        result = compare_pair(models, ref, ren, heatmap_dir, label)
        # --frame 指定時は frame 欄を上書き
        if args.frame is not None and len(pairs) == 1:
            result["frame"] = args.frame
        results.append(result)
        print_summary(result)

    doc = {
        "tool": "dino_compare.py",
        "version": TOOL_VERSION,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "models": models.status,
        "headline_metric": "dino_global_cos（再現率% = max(0, cos) * 100）",
        "results": results,
    }
    out_path.write_text(json.dumps(doc, ensure_ascii=False, indent=2),
                        encoding="utf-8")

    # 表形式で表示
    print("\n" + f"{'pair':<12} {'再現率':>7} {'CLIP':>7} {'LPIPS':>7} {'1-LPIPS':>8} "
          f"{'SSIM':>6} {'PSNR':>7} {'輝度差':>7} {'色hist':>7} {'最悪パッチ':>14} {'patch平均':>9}")
    for r in results:
        m = r["metrics"]
        rr = m.get("reproduction_rate_pct", {})
        cp = m.get("clip_pct", {})
        lp = m.get("lpips", {})
        ol = m.get("one_minus_lpips_pct", {})
        ss = m.get("ssim", {})
        ps = m.get("psnr_db", {})
        lum = m.get("luminance_diff", {})
        hc = m.get("hist_corr", {})
        dp = m.get("dino_patch", {})

        def v(d, fmt):
            val = d.get("value") if isinstance(d, dict) else None
            return fmt.format(val) if val is not None else "  --  "

        psnr_s = "inf" if isinstance(ps, dict) and ps.get("infinite") else v(ps, "{:>7.2f}")
        if isinstance(dp, dict) and dp.get("status") == "ok":
            w = dp["worst_patch"]
            worst_s = f"({w['row']},{w['col']})={dp['min']:.3f}"
            patch_mean_s = f"{dp['mean']:>9.4f}"
        else:
            worst_s = "  --  "
            patch_mean_s = "  --  "
        lum_s = f"{lum.get('mean_abs'):>7.2f}" if isinstance(lum, dict) and lum.get("status") == "ok" else "  --  "
        print(
            f"{r['label']:<12} {v(rr, '{:>6.2f}')}% {v(cp, '{:>6.2f}')}% "
            f"{v(lp, '{:>7.4f}')} {v(ol, '{:>7.2f}')}% {v(ss, '{:>6.4f}')} "
            f"{psnr_s:>7} {lum_s} {v(hc, '{:>7.4f}')} {worst_s:>14} {patch_mean_s}"
        )
    print(f"\nJSON: {out_path}")
    n_unmeasured = sum(len(r["unmeasured"]) for r in results)
    if n_unmeasured:
        print(f"注意: 未測定の指標が {n_unmeasured} 件あります"
              f"（詳細は JSON の status/error を参照）。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
