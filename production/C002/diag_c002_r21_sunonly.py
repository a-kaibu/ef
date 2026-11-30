"""C002 R21 切り分け：太陽のみ描画（FILL・スポット・ワールドを 0、コンポジット OFF）。

使い方：
  blender -b <blend> --python diag_c002_r21_sunonly.py -- <out_png>
目的：v6r20 の comp10 オーバーシュート（ref 88.0 vs ren 210.7）が
  (a) 第4窓を通る太陽光そのものの強さか、
  (b) Glare 等のコンポジット／FILL・スポットとの相互作用か、を切り分ける。
  Glare は build スクリプト上 Strength=0.0 だが .blend の実値を併せて確認する。
"""
import sys
import bpy

argv = sys.argv[sys.argv.index("--") + 1:]
out_path = argv[0]

scene = bpy.context.scene

print("=== R21 sun-only isolation ===")
print(f"blend: {bpy.data.filepath}")
print(f"view_transform: {scene.view_settings.view_transform}")
print(f"use_compositing(before): {scene.render.use_compositing}")

# ライトの棚卸し
for ob in bpy.data.objects:
    if ob.type == "LIGHT":
        ld = ob.data
        shadow = getattr(ld, "use_shadow", None)
        print(f"light: {ob.name} type={ld.type} energy={ld.energy} "
              f"color={tuple(round(c, 3) for c in ld.color)} use_shadow={shadow}")
        if ld.type != "SUN":
            ld.energy = 0.0
            print(f"  -> energy set to 0")
# ライトプローブ（間接光）の有無
for ob in bpy.data.objects:
    if ob.type == "LIGHT_PROBE":
        print(f"light probe: {ob.name} type={ob.data.type}")

# ワールド背景を 0 に
for w in bpy.data.worlds:
    try:
        bg = w.node_tree.nodes["Background"]
        print(f"world {w.name}: color={tuple(round(c, 3) for c in bg.inputs[0].default_value[:3])} "
              f"strength(before)={bg.inputs[1].default_value}")
        bg.inputs[1].default_value = 0.0
    except Exception as e:
        print(f"world {w.name}: strength set skipped: {e}")

# コンポジターを完全にバイパス（Glare の寄与を除外）
scene.render.use_compositing = False
print(f"use_compositing(after): {scene.render.use_compositing}")

# .blend 内の Glare 実値を確認（記録用）
try:
    ng = scene.compositing_node_group
    for n in ng.nodes:
        if n.bl_idname == "CompositorNodeGlare":
            print(f"glare node: type={n.inputs['Type'].default_value} "
                  f"threshold={n.inputs['Threshold'].default_value} "
                  f"strength={n.inputs['Strength'].default_value} "
                  f"size={n.inputs['Size'].default_value}")
except Exception as e:
    print(f"glare check skipped: {e}")

# FadeOverlay の F155 での factor（参考）
for ob in bpy.data.objects:
    if ob.name == "FadeOverlay":
        print(f"FadeOverlay present: hide_render={ob.hide_render}")

scene.frame_set(155)
scene.render.filepath = out_path
bpy.ops.render.render(write_still=True)
print(f"rendered sun-only F155 -> {out_path}")
