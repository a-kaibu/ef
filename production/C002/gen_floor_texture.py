# C002 floor texture: wooden planks (1024x1024, 8 planks)
from PIL import Image, ImageDraw, ImageFilter
import random
random.seed(7)
W = H = 1024
img = Image.new("RGB", (W, H))
dr = ImageDraw.Draw(img)
plank_h = 128
for i in range(8):
    y0 = i * plank_h
    base = (random.randint(96, 110), random.randint(78, 90), random.randint(54, 66))
    dr.rectangle([0, y0, W, y0 + plank_h], fill=base)
    # grain streaks along the plank
    for _ in range(70):
        x = random.randint(0, W)
        ln = random.randint(40, 320)
        yy = y0 + random.randint(4, plank_h - 4)
        shade = random.choice([-16, -9, 9, 13])
        c = tuple(max(0, min(255, v + shade)) for v in base)
        dr.line([x, yy, x + ln, yy + random.randint(-2, 2)], fill=c, width=1)
    # staggered end joint
    jx = (i * 397 + 211) % W
    dr.line([jx, y0, jx, y0 + plank_h], fill=(22, 16, 11), width=3)
    # gap between planks
    dr.rectangle([0, y0 + plank_h - 3, W, y0 + plank_h], fill=(20, 14, 10))
# soft large-scale mottling
noise = Image.new("L", (W, H))
nd = ImageDraw.Draw(noise)
for _ in range(900):
    x = random.randint(0, W); y = random.randint(0, H)
    r = random.randint(15, 70)
    g = random.randint(100, 150)
    nd.ellipse([x - r, y - r // 2, x + r, y + r // 2], fill=g)
noise = noise.filter(ImageFilter.GaussianBlur(30))
img = Image.composite(Image.new("RGB", (W, H), (30, 20, 12)), img, noise.point(lambda v: v // 6))
img.save("/home/hatch/workspace/mv-ef-op/production/C002/floor_planks.png")
print("saved floor_planks.png")
