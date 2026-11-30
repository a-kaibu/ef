import bpy
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = 'BLENDER_EEVEE'
sc.render.resolution_x = 320
sc.render.resolution_y = 180
bpy.ops.mesh.primitive_cube_add(size=2, location=(0, 0, 0))
bpy.ops.object.camera_add(location=(5, -5, 3), rotation=(1.1, 0, 0.785398))
sc.camera = bpy.context.object
bpy.ops.object.light_add(type='SUN', location=(0, 0, 5))
print("MIN_EEVEE_CHECK_OK")
