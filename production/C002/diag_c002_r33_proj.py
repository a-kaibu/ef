"""C002 R33 calibration v2: inverse-project the pentagon screen targets onto
the ChairRight2 back plane and print group-local coords + post trim heights.
Usage: blender -b c002_v6r31.blend --python diag_c002_r32_proj2.py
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

g2 = bpy.data.objects["ChairRight2"]
back2 = bpy.data.objects["ChairRight2_back"]
mw2 = back2.matrix_world
p0 = mw2 @ Vector((0, -1, 0))
n = (mw2.to_3x3() @ Vector((0, -1, 0))).normalized()
g2_inv = g2.matrix_world.inverted()

# pentagon targets (screen px), order TL -> TR -> BR -> BM -> BL
targets = {
    "TL": (1344.0, 622.0),   # R31 height at x=1344 (hybrid: keep R31 shadow, steep right edge)
    "TR": (1625.0, 930.0),   # ref top-right corner
    "BR": (1675.0, 1080.0),  # ref bottom-right (frame bottom)
    "BM": (1550.0, 1080.0),  # bottom knee: keeps (20,30)/(19,29)/(19,30) covered
    "BL": (1281.0, 938.0),   # unchanged R31 bottom-left
}
local_pts = {}
print("pentagon group-local coords:")
for k, (px, py) in targets.items():
    wp = ray_plane(px, py, p0, n)
    lp = g2_inv @ wp
    local_pts[k] = lp
    sx, sy, _ = proj(wp)
    print(f"   {k}: screen=({px:.0f},{py:.0f}) local=({lp.x:.4f},{lp.y:.4f},{lp.z:.4f}) reproj=({sx:.1f},{sy:.1f})")

# post trims: left post x=-0.20 is on top edge TL->TR; right post x=+0.20 is
# on right edge TR->BR (TR.x < 0.20 < BR.x expected)
tl, tr, br = local_pts["TL"], local_pts["TR"], local_pts["BR"]
tL = (-0.20 - tl.x) / (tr.x - tl.x)
z_left = tl.z + tL * (tr.z - tl.z)
tR = (0.20 - tr.x) / (br.x - tr.x)
z_right = tr.z + tR * (br.z - tr.z)
print(f"left post (x=-0.20): top edge z = {z_left:.4f} (t={tL:.3f})")
print(f"right post (x=+0.20): right edge z = {z_right:.4f} (t={tR:.3f})")
print(f"top edge local: TL x={tl.x:.3f} z={tl.z:.3f} -> TR x={tr.x:.3f} z={tr.z:.3f}")
print(f"bottom edge local: BL x={local_pts['BL'].x:.3f} z={local_pts['BL'].z:.3f} -> "
      f"BM x={local_pts['BM'].x:.3f} z={local_pts['BM'].z:.3f} -> BR x={br.x:.3f} z={br.z:.3f}")
print("OK")
