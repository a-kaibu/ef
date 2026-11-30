"""C002 R23: screen pixel -> floor (x,y) via camera ray (z=0 plane).
Also projects PATCH_CENTERS to screen for sanity check.
Usage: blender -b c002_v6r19.blend --python diag_c002_r23_raycast.py -- x1 y1 x2 y2 ...
"""
import bpy
import sys
from mathutils import Vector
import math

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
scene = bpy.context.scene
cam = scene.camera
W = scene.render.resolution_x
H = scene.render.resolution_y
print(f"camera={cam.name} loc={tuple(round(c,3) for c in cam.location)} lens={cam.data.lens} sensor_w={cam.data.sensor_width} fit={cam.data.sensor_fit} res={W}x{H}")

# horizontal fit (default): fov_x from sensor_width/lens
tanx = cam.data.sensor_width / (2.0 * cam.data.lens)
tany = tanx * H / W
R = cam.matrix_world.to_3x3()
O = Vector(cam.matrix_world.translation)

def screen_to_floor(px, py):
    ndc_x = (px + 0.5) / W * 2.0 - 1.0
    ndc_y = 1.0 - (py + 0.5) / H * 2.0
    d_cam = Vector((ndc_x * tanx, ndc_y * tany, -1.0)).normalized()
    d = R @ d_cam
    t = -O.z / d.z
    p = O + t * d
    return p.x, p.y

from bpy_extras.object_utils import world_to_camera_view
PATCH_CENTERS = [(-0.23, 1.80), (0.57, 3.06), (1.37, 4.32)]
for q in PATCH_CENTERS:
    v = world_to_camera_view(scene, cam, Vector((q[0], q[1], 0.0)))
    print(f"PATCH {q} -> screen x={v.x*W:.0f} y={(1-v.y)*H:.0f} (norm {v.x:.3f},{v.y:.3f})")

pts = [float(a) for a in argv]
for i in range(0, len(pts) - 1, 2):
    px, py = pts[i], pts[i + 1]
    fx, fy = screen_to_floor(px, py)
    print(f"screen ({px:.0f},{py:.0f}) -> floor ({fx:.3f},{fy:.3f})")
print("OK")
