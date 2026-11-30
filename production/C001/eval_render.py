# eval_render.py - 評価用に任意フレームを低TAAで1枚描く
# 使い方: blender --background c001.blend --python eval_render.py -- <frame> <out.png>
import bpy
import os
import sys

args = sys.argv[sys.argv.index("--") + 1:]
frame = int(args[0]) if args else 110
out = args[1] if len(args) > 1 else "/tmp/eval.png"
scene = bpy.context.scene
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = "PNG"
try:
    scene.eevee.taa_render_samples = 8
except Exception as e:
    print("[eval] taa set failed:", e)
scene.frame_set(frame)
scene.render.filepath = out
bpy.ops.render.render(write_still=True)
print(f"[eval] rendered F{frame} -> {out}")
