"""C002 R32 calibration: project current chair-back corners to screen, then
inverse-project target trapezoid screen corners onto the ChairRight2 back
plane (front face) and express them in ChairRight2 group-local coords.
Usage: blender -b c002_v6r31.blend --python diag_c002_r32_proj.py
"""
import bpy
import bpy_extras.object_utils
from mathutils import Vector

scene = bpy.context.scene
cam = scene.camera
W = scene.render.resolution_x
H = scene.render.resolution_y

def proj(world_pt):
    """world -> screen px (x right, y down)."""
    v = bpy_extras.object_utils.world_to_camera_view(scene, cam, Vector(world_pt))
    return (v.x * W, (1.0 - v.y) * H, v.z)

def ray_dir(px, py):
    ndc_x = (px + 0.5) / W * 2.0 - 1.0
    ndc_y = 1.0 - (py + 0.5) / H * 2.0
    tanx = cam.data.sensor_width / (2.0 * cam.data.lens)
    tany = tanx * H / W
    d_cam = Vector((ndc_x * tanx, ndc_y * tany, -1.0)).normalized()
    return cam.matrix_world.to_3x3() @ d_cam

def ray_plane(px, py, p0, n):
    o = Vector(cam.matrix_world.translation)
    d = ray_dir(px, py)
    t = (Vector(p0) - o).dot(n) / d.dot(n)
    return o + d * t

# --- current back panels: project front-face corners ---
for chair in ["ChairRight", "ChairRight2"]:
    g = bpy.data.objects.get(chair)
    back = bpy.data.objects.get(chair + "_back")
    mw = back.matrix_world
    corners = []
    for c in back.bound_box:  # object-local unit cube corners
        wp = mw @ Vector(c)
        corners.append((tuple(round(v, 3) for v in c), tuple(round(v, 1) for v in proj(wp)[:2])))
    # front face = min local Y (camera side)
    front = [c for c in corners if c[0][1] < 0]
    print(f"{chair}_back front-face corners (local, screen):")
    for c in sorted(front, key=lambda t: (t[0][2], t[0][0])):
        print(f"   local={c[0]} screen={c[1]}")

# --- back plane of ChairRight2 (front face), in world ---
g2 = bpy.data.objects["ChairRight2"]
back2 = bpy.data.objects["ChairRight2_back"]
mw2 = back2.matrix_world
# front-face centre: local (0,-1,0) -> world
p0 = mw2 @ Vector((0, -1, 0))
n = (mw2.to_3x3() @ Vector((0, -1, 0))).normalized()
print(f"back plane: p0={tuple(round(v,3) for v in p0)} normal={tuple(round(v,3) for v in n)}")
g2_inv = g2.matrix_world.inverted()

# current front-face corners (local box coords) -> screen, to get TL/BL
def front_corners_screen():
    out = {}
    for c in back2.bound_box:
        if c[1] < 0:
            wp = mw2 @ Vector(c)
            sx, sy, _ = proj(wp)
            out[(round(c[0], 1), round(c[2], 1))] = (sx, sy)
    return out

fc = front_corners_screen()
print("ChairRight2 front corners (local x,z) -> screen:", {k: tuple(round(v) for v in v2) for k, v2 in fc.items()})
tl_screen = fc[(-1.0, 1.0)]   # top-left  (local x=-1 -> -0.23, z=+1 -> 0.98)
bl_screen = fc[(-1.0, -1.0)]  # bottom-left

# --- target trapezoid screen corners ---
# TR/BR follow ref chair-back right edge (1470,690)->(1780,1075); TL/BL keep R31.
targets = {
    "TL": tl_screen,
    "TR": (1470.0, 690.0),
    "BR": (1780.0, 1075.0),
    "BL": bl_screen,
}
print("targets:", {k: tuple(round(v) for v in v2) for k, v2 in targets.items()})
print("trapezoid group-local coords (for mesh build):")
local_pts = {}
for k, (px, py) in targets.items():
    wp = ray_plane(px, py, p0, n)
    lp = g2_inv @ wp
    local_pts[k] = lp
    # round-trip check
    sx, sy, _ = proj(wp)
    print(f"   {k}: screen=({px:.0f},{py:.0f}) world={tuple(round(v,3) for v in wp)} "
          f"local={tuple(round(v,4) for v in lp)} reproj=({sx:.1f},{sy:.1f})")

# right edge at local x=+0.20 (right post): z of trapezoid right edge there
# right edge: TR local -> BR local; solve z at x=0.20
tr, br = local_pts["TR"], local_pts["BR"]
t = (0.20 - tr.x) / (br.x - tr.x) if abs(br.x - tr.x) > 1e-6 else 0.0
z_at_post = tr.z + t * (br.z - tr.z)
print(f"right-post trim: trapezoid right edge z at local x=0.20 is {z_at_post:.3f} (t={t:.3f})")
print("OK")
