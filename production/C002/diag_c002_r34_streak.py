"""C002 R34 diagnostic v2: identify which ChairRight2 part creates the bright
streak at screen x1353-1377, y608-615 (only in R31 render, not v6r19/R33).
For every object whose name starts with ChairRight2 (and ChairRight as
control), project mesh vertices to screen and report the screen bbox;
for objects whose bbox intersects the streak rect, list the vertices
inside/near the rect.
Usage: blender -b c002_v6r31.blend --python diag_c002_r34_streak.py
"""
import bpy
import bpy_extras.object_utils
from mathutils import Vector

scene = bpy.context.scene
cam = scene.camera
W = scene.render.resolution_x
H = scene.render.resolution_y

def proj(world_pt):
    v = bpy_extras.object_utils.world_to_camera_view(scene, cam, Vector(world_pt))
    return (v.x * W, (1.0 - v.y) * H)

RECT = (1353.0, 1377.0, 608.0, 615.0)

print(f"=== {bpy.data.filepath.split('/')[-1]} ===")
for ob in bpy.data.objects:
    if not (ob.name.startswith("ChairRight2") or ob.name.startswith("ChairRight_")):
        continue
    if ob.type != "MESH":
        continue
    pts = [proj(ob.matrix_world @ v.co) for v in ob.data.vertices]
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    hit = not (x1 < RECT[0] or x0 > RECT[1] or y1 < RECT[2] or y0 > RECT[3])
    print(f"{ob.name}: screen bbox x[{x0:.0f},{x1:.0f}] y[{y0:.0f},{y1:.0f}]"
          f"{'  <-- INTERSECTS STREAK RECT' if hit else ''}")
    if hit:
        for v, (sx, sy) in zip(ob.data.vertices, pts):
            if RECT[0]-30 <= sx <= RECT[1]+30 and RECT[2]-30 <= sy <= RECT[3]+30:
                print(f"    vert local=({v.co.x:+.3f},{v.co.y:+.3f},{v.co.z:+.3f}) screen=({sx:.1f},{sy:.1f})")
print("OK")
