"""C002 R21 診断：comp10／第4窓パッチの画面→床マッピング（デカール配置用）。
使い方：blender -b production/C002/c002_v6r19.blend --python diag_c002_r21_decal.py
画面 x1744-1919, y812-1079（太陽のみ差分で光った領域）の床座標を求める。
"""
import bpy
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view

scene = bpy.context.scene
cam = next(o for o in bpy.data.objects if o.type == 'CAMERA')
for o in bpy.data.objects:
    if o.name.startswith('FadeOverlay'):
        o.hide_set(True)
deps = bpy.context.evaluated_depsgraph_get()
W, H = scene.render.resolution_x, scene.render.resolution_y

tr, br, bl, tl = [Vector(c) for c in cam.data.view_frame(scene=scene)]


def ray_dir(px, py):
    uu = px / W
    vv = 1.0 - py / H
    top = tl.lerp(tr, uu)
    bot = bl.lerp(br, uu)
    p_cam = bot.lerp(top, vv)
    p_world = cam.matrix_world @ p_cam
    return (p_world - cam.location).normalized()


pts = []
for py in (812, 875, 937, 1000, 1079):
    for px in (1744, 1800, 1860, 1919):
        d = ray_dir(px, py)
        hit, loc, nrm, idx, obj, mat = scene.ray_cast(deps, cam.location, d)
        if hit:
            print(f"px=({px},{py}) obj={obj.name} floor=({loc.x:.2f},{loc.y:.2f},{loc.z:.2f})")
            if obj.name == 'Floor':
                pts.append((loc.x, loc.y))
        else:
            print(f"px=({px},{py}) no hit")
if pts:
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    print(f"floor bbox: x[{min(xs):.2f},{max(xs):.2f}] y[{min(ys):.2f},{max(ys):.2f}]")
    print(f"center=({(min(xs)+max(xs))/2:.2f},{(min(ys)+max(ys))/2:.2f}) "
          f"half=({(max(xs)-min(xs))/2:.2f},{(max(ys)-min(ys))/2:.2f})")
