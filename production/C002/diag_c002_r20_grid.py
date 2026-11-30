# C002 R20 診断：右下領域の画面画素→床 (uc,vc) マップ
# ref 輝度と併せて、第4窓（ゴボ開口）の配置を決めるための較正データを作る
# 使い方：blender -b production/C002/c002_v6r19.blend --python diag_c002_r20_grid.py
import bpy, json
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
import numpy as np

scene = bpy.context.scene
cam = next(o for o in bpy.data.objects if o.type == 'CAMERA')
for o in bpy.data.objects:
    if o.name.startswith('FadeOverlay'):
        o.hide_set(True)
deps = bpy.context.evaluated_depsgraph_get()
W, H = scene.render.resolution_x, scene.render.resolution_y
SUN_DIR = Vector((-1.0, -0.10, -0.85)).normalized()
z_up = Vector((0, 0, 1))
u = z_up.cross(SUN_DIR).normalized()
v = SUN_DIR.cross(u)
center = Vector((0, 0.5, 0.6)) - SUN_DIR * 7.0

tr, br, bl, tl = [Vector(c) for c in cam.data.view_frame(scene=scene)]

def ray_dir(px, py):
    uu = px / W
    vv = 1.0 - py / H
    top = tl.lerp(tr, uu)
    bot = bl.lerp(br, uu)
    p_cam = bot.lerp(top, vv)
    p_world = cam.matrix_world @ p_cam
    return (p_world - cam.location).normalized()

def uv_of(q):
    qv = Vector((q[0], q[1], 0.0))
    s = (qv - center).dot(SUN_DIR)
    p = qv - SUN_DIR * s
    rel = p - center
    return round(rel.dot(u), 3), round(rel.dot(v), 3)

lr = np.load('/tmp/c002_r20_lr.npy')
ln = np.load('/tmp/c002_r20_ln.npy')

rows = []
for py in range(850, 1081, 30):
    for px in range(1400, 1921, 40):
        d = ray_dir(px, py)
        hit, loc, nrm, idx, obj, mat = scene.ray_cast(deps, cam.location, d)
        if not hit:
            rows.append((px, py, None, None, None, None,
                         round(float(lr[py, min(px, 1919)]), 1), round(float(ln[py, min(px, 1919)]), 1)))
            continue
        uc, vc = uv_of((loc.x, loc.y)) if obj.name in ('Floor', 'FloorBrightDecal') else (None, None)
        rows.append((px, py, obj.name,
                     round(loc.x, 2), round(loc.y, 2), (uc, vc),
                     round(float(lr[py, min(px, 1919)]), 1), round(float(ln[py, min(px, 1919)]), 1)))
for r in rows:
    print(r)
with open('/tmp/c002_r20_grid.json', 'w') as f:
    json.dump(rows, f)
print('saved /tmp/c002_r20_grid.json, n=', len(rows))
