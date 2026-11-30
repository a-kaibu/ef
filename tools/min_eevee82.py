import bpy
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.mesh.primitive_cube_add(size=2, location=(0,0,0))
bpy.ops.object.camera_add(location=(5,-5,4))
cam = bpy.context.object
cam.rotation_euler = (1.1, 0, 0.785)
bpy.context.scene.camera = cam
bpy.ops.object.light_add(type='SUN', location=(5,5,10))
sc = bpy.context.scene
sc.render.engine = 'BLENDER_EEVEE'
sc.render.resolution_x = 320
sc.render.resolution_y = 180
sc.render.filepath = '/tmp/min_eevee82.png'
bpy.ops.render.render(write_still=True)
print("MIN_EEVEE_OK")
