"""C002 R24 事前診断：ref / render / sun-only の輝帯（床 ROI）の主軸角度を比較。

床 ROI: y>=380（R23 と同一）。輝部マスク lum>thr で PCA 主軸を求め、
画面座標の端点（重心±1.5σ）を出す。端点は diag_c002_r23_raycast.py で
床座標へ逆投影し、PATCH_CENTERS の方向ベクトル (0.80,1.26) と比較する。
閾値 100/120/140 で安定性も確認する。
"""
import numpy as np
from PIL import Image
import os

BASE = "/home/hatch/workspace/mv-ef-op"
FRAMES = os.path.join(BASE, "frames")
REND = os.path.join(BASE, "production/C002/renders")

IMAGES = {
    "ref_F155": os.path.join(FRAMES, "frame_000155.jpg"),
    "key_v6r19": os.path.join(REND, "key_F155_v6r19.png"),
    "sunonly_v6r19": os.path.join(REND, "sunonly_F155_v6r19.png"),
}

def lum(path):
    im = np.asarray(Image.open(path).convert("RGB")).astype(np.float64)
    return 0.2126*im[...,0] + 0.7152*im[...,1] + 0.0722*im[...,2]

def pca_axis(l, thr):
    # floor ROI y>=380, bright mask lum>thr
    roi = l[380:, :]
    ys, xs = np.where(roi > thr)
    if len(xs) < 100:
        return None
    pts = np.stack([xs.astype(float), ys.astype(float) + 380.0], axis=1)
    c = pts.mean(axis=0)
    cov = np.cov((pts - c).T)
    vals, vecs = np.linalg.eigh(cov)
    axis = vecs[:, np.argmax(vals)]  # (x, y) screen coords, y down
    std = np.sqrt(np.max(vals))
    p1 = c - 1.5*std*axis
    p2 = c + 1.5*std*axis
    # angle in screen coords: degrees, +x right, +y down; convert to math convention (y up) for intuition
    ang_screen = np.degrees(np.arctan2(axis[1], axis[0]))  # y-down coords
    return c, axis, std, p1, p2, ang_screen, len(xs)

for label, path in IMAGES.items():
    l = lum(path)
    print(f"--- {label} ---")
    for thr in (100, 120, 140):
        r = pca_axis(l, thr)
        if r is None:
            print(f"  thr={thr}: mask too small")
            continue
        c, axis, std, p1, p2, ang, n = r
        print(f"  thr={thr}: n={n} centroid=({c[0]:.0f},{c[1]:.0f}) std={std:.0f} "
              f"axis_angle_screen={ang:.1f}deg endpoints=({p1[0]:.0f},{p1[1]:.0f})-({p2[0]:.0f},{p2[1]:.0f})")
print("OK")
