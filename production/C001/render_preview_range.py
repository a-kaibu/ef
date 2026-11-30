# render_preview_range.py - プレビュー連番を指定範囲だけ描く
# (render_preview.py と同じ設定: 50% / TAA4。中断時の再開用)
# 使い方: blender --background c001.blend --python render_preview_range.py -- <start> <end>
import bpy
import os
import sys

args = sys.argv[sys.argv.index("--") + 1:]
start, end = int(args[0]), int(args[1])
BASE = os.path.dirname(os.path.abspath(__file__))
scene = bpy.context.scene
scene.render.resolution_percentage = 50
scene.render.image_settings.file_format = "PNG"
scene.render.filepath = os.path.join(BASE, "preview_frames", "frame_####")
try:
    scene.eevee.taa_render_samples = 4
except Exception as e:
    print("[preview-range] taa set failed:", e)
scene.frame_start, scene.frame_end = start, end
bpy.ops.render.render(animation=True)
print(f"[preview-range] done {start}-{end}")
