"""C002 R27 diagnostic: ray-cast from camera through screen pixels to identify
the object at the worst DINO patch (19,31) and neighbours.
Usage: blender -b c002_v6r19.blend --python diag_c002_r27_raycast.py
"""
import bpy
from mathutils import Vector

scene = bpy.context.scene
cam = scene.camera
W = scene.render.resolution_x
H = scene.render.resolution_y
deps = bpy.context.evaluated_depsgraph_get()
print(f"camera={cam.name} loc={tuple(round(c,3) for c in cam.location)} res={W}x{H}")

tanx = cam.data.sensor_width / (2.0 * cam.data.lens)
tany = tanx * H / W
R = cam.matrix_world.to_3x3()
O = Vector(cam.matrix_world.translation)

def raycast_pixel(px, py):
    ndc_x = (px + 0.5) / W * 2.0 - 1.0
    ndc_y = 1.0 - (py + 0.5) / H * 2.0
    d_cam = Vector((ndc_x * tanx, ndc_y * tany, -1.0)).normalized()
    d = R @ d_cam
    origin = O
    for _ in range(8):
        hit, loc, normal, index, obj, matrix = scene.ray_cast(deps, origin, d)
        if not hit:
            print(f"screen ({px:.0f},{py:.0f}) -> NO HIT (background/world)")
            return
        if obj.name == "FadeOverlay":
            origin = loc + d * 0.001
            continue
        mats = [s.material.name if s.material else "-" for s in obj.material_slots]
        print(f"screen ({px:.0f},{py:.0f}) -> HIT {obj.name} at "
              f"({loc.x:.3f},{loc.y:.3f},{loc.z:.3f}) normal=({normal.x:.2f},{normal.y:.2f},{normal.z:.2f}) mats={mats}")
        return
    print(f"screen ({px:.0f},{py:.0f}) -> only FadeOverlay hits")

# worst patch (19,31) centre + corners, plus a few neighbours for context
for px, py in [(1634, 1002), (1608, 977), (1660, 1028), (1634, 977),
               (1500, 900), (1700, 1000), (1750, 1050), (1400, 1050)]:
    raycast_pixel(px, py)

# ChairRight / chair objects: location + rotation + back-face normal
for name in ["ChairRight", "ChairGirl", "ChairLeftFront", "DeskRight", "DeskFront"]:
    ob = bpy.data.objects.get(name)
    if ob:
        print(f"OBJ {name}: loc={tuple(round(c,3) for c in ob.location)} rot={tuple(round(c,3) for c in ob.rotation_euler)}")
        for ch in ob.children:
            print(f"   child {ch.name}: loc={tuple(round(c,3) for c in ch.location)} rot={tuple(round(c,3) for c in ch.rotation_euler)} scale={tuple(round(c,3) for c in ch.scale)}")

# FILL / SUN light definitions
for ob in bpy.data.objects:
    if ob.type == 'LIGHT':
        print(f"LIGHT {ob.name}: type={ob.data.type} energy={ob.data.energy} "
              f"color={tuple(round(c,3) for c in ob.data.color)} loc={tuple(round(c,3) for c in ob.location)} "
              f"rot={tuple(round(c,3) for c in ob.rotation_euler)}")
print("OK")
