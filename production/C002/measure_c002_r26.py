"""C002 R26 画素確認：領域別 平均輝度（Rec.709）・チャンネル平均。

対象画像：ref F155 / key_F155_v6r19 / key_F155_v6r22
領域（R21 と同一）：
  comp10     x1761-1919, y937-1079（第4窓の照射先。ref lum 88.0）
  decal_band x1550-1700, y700-900（FloorBrightDecal・輝帯。ref 72.8）
  dark_band  x1400-1760, y1028-1080（暗帯下端。ref 28.4）
  patch1931  x1609-1661, y977-1028（DINO (19,31) 換算。ref 21.5）
  frame      全体（ref 73.1）
期待：PATCH_CENTERS SUN 52→30 中間値で太陽パッチ位置が ref 方向へ移動するか確認。
"""
import os
import numpy as np
from PIL import Image

BASE = "/home/hatch/workspace/mv-ef-op"
FRAMES = os.path.join(BASE, "frames")
REND = os.path.join(BASE, "production/C002/renders")

REGIONS = {
    "comp10": (1761, 937, 1920, 1080),
    "decal_band": (1550, 700, 1700, 900),
    "dark_band": (1400, 1028, 1760, 1080),
    "patch1931": (1609, 977, 1661, 1028),
    "frame": (0, 0, 1920, 1080),
}

IMAGES = {
    "ref_F155": os.path.join(FRAMES, "frame_000155.jpg"),
    "key_v6r19": os.path.join(REND, "key_F155_v6r19.png"),
    "key_v6r26": os.path.join(REND, "key_F155_v6r26.png"),
}


def lum_stats(path):
    im = np.asarray(Image.open(path).convert("RGB")).astype(np.float64)
    lum = 0.2126 * im[..., 0] + 0.7152 * im[..., 1] + 0.0722 * im[..., 2]
    out = {}
    for name, (x0, y0, x1, y1) in REGIONS.items():
        r = lum[y0:y1, x0:x1]
        rgb = im[y0:y1, x0:x1].reshape(-1, 3).mean(axis=0)
        out[name] = (float(r.mean()), tuple(round(float(c), 1) for c in rgb))
    return out


def main():
    results = {}
    for label, path in IMAGES.items():
        results[label] = lum_stats(path)
    for region in REGIONS:
        print(f"--- {region} ---")
        for label in IMAGES:
            lum, rgb = results[label][region]
            print(f"  {label:12s} lum={lum:7.1f} rgb={rgb}")
    print("OK")


if __name__ == "__main__":
    main()
