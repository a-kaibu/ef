"""C002 R21 切り分け測定：領域別 平均輝度（Rec.709）・チャンネル平均。

対象画像：ref F155 / key_F155_v6r19 / key_F155_v6r20 /
          sunonly_F155_v6r19 / sunonly_F155_v6r20
領域：
  comp10     x1761-1919, y937-1079（第4窓の照射先。ref lum ~106/88.0）
  decal_band x1550-1700, y700-900（FloorBrightDecal・輝帯）
  dark_band  x1400-1760, y1028-1080（暗帯下端）
  patch1931  x1609-1661, y977-1028（DINO (19,31) 21x37 グリッド換算）
  frame      全体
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
    "key_v6r20": os.path.join(REND, "key_F155_v6r20.png"),
    "sunonly_v6r19": os.path.join(REND, "sunonly_F155_v6r19.png"),
    "sunonly_v6r20": os.path.join(REND, "sunonly_F155_v6r20.png"),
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
        if not os.path.exists(path):
            print(f"MISSING: {label} {path}")
            continue
        results[label] = lum_stats(path)
    print(f"{'image':<16}" + "".join(f"{n:>22}" for n in REGIONS))
    for label, stats in results.items():
        cells = "".join(f"{stats[n][0]:>22.1f}" for n in REGIONS)
        print(f"{label:<16}{cells}")
    print()
    for label, stats in results.items():
        print(f"--- {label} RGB ---")
        for n in REGIONS:
            print(f"  {n:<12} lum={stats[n][0]:7.1f} rgb={stats[n][1]}")
    print()
    if "sunonly_v6r19" in results and "sunonly_v6r20" in results:
        a, b = results["sunonly_v6r19"], results["sunonly_v6r20"]
        print("sun-only ratios (v6r20 / v6r19):")
        for n in REGIONS:
            print(f"  {n:<12} {b[n][0]:7.1f} / {a[n][0]:7.1f} = {b[n][0] / max(a[n][0], 1e-9):.2f}x")
        print("sun-only v6r20: comp10 vs decal_band "
              f"= {b['comp10'][0] / max(b['decal_band'][0], 1e-9):.2f}x")
        print("sun-only v6r19: comp10 vs decal_band "
              f"= {a['comp10'][0] / max(a['decal_band'][0], 1e-9):.2f}x")
    if "key_v6r19" in results and "key_v6r20" in results:
        a, b = results["key_v6r19"], results["key_v6r20"]
        print("full-render delta (v6r20 - v6r19) = sun-through-4th-window contribution:")
        for n in REGIONS:
            print(f"  {n:<12} {b[n][0]:7.1f} - {a[n][0]:7.1f} = {b[n][0] - a[n][0]:+.1f}")


if __name__ == "__main__":
    main()
