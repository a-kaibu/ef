# C002 v5: 比較画像生成 + 輝度測定
from PIL import Image, ImageDraw
import os

BASE = "/home/hatch/workspace/mv-ef-op/production/C002"
REF = "/home/hatch/workspace/mv-ef-op/frames"

def mean_lum(path):
    im = Image.open(path).convert("L")
    px = list(im.getdata())
    return sum(px) / len(px)

# リファレンス輝度 (F155=72.9, F163=51.2, F165=36.5, F170=0.1)
for f in (155, 163, 165, 170, 172):
    print(f"ref F{f}: {mean_lum(os.path.join(REF, f'frame_{f:06d}.jpg')):.1f}")
for f in (155, 163, 165):
    p = os.path.join(BASE, "renders", f"key_F{f:03d}.png")
    if os.path.exists(p):
        print(f"v6r18 key F{f}: {mean_lum(p):.1f}")

# プレビュー各フレームの平均輝度
prev = os.path.join(BASE, "preview_frames")
if os.path.isdir(prev):
    for fn in sorted(os.listdir(prev)):
        if fn.endswith(".png"):
            print(f"preview {fn}: {mean_lum(os.path.join(prev, fn)):.1f}")

# 比較画像 (リファレンス F163 | v6r18 key F163)
ref = Image.open(os.path.join(REF, "frame_000163.jpg")).convert("RGB")
ren = Image.open(os.path.join(BASE, "renders", "key_F163.png")).convert("RGB")
w, h = 960, 540
ref = ref.resize((w, h))
ren = ren.resize((w, h))
combo = Image.new("RGB", (w * 2 + 10, h + 30), (255, 255, 255))
combo.paste(ref, (0, 30))
combo.paste(ren, (w + 10, 30))
d = ImageDraw.Draw(combo)
d.text((10, 8), "REF F163", fill=(0, 0, 0))
d.text((w + 20, 8), "v6r18 render F163", fill=(0, 0, 0))
combo.save(os.path.join(BASE, "compare_F163_v6r18.jpg"), quality=90)
print("saved compare_F163_v6r18.jpg")
