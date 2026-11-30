# render_preview.py - c001.blend を開いてプレビュー連番だけを低TAAで描く
# (build_c001.py full の TAA32 ではソフトウェアVulkanで 2分/枚 かかったため、
#  プレビューは TAA 4 に落として描き直す判断をした。キーフレームは TAA32 のまま)
import bpy, os
BASE = os.path.dirname(os.path.abspath(__file__))
scene = bpy.context.scene
scene.render.resolution_percentage = 50
scene.render.image_settings.file_format = "PNG"
scene.render.filepath = os.path.join(BASE, "preview_frames", "frame_####")
try:
    scene.eevee.taa_render_samples = 4
except Exception as e:
    print("[preview] taa set failed:", e)
scene.frame_start, scene.frame_end = 1, 154
bpy.ops.render.render(animation=True)
print("[preview] done")
