"""C002 R34 diagnostic: which part of ChairRight2 casts the SUN shadow onto
screen region x1297-1401, y565-617 (patches (11,25)/(11,26))?
- Sample the back panel as a grid (local x, z), project each sample along
  SUN_DIR to floor z=0, then through the camera to screen.
- Same for the two posts (local x=+/-0.20, z 0.44-0.95).
- Direct screen footprint of the back panel corners.
- Raycast from camera through region grid points: what is hit?
Usage: blender -b <blend> --python diag_c002_r34_shadow.py
"""
import bpy
import bpy_extras.object_utils
from mathutils import Vector

scene = bpy.context.scene
cam = scene.camera
W = scene.render.resolution_x
H = scene.render.resolution_y
SUN_DIR = Vector((-1.0, -0.10, -0.85)).normalized()

REGION = (1297.0, 1401.0, 565.0, 617.0)  # x0,x1,y0,y1

def proj(world_pt):
    v = bpy_extras.object_utils.world_to_camera_view(scene, cam, Vector(world_pt))
    return (v.x * W, (1.0 - v.y) * H, v.z)

def shadow_to_floor(world_pt):
    """Project point along SUN_DIR to z=0 plane; None if going up."""
    d = SUN_DIR
    if d.z >= 0:
        return None
    t = -world_pt.z / d.z
    return world_pt + d * t

def in_region(sx, sy):
    x0, x1, y0, y1 = REGION
    return x0 <= sx <= x1 and y0 <= sy <= y1

back = bpy.data.objects["ChairRight2_back"]
g2 = bpy.data.objects["ChairRight2"]
mw = back.matrix_world

print(f"=== {bpy.data.filepath.split('/')[-1]} ===")
print(f"back world matrix translation: {tuple(round(v,3) for v in mw.translation)}")

# 1) Direct screen footprint of back panel corners (local box corners)
print("--- direct screen footprint of back panel (local corners) ---")
for lx in (-0.23, 0.23):
    for lz in (0.46, 0.98):
        for ly in (-0.255, -0.215):
            wp = mw @ Vector((lx, ly, lz))
            sx, sy, sz = proj(wp)
            print(f"  local=({lx:+.2f},{ly:+.3f},{lz:.2f}) world=({wp.x:.3f},{wp.y:.3f},{wp.z:.3f}) screen=({sx:.0f},{sy:.0f})")

# 2) Shadow footprint: sample panel grid, SUN-project to floor, then screen
print("--- back-panel SUN shadow: samples landing in region ---")
hits = []
for i in range(25):  # local x -0.23..0.23
    lx = -0.23 + i * (0.46 / 24)
    for j in range(19):  # local z 0.46..0.98
        lz = 0.46 + j * (0.52 / 18)
        wp = mw @ Vector((lx, -0.235, lz))
        fp = shadow_to_floor(wp)
        if fp is None:
            continue
        sx, sy, _ = proj(fp)
        if in_region(sx, sy):
            hits.append((lx, lz, sx, sy, fp.x, fp.y))
if hits:
    xs = [h[0] for h in hits]; zs = [h[1] for h in hits]
    print(f"  n={len(hits)} local x range [{min(xs):.3f},{max(xs):.3f}] "
          f"local z range [{min(zs):.3f},{max(zs):.3f}]")
    for h in hits[::max(1, len(hits)//12)]:
        print(f"    local=({h[0]:+.3f},{h[1]:.3f}) screen=({h[2]:.0f},{h[3]:.0f}) floor=({h[4]:.3f},{h[5]:.3f})")
else:
    print("  NONE: back panel shadow does not reach the region")

# 2b) Shadow footprint extent (all samples): screen bbox of the shadow quad
print("--- back-panel SUN shadow screen bbox (all samples) ---")
sxs, sys = [], []
for i in range(25):
    lx = -0.23 + i * (0.46 / 24)
    for j in range(19):
        lz = 0.46 + j * (0.52 / 18)
        wp = mw @ Vector((lx, -0.235, lz))
        fp = shadow_to_floor(wp)
        sx, sy, _ = proj(fp)
        sxs.append(sx); sys.append(sy)
print(f"  shadow screen bbox x[{min(sxs):.0f},{max(sxs):.0f}] y[{min(sys):.0f},{max(sys):.0f}]")

# 3) Posts: sample each post segment, SUN-project to floor, then screen
print("--- posts SUN shadow: samples landing in region ---")
for sx_post in (-0.20, 0.20):
    hits_p = []
    for j in range(27):  # z 0.44..0.95
        lz = 0.44 + j * (0.51 / 26)
        # post leans: y from -0.21 (z=0.44) to -0.26 (z=0.95)
        ly = -0.21 + (lz - 0.44) * (-0.05 / 0.51)
        wp = mw @ Vector((sx_post, ly, lz))
        fp = shadow_to_floor(wp)
        sx, sy, _ = proj(fp)
        if in_region(sx, sy):
            hits_p.append((lz, sx, sy))
    if hits_p:
        print(f"  post x={sx_post:+.2f}: n={len(hits_p)} z range "
              f"[{min(h[0] for h in hits_p):.3f},{max(h[0] for h in hits_p):.3f}] "
              f"screen e.g. ({hits_p[0][1]:.0f},{hits_p[0][2]:.0f})")
    else:
        print(f"  post x={sx_post:+.2f}: NONE")

# 4) Raycast through region grid: what is hit?
print("--- raycast through region (5x3 grid) ---")
deps = bpy.context.evaluated_depsgraph()
def ray_dir(px, py):
    ndc_x = (px + 0.5) / W * 2.0 - 1.0
    ndc_y = 1.0 - (py + 0.5) / H * 2.0
    tanx = cam.data.sensor_width / (2.0 * cam.data.lens)
    tany = tanx * H / W
    d_cam = Vector((ndc_x * tanx, ndc_y * tany, -1.0)).normalized()
    return cam.matrix_world.to_3x3() @ d_cam
for py in (565, 591, 617):
    row = []
    for px in (1297, 1323, 1349, 1375, 1401):
        o = Vector(cam.matrix_world.translation)
        d = ray_dir(px, py)
        hit, loc, nrm, idx, obj, mat = scene.ray_cast(deps, o, d)
        row.append(f"({px},{py}):{obj.name if hit else 'MISS'}@({loc.x:.2f},{loc.y:.2f},{loc.z:.2f})" if hit else f"({px},{py}):MISS")
    print("  " + " | ".join(row))
print("OK")
