"""C002 R34 calibration: inverse-project the hexagon screen targets onto the
ChairRight2 back plane and print group-local coords + post trim heights.
Hexagon = R32 trapezoid + flat R31-height top edge over x1344-1404
(patches (11,25)/(11,26)) + near-vertical step at x~1404-1456 down to the
R32 edge line (keeps bright-band exposure of (15,28)/(16,30)).
Usage: blender -b c002_v6r31.blend --python diag_c002_r34_proj.py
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

# hexagon targets (screen px), order TL -> TF -> TM -> TR -> BR -> BM -> BL
targets = {
    "TL": (1344.0, 622.0),   # R31 height (R33 value, reuse)
    "TF": (1404.0, 624.0),   # flat end: right edge of patch (11,26), on R31 edge line
    "TM": (1456.0, 824.0),   # step bottom: left edge of patch (15,28), on R32 edge line
    "TR": (1625.0, 930.0),   # R32 ref top-right corner
    "BR": (1675.0, 1080.0),  # R32 frame bottom-right
    "BM": (1550.0, 1080.0),  # R32 bottom knee
    "BL": (1281.0, 938.0),   # R31/R32 bottom-left
}
local_pts = {}
print("hexagon group-local coords:")
for k, (px, py) in targets.items():
    wp = ray_plane(px, py, p0, n)
    lp = g2_inv @ wp
    local_pts[k] = lp
    sx, sy, _ = proj(wp)
    print(f"   {k}: screen=({px:.0f},{py:.0f}) local=({lp.x:.4f},{lp.y:.4f},{lp.z:.4f}) reproj=({sx:.1f},{sy:.1f})")

# post trims: left post x=-0.20 is on top edge TL->TF; right post x=+0.20 is
# on right edge TR->BR
tl, tf, tm, tr, br = (local_pts[k] for k in ("TL", "TF", "TM", "TR", "BR"))
def z_on_edge(a, b, x):
    t = (x - a.x) / (b.x - a.x)
    return a.z + t * (b.z - a.z), t
z_left, tL = z_on_edge(tl, tf, -0.20)
z_right, tR = z_on_edge(tr, br, 0.20)
print(f"left post (x=-0.20): top edge z = {z_left:.4f} (t={tL:.3f} on TL->TF)")
print(f"right post (x=+0.20): right edge z = {z_right:.4f} (t={tR:.3f} on TR->BR)")
print(f"top edge local: TL x={tl.x:.3f} z={tl.z:.3f} -> TF x={tf.x:.3f} z={tf.z:.3f} "
      f"-> TM x={tm.x:.3f} z={tm.z:.3f} -> TR x={tr.x:.3f} z={tr.z:.3f}")
print("OK")
