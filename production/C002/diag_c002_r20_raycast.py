# C002 (19,31) 再診断 (c)：レイキャストで画面画素→床ワールド点→太陽方向の遮蔽物を特定
# 使い方：blender -b production/C002/c002_v6r19.blend --python diag_c002_r20_raycast.py
import bpy
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view

scene = bpy.context.scene
cam = next(o for o in bpy.data.objects if o.type == 'CAMERA')
# フェード用オーバーレイ平面はレイキャストから除外する
for o in bpy.data.objects:
    if o.name.startswith('FadeOverlay'):
        o.hide_set(True)
        print(f'hid {o.name} for raycast')
deps = bpy.context.evaluated_depsgraph_get()
W, H = scene.render.resolution_x, scene.render.resolution_y
SUN_DIR = Vector((-1.0, -0.10, -0.85)).normalized()

# view_frame の角順は tr,br,bl,tl（既往 run で往復誤差 0.00 検証済み）
tr, br, bl, tl = [Vector(c) for c in cam.data.view_frame(scene=scene)]

def ray_dir(px, py):
    u = px / W
    v = 1.0 - py / H
    top = tl.lerp(tr, u)
    bot = bl.lerp(br, u)
    p_cam = bot.lerp(top, v)
    p_world = cam.matrix_world @ p_cam
    return (p_world - cam.location).normalized()

PIXELS = [
    (1634, 1000, '(19,31) patch center'),
    (1850, 1000, 'comp10 bright area center (ref bright)'),
    (1550, 900, 'comp1/2 bright band (ref bright)'),
    (1600, 800, 'bright band upper'),
    (1750, 700, 'upper bright'),
    (1200, 500, 'center bright band (control)'),
    (1900, 1050, 'bottom-right corner'),
    (1450, 1020, 'comp11 sliver (ref bright)'),
]
for px, py, label in PIXELS:
    d = ray_dir(px, py)
    hit, loc, nrm, idx, obj, mat = scene.ray_cast(deps, cam.location, d)
    if not hit:
        print(f'{label} ({px},{py}): no hit')
        continue
    # 往復検証
    ndc = world_to_camera_view(scene, cam, loc)
    rx, ry = round(ndc.x * W), round((1.0 - ndc.y) * H)
    tag = '' if (rx, ry) == (px, py) else f'  [ROUNDTRIP MISMATCH -> ({rx},{ry})]'
    print(f'{label} ({px},{py}): hit {obj.name} at ({loc.x:.2f},{loc.y:.2f},{loc.z:.2f}){tag}')
    if obj.name == 'Floor':
        # 太陽方向へレイを飛ばし遮蔽物を特定
        org = loc + Vector((0, 0, 0.02))
        hit2, loc2, nrm2, idx2, obj2, mat2 = scene.ray_cast(
            deps, org, -SUN_DIR, distance=30.0)
        if hit2:
            print(f'    sun-blocker: {obj2.name} at ({loc2.x:.2f},{loc2.y:.2f},{loc2.z:.2f}) '
                  f'dist={((loc2 - org).length):.2f}')
        else:
            print('    sun-blocker: NONE (sunlit)')
