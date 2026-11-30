"""C002 R32 diagnostic: ray-cast from camera through screen pixels of the
patches that moved in R31, to identify the covering object in v6r31.
Usage: blender -b c002_v6r31.blend --python diag_c002_r32_raycast.py
"""
import bpy
from mathutils import Vector

scene = bpy.context.scene
cam = scene.camera
W = scene.render.resolution_x
H = scene.render.resolution_y
deps = bpy.context.evaluated_depsgraph_get()

tanx = cam.data.sensor_width / (2.0 * cam.data.lens)
tany = tanx * H / W
R = cam.matrix_world.to_3x3()
O = Vector(cam.matrix_world.translation)

def raycast_pixel(px, py, label):
    ndc_x = (px + 0.5) / W * 2.0 - 1.0
    ndc_y = 1.0 - (py + 0.5) / H * 2.0
    d_cam = Vector((ndc_x * tanx, ndc_y * tany, -1.0)).normalized()
    d = R @ d_cam
    origin = O
    for _ in range(8):
        hit, loc, normal, index, obj, matrix = scene.ray_cast(deps, origin, d)
        if not hit:
            print(f"{label} ({px},{py}) -> NO HIT")
            return
        if obj.name == "FadeOverlay":
            origin = loc + d * 0.001
            continue
        print(f"{label} ({px},{py}) -> {obj.name} at ({loc.x:.3f},{loc.y:.3f},{loc.z:.3f})")
        return
    print(f"{label} ({px},{py}) -> only FadeOverlay")

# patch centres: (row,col) -> x=(col+0.5)*1920/37, y=(row+0.5)*1080/21
def pc(r, c):
    return (int((c + 0.5) * 1920 / 37), int((r + 0.5) * 1080 / 21))

for (r, c, label) in [
    (19, 25, "(19,25) dropped -0.31"),
    (15, 28, "(15,28) dropped -0.27"),
    (16, 30, "(16,30) dropped -0.24"),
    (13, 29, "(13,29) dropped -0.17"),
    (19, 31, "(19,31) gained +0.45"),
    (20, 30, "(20,30) gained +0.49"),
    (15, 31, "(15,31) gained +0.30"),
    (17, 31, "(17,31) gained +0.29"),
    (11, 25, "(11,25) gained +0.34"),
]:
    px, py = pc(r, c)
    raycast_pixel(px, py, label)
print("OK")
