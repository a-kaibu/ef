# build_c001.py
# ef - the first tale. OP『悠久の翼』再現制作 C001「紙飛行機を折る手」v1
#
# Blender 5.3.0 ヘッドレスで実行する:
#   blender --background --python build_c001.py -- still   # 構成確認用 F110 1枚
#   blender --background --python build_c001.py -- full    # 本番 (キーフレーム+全編プレビュー)
#   blender --background --python build_c001.py -- build   # .blend 保存のみ
#
# 構成 (リファレンス F95/F103/F110/F120/F130 実測に基づく 2.5D ジオラマ):
#   - カメラは -Z 方向を向き、紙・手は XY 平面上のレイヤーとして配置する
#   - 紙: 折り目 (クリース) で二分したシート。向こう側がフラップとして
#     ヒンジ回転し、折りがアニメーションで閉じていく。フラップ側は
#     逆光でスレートブルーグレーに沈む
#   - 上部には紙の角 (鋭い三角形のチップ) が垂れ、上の手の指が押さえる
#   - 手2つ: プロシージャル (掌=サブディビジョンした立方体、指=球セグメントの連鎖)
#     素材は ShaderToRGB + 定数ランプのトゥーン (スレートブルーの影色+白ハイライト)
#   - 左端: 濃紺の制服 (胴) + 金ボタン。下部手の前腕 + 白いカフス
#   - フェード: カメラ直前の黒プレーン (Emission黒 x Transparent の Mix) の
#     係数をキーフレーム (F1-84 黒 / F100 全開 / F120 全開 / F136 ほぼ黒 / F154 黒)
#
# v1 の目標: 構図・色・動きの骨格の一致。手の造形は様式化を許容する。

import math
import os
import sys

import bpy
from mathutils import Matrix, Vector

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
BLEND_PATH = os.path.join(BASE_DIR, "c001.blend")
RENDERS_DIR = os.path.join(BASE_DIR, "renders")
PREVIEW_DIR = os.path.join(BASE_DIR, "preview_frames")

RES_X, RES_Y, FPS = 1920, 1080, 24
FRAME_START, FRAME_END = 1, 154
KEY_FRAMES = (95, 103, 110, 120)

# ----------------------------------------------------------------------
# 構図パラメータ (ワールド座標: カメラ z=11, z=0 平面で 横 ±4.71 / 縦 ±2.65)
# ----------------------------------------------------------------------
PAPER_RECT = (-3.4, -2.8, 5.0, 3.0)          # x0, y0, x1, y1
CREASE_P0 = Vector((0.28, 1.64))             # 折り目 上端
CREASE_P1 = Vector((3.11, -2.12))            # 折り目 下端
TIP_BASE_L = Vector((-1.70, 1.96))           # 紙の角チップ 基部左
TIP_BASE_R = Vector((0.47, 1.75))            # 紙の角チップ 基部右
TIP_APEX = Vector((-0.75, 0.11))             # 紙の角チップ 先端
TIP_APEX_Z = 0.30                            # チップ先端の浮き (カメラ側 +Z)

TOP_HAND_POS = (-0.30, 2.42, 0.38)
TOP_HAND_ROT = (-0.35, 0.0, 2.94)
TOP_HAND_SCALE = 1.05
BOT_HAND_POS = (-1.80, -1.30, 0.24)
BOT_HAND_ROT = (-0.12, 0.0, -1.45)
BOT_HAND_SCALE = 1.55

KEY_LIGHT_ENERGY = 170.0
SUN_ENERGY = 1.15


def log(msg):
    print("[c001] " + msg)


# ----------------------------------------------------------------------
# ユーティリティ
# ----------------------------------------------------------------------
def link(obj):
    bpy.context.collection.objects.link(obj)
    return obj


def set_parent(child, parent):
    child.parent = parent
    child.matrix_parent_inverse = Matrix.Identity(4)
    child.location = (0, 0, 0)
    child.rotation_euler = (0, 0, 0)
    child.scale = (1, 1, 1)


def key(obj, attr, frame, value):
    setattr(obj, attr, value)
    obj.keyframe_insert(attr, frame=frame)


# ----------------------------------------------------------------------
# マテリアル
# ----------------------------------------------------------------------
def toon_material(name, shadow, mid, high, mid_pos=0.28, high_pos=0.62):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    out = nt.nodes["Material Output"]
    diff = nt.nodes.new("ShaderNodeBsdfDiffuse")
    diff.location = (-600, 0)
    diff.inputs["Color"].default_value = (*mid, 1.0)
    diff.inputs["Roughness"].default_value = 1.0
    s2r = nt.nodes.new("ShaderNodeShaderToRGB")
    s2r.location = (-400, 0)
    # ShaderToRGB の出力は照明強度で 1 を超えるため、ランプ入力を減衰させる
    mul = nt.nodes.new("ShaderNodeMath")
    mul.operation = "MULTIPLY"
    mul.inputs[1].default_value = 0.6
    mul.location = (-200, 0)
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.location = (0, 0)
    ramp.color_ramp.interpolation = "CONSTANT"
    ramp.color_ramp.elements[0].position = 0.0
    ramp.color_ramp.elements[0].color = (*shadow, 1.0)
    ramp.color_ramp.elements[1].position = mid_pos
    ramp.color_ramp.elements[1].color = (*mid, 1.0)
    el = ramp.color_ramp.elements.new(high_pos)
    el.color = (*high, 1.0)
    nt.links.new(diff.outputs["BSDF"], s2r.inputs["Shader"])
    nt.links.new(s2r.outputs["Color"], mul.inputs[0])
    nt.links.new(mul.outputs["Value"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], out.inputs["Surface"])
    return mat


def principled(name, color, roughness=0.9, emission=None, emission_strength=0.0,
               metallic=0.0):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = (*color, 1.0)
    bsdf.inputs["Roughness"].default_value = roughness
    bsdf.inputs["Metallic"].default_value = metallic
    if emission is not None:
        bsdf.inputs["Emission Color"].default_value = (*emission, 1.0)
        bsdf.inputs["Emission Strength"].default_value = emission_strength
    return mat


# ----------------------------------------------------------------------
# 紙 (折り目で2分割したシート + チップ + 折り目ライン)
# ----------------------------------------------------------------------
def signed_dist(p, p0, d):
    # 折り目方向 d に対する符号付き距離 (正 = フラップ側)
    return d.x * (p.y - p0.y) - d.y * (p.x - p0.x)


def clip_polygon(poly, p0, d, keep_positive):
    out = []
    n = len(poly)
    for i in range(n):
        cur = poly[i]
        prev = poly[i - 1]
        dc = signed_dist(cur, p0, d)
        dp = signed_dist(prev, p0, d)
        cur_in = dc >= -1e-6 if keep_positive else dc <= 1e-6
        prev_in = dp >= -1e-6 if keep_positive else dp <= 1e-6
        if cur_in != prev_in:
            t = dp / (dp - dc)
            out.append(prev + (cur - prev) * t)
        if cur_in:
            out.append(cur)
    return out


def polygon_object(name, pts2d, z, mat):
    verts = [(p.x, p.y, z) for p in pts2d]
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], [tuple(range(len(verts)))])
    me.update()
    ob = bpy.data.objects.new(name, me)
    link(ob)
    if mat:
        ob.data.materials.append(mat)
    return ob


def build_paper(mats):
    x0, y0, x1, y1 = PAPER_RECT
    rect = [Vector((x0, y0)), Vector((x1, y0)), Vector((x1, y1)), Vector((x0, y1))]
    d = (CREASE_P1 - CREASE_P0)
    d.normalize()

    main_poly = clip_polygon(rect, CREASE_P0, d, keep_positive=False)
    flap_poly = clip_polygon(rect, CREASE_P0, d, keep_positive=True)
    log(f"paper: main {len(main_poly)} verts / flap {len(flap_poly)} verts")

    main = polygon_object("PaperMain", main_poly, 0.0, mats["paper"])
    sol = main.modifiers.new("thickness", "SOLIDIFY")
    sol.thickness = 0.015

    # フラップ: 折り目を軸にしたヒンジ配下に置く
    hinge = link(bpy.data.objects.new("FoldHinge", None))
    hinge.location = (CREASE_P0.x, CREASE_P0.y, 0.0)
    hinge.rotation_euler = (0, 0, math.atan2(d.y, d.x))
    bpy.context.view_layer.update()
    inv = hinge.matrix_world.inverted()
    flap_local = [(inv @ Vector((p.x, p.y, 0.0))) for p in flap_poly]
    flap = polygon_object("PaperFlap", [Vector((v.x, v.y)) for v in flap_local],
                          0.0, mats["flap"])
    # polygon_object は XY 平面に作るので、ローカル座標をそのまま頂点に使う
    for i, v in enumerate(flap_local):
        flap.data.vertices[i].co = (v.x, v.y, 0.0)
    set_parent(flap, hinge)
    sol = flap.modifiers.new("thickness", "SOLIDIFY")
    sol.thickness = 0.015

    # 折り目の細い線
    mid = (CREASE_P0 + CREASE_P1) * 0.5
    length = (CREASE_P1 - CREASE_P0).length
    bpy.ops.mesh.primitive_cube_add(location=(mid.x, mid.y, 0.016))
    line = bpy.context.object
    line.name = "CreaseLine"
    line.scale = (length * 0.5, 0.011, 0.004)
    line.rotation_euler = (0, 0, math.atan2(d.y, d.x))
    line.data.materials.append(mats["crease"])

    # 紙の角チップ (基部ヒンジ配下)
    base_mid = (TIP_BASE_L + TIP_BASE_R) * 0.5
    base_dir = TIP_BASE_R - TIP_BASE_L
    tip_hinge = link(bpy.data.objects.new("TipHinge", None))
    tip_hinge.location = (base_mid.x, base_mid.y, 0.02)
    tip_hinge.rotation_euler = (0, 0, math.atan2(base_dir.y, base_dir.x))
    bpy.context.view_layer.update()
    inv = tip_hinge.matrix_world.inverted()
    tip_world = [Vector((TIP_BASE_L.x, TIP_BASE_L.y, 0.03)),
                 Vector((TIP_BASE_R.x, TIP_BASE_R.y, 0.03)),
                 Vector((TIP_APEX.x, TIP_APEX.y, TIP_APEX_Z))]
    tip_local = [inv @ p for p in tip_world]
    tip = polygon_object("PaperTip", [Vector((v.x, v.y)) for v in tip_local],
                         0.0, mats["paper"])
    for i, v in enumerate(tip_local):
        tip.data.vertices[i].co = (v.x, v.y, v.z)
    set_parent(tip, tip_hinge)

    return hinge, tip_hinge


# ----------------------------------------------------------------------
# 手 (プロシージャル)
# ----------------------------------------------------------------------
FINGERS = {
    # name: (knuckle_x, lengths, radius_scale, base_rot_z, base_curl)
    "index": (-0.40, (0.36, 0.25, 0.19), 1.00, 0.06, 0.10),
    "middle": (-0.14, (0.40, 0.28, 0.21), 1.05, 0.00, 0.08),
    "ring": (0.13, (0.37, 0.26, 0.20), 1.00, -0.05, 0.12),
    "pinky": (0.38, (0.28, 0.20, 0.16), 0.85, -0.10, 0.16),
}
JOINT_CURLS = (0.28, 0.34)  # 第1関節 / 第2関節 の追加カール (rad, 掌側へ)


def make_segment(name, radius, length, mat):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=20, ring_count=10, radius=1.0)
    seg = bpy.context.object
    seg.name = name
    seg.scale = (radius, length * 0.62, radius * 0.88)
    seg.location = (0, length * 0.40, 0)
    seg.data.materials.append(mat)
    return seg


def make_finger(hand_name, fname, spec, parent, mat, curl_scale=1.0):
    kx, lengths, rscale, base_rz, base_curl = spec
    pivots = []
    radii = (0.105 * rscale, 0.094 * rscale, 0.082 * rscale)
    par = parent
    for i, (length, radius) in enumerate(zip(lengths, radii)):
        piv = link(bpy.data.objects.new(f"{hand_name}_{fname}_j{i}", None))
        piv.parent = par
        if i == 0:
            piv.location = (kx, 0.60, 0.10)
            piv.rotation_euler = (-base_curl * curl_scale, 0, base_rz)
        else:
            piv.location = (0, lengths[i - 1], 0)
            piv.rotation_euler = (-JOINT_CURLS[i - 1] * curl_scale, 0, 0)
        seg = make_segment(f"{hand_name}_{fname}_s{i}", radius, length, mat)
        seg.parent = piv
        seg.matrix_parent_inverse = Matrix.Identity(4)
        pivots.append(piv)
        par = piv
    return pivots


def make_thumb(hand_name, parent, mat, curl_scale=1.0):
    pivots = []
    lengths = (0.32, 0.26)
    radii = (0.115, 0.100)
    par = parent
    for i, (length, radius) in enumerate(zip(lengths, radii)):
        piv = link(bpy.data.objects.new(f"{hand_name}_thumb_j{i}", None))
        piv.parent = par
        if i == 0:
            piv.location = (-0.52, -0.28, 0.06)
            piv.rotation_euler = (-0.18 * curl_scale, 0, 0.95)
        else:
            piv.location = (0, lengths[i - 1], 0)
            piv.rotation_euler = (-0.30 * curl_scale, 0, 0)
        seg = make_segment(f"{hand_name}_thumb_s{i}", radius, length, mat)
        seg.parent = piv
        seg.matrix_parent_inverse = Matrix.Identity(4)
        pivots.append(piv)
        par = piv
    return pivots


def make_hand(name, mat, curl_scale=1.0):
    group = link(bpy.data.objects.new(name, None))
    bpy.ops.mesh.primitive_cube_add(size=1.0)
    palm = bpy.context.object
    palm.name = name + "_palm"
    palm.scale = (1.10, 1.42, 0.30)
    palm.parent = group
    palm.matrix_parent_inverse = Matrix.Identity(4)
    sub = palm.modifiers.new("round", "SUBSURF")
    sub.levels = 2
    sub.render_levels = 2
    palm.data.materials.append(mat)
    fingers = {}
    for fname, spec in FINGERS.items():
        fingers[fname] = make_finger(name, fname, spec, group, mat, curl_scale)
    fingers["thumb"] = make_thumb(name, group, mat, curl_scale)
    return group, fingers


def cylinder_between(name, p_from, p_to, radius, mat, depth_scale=1.0):
    a, b = Vector(p_from), Vector(p_to)
    dirv = b - a
    length = dirv.length * depth_scale
    bpy.ops.mesh.primitive_cylinder_add(radius=radius, depth=length,
                                        vertices=24)
    ob = bpy.context.object
    ob.name = name
    ob.location = (a + b) * 0.5
    ob.rotation_mode = "QUATERNION"
    ob.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(
        dirv.normalized())
    ob.data.materials.append(mat)
    return ob


# ----------------------------------------------------------------------
# シーン構築
# ----------------------------------------------------------------------
def build_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.render.engine = "BLENDER_EEVEE"
    scene.render.resolution_x = RES_X
    scene.render.resolution_y = RES_Y
    scene.render.resolution_percentage = 100
    scene.render.fps = FPS
    scene.render.fps_base = 1.0
    scene.frame_start = FRAME_START
    scene.frame_end = FRAME_END
    scene.view_settings.view_transform = "Standard"
    scene.view_settings.look = "None"
    try:
        scene.eevee.taa_render_samples = 32
        scene.eevee.use_raytracing = False
    except Exception as e:
        log(f"eevee settings skipped: {e}")

    world = bpy.data.worlds.new("World")
    scene.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes["Background"]
    bg.inputs[0].default_value = (0.045, 0.038, 0.032, 1.0)
    bg.inputs[1].default_value = 1.0

    mats = {
        "skin": toon_material("SkinToon", (0.20, 0.26, 0.31), (0.50, 0.59, 0.65),
                              (0.93, 0.96, 0.95)),
        "paper": principled("PaperCream", (0.97, 0.92, 0.80), 0.85,
                            emission=(1.0, 0.93, 0.78), emission_strength=0.15),
        "flap": principled("PaperFlapSlate", (0.36, 0.44, 0.50), 0.92,
                           emission=(0.30, 0.37, 0.42), emission_strength=0.06),
        "crease": principled("CreaseLine", (0.45, 0.47, 0.47), 1.0),
        "navy": toon_material("UniformNavy", (0.015, 0.02, 0.045),
                              (0.05, 0.07, 0.13), (0.15, 0.19, 0.29)),
        "cuff": toon_material("CuffWhite", (0.35, 0.37, 0.38), (0.75, 0.77, 0.77),
                              (0.97, 0.98, 0.98)),
        "gold": principled("ButtonGold", (0.83, 0.62, 0.25), 0.35, metallic=1.0),
        "tie": principled("TieRed", (0.35, 0.05, 0.06), 0.9),
        "backdrop": principled("Backdrop", (0.145, 0.115, 0.088), 1.0),
        "backdrop_warm": principled("BackdropWarm", (0.50, 0.42, 0.315), 1.0,
                                    emission=(0.45, 0.36, 0.24),
                                    emission_strength=0.30),
    }

    # 背景 (暗い暖色の壁 + 右上の暖かい光の面)
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=(0, 0, -2.6))
    bd = bpy.context.object
    bd.name = "Backdrop"
    bd.scale = (34, 20, 1)
    bd.data.materials.append(mats["backdrop"])
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=(5.6, 1.6, -2.3))
    bw = bpy.context.object
    bw.name = "BackdropWarm"
    bw.scale = (9, 7, 1)
    bw.data.materials.append(mats["backdrop_warm"])

    # 紙と手
    hinge, tip_hinge = build_paper(mats)
    top_hand, top_fingers = make_hand("TopHand", mats["skin"], curl_scale=1.15)
    top_hand.location = TOP_HAND_POS
    top_hand.rotation_euler = TOP_HAND_ROT
    top_hand.scale = (TOP_HAND_SCALE,) * 3
    bot_hand, bot_fingers = make_hand("BottomHand", mats["skin"], curl_scale=0.8)
    bot_hand.location = BOT_HAND_POS
    bot_hand.rotation_euler = BOT_HAND_ROT
    bot_hand.scale = (BOT_HAND_SCALE,) * 3

    # 左端: 制服の胴 + 金ボタン + 赤いネクタイの端
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(-4.25, 0.1, 0.05))
    torso = bpy.context.object
    torso.name = "TorsoUniform"
    torso.scale = (1.55, 6.6, 0.55)
    torso.rotation_euler = (0, 0, 0.05)
    torso.data.materials.append(mats["navy"])
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.13,
                                         location=(-3.58, -0.30, 0.40))
    btn = bpy.context.object
    btn.name = "GoldButton"
    btn.data.materials.append(mats["gold"])
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(-4.55, 2.50, 0.15))
    tie = bpy.context.object
    tie.name = "TieEdge"
    tie.scale = (0.16, 0.9, 0.1)
    tie.rotation_euler = (0, 0, 0.2)
    tie.data.materials.append(mats["tie"])

    # 上の手の袖 / 下の手の前腕 + カフス
    cylinder_between("TopSleeve", (-0.55, 3.1, 0.30), (-0.95, 4.6, 0.36),
                     0.34, mats["navy"])
    cylinder_between("Forearm", (-5.0, -2.35, 0.16), (-2.90, -1.44, 0.20),
                     0.44, mats["navy"], depth_scale=1.35)
    cuff_a = Vector((-5.0, -2.35, 0.17)) + Vector((2.10, 0.91, 0.03)) * 0.74
    cuff_b = Vector((-5.0, -2.35, 0.17)) + Vector((2.10, 0.91, 0.03)) * 0.85
    cylinder_between("CuffStripe", tuple(cuff_a), tuple(cuff_b), 0.45,
                     mats["cuff"])

    # ライト
    key_data = bpy.data.lights.new("KeyArea", "AREA")
    key_data.energy = KEY_LIGHT_ENERGY
    key_data.shape = "RECTANGLE"
    key_data.size = 5.0
    key_data.size_y = 3.5
    key_data.color = (1.0, 0.95, 0.86)
    key = link(bpy.data.objects.new("KeyArea", key_data))
    key.location = (2.0, 1.5, 6.0)

    sun_data = bpy.data.lights.new("Sun", "SUN")
    sun_data.energy = SUN_ENERGY
    sun_data.angle = 0.35
    sun_data.color = (0.95, 0.98, 1.0)
    sun = link(bpy.data.objects.new("Sun", sun_data))
    sun.rotation_euler = (0.85, -0.30, 0.20)

    fill_data = bpy.data.lights.new("FillPoint", "POINT")
    fill_data.energy = 10.0
    fill_data.color = (1.0, 0.9, 0.78)
    fill = link(bpy.data.objects.new("FillPoint", fill_data))
    fill.location = (3.6, 2.4, 3.2)

    # カメラ
    cam_data = bpy.data.cameras.new("Cam")
    cam_data.lens = 42
    cam = link(bpy.data.objects.new("Cam", cam_data))
    cam.location = (0, 0, 11.3)
    scene.camera = cam

    # フェード用 黒オーバーレイ (カメラ子)
    fade_mat = bpy.data.materials.new("FadeBlack")
    fade_mat.use_nodes = True
    nt = fade_mat.node_tree
    out = nt.nodes["Material Output"]
    nt.nodes.remove(nt.nodes["Principled BSDF"])
    mix = nt.nodes.new("ShaderNodeMixShader")
    transp = nt.nodes.new("ShaderNodeBsdfTransparent")
    emit = nt.nodes.new("ShaderNodeEmission")
    emit.inputs["Color"].default_value = (0, 0, 0, 1)
    emit.inputs["Strength"].default_value = 1.0
    nt.links.new(transp.outputs["BSDF"], mix.inputs[1])
    nt.links.new(emit.outputs["Emission"], mix.inputs[2])
    nt.links.new(mix.outputs["Shader"], out.inputs["Surface"])
    try:
        fade_mat.surface_render_method = "BLENDED"
    except Exception as e:
        log(f"surface_render_method skipped: {e}")
    bpy.ops.mesh.primitive_plane_add(size=1.0)
    fade = bpy.context.object
    fade.name = "FadeOverlay"
    fade.scale = (1.6, 1.0, 1.0)
    fade.data.materials.append(fade_mat)
    fade.parent = cam
    fade.matrix_parent_inverse = Matrix.Identity(4)
    fade.location = (0, 0, -0.55)
    fade.rotation_euler = (0, 0, 0)
    for prop in ("visible_shadow", "visible_diffuse", "visible_glossy",
                 "visible_transmission", "visible_volume_scatter"):
        if hasattr(fade, prop):
            setattr(fade, prop, False)

    # コンポジター: 軽いブルーム
    try:
        ng = bpy.data.node_groups.new("Compositor", "CompositorNodeTree")
        scene.compositing_node_group = ng
        ng.interface.new_socket(name="Image", in_out="INPUT",
                                socket_type="NodeSocketColor")
        ng.interface.new_socket(name="Image", in_out="OUTPUT",
                                socket_type="NodeSocketColor")
        rl = ng.nodes.new("CompositorNodeRLayers")
        gl = ng.nodes.new("CompositorNodeGlare")
        gout = ng.nodes.new("NodeGroupOutput")
        gl.inputs["Type"].default_value = "Bloom"
        gl.inputs["Threshold"].default_value = 0.9
        gl.inputs["Strength"].default_value = 0.4
        gl.inputs["Size"].default_value = 0.7
        ng.links.new(rl.outputs["Image"], gl.inputs["Image"])
        ng.links.new(gl.outputs["Image"], gout.inputs["Image"])
        log("compositor: bloom glare set")
    except Exception as e:
        log(f"compositor skipped: {e}")

    # ------------------------------------------------------------------
    # アニメーション
    # ------------------------------------------------------------------
    # 折り (ヒンジ回転 X: 正でフラップがカメラ側へ起き上がる)
    for f, v in ((80, 0.05), (110, 0.16), (140, 0.30)):
        hinge.rotation_euler.x = v
        hinge.keyframe_insert("rotation_euler", index=0, frame=f)
    # チップの押し下げ (上の手と同期)
    for f, v in ((90, 0.0), (115, 0.20), (140, 0.22)):
        tip_hinge.rotation_euler.x = v
        tip_hinge.keyframe_insert("rotation_euler", index=0, frame=f)
    # 上の手: 押さえ動作
    for f, pos in ((85, (-0.30, 2.54, 0.40)), (108, (-0.28, 2.40, 0.37)),
                   (140, (-0.28, 2.40, 0.37))):
        top_hand.location = pos
        top_hand.keyframe_insert("location", frame=f)
    # 下の手: 保持 -> つまみ (F112 -> F126)
    for f, pos, rz in ((85, BOT_HAND_POS, BOT_HAND_ROT[2]),
                       (112, BOT_HAND_POS, BOT_HAND_ROT[2]),
                       (126, (-1.66, -1.22, 0.24), -1.36),
                       (154, (-1.66, -1.22, 0.24), -1.36)):
        bot_hand.location = pos
        bot_hand.keyframe_insert("location", frame=f)
        bot_hand.rotation_euler.z = rz
        bot_hand.keyframe_insert("rotation_euler", index=2, frame=f)
    # 下の手の指カール (つまみで強める)
    for fname in ("index", "middle", "ring"):
        p1, p2 = bot_fingers[fname][1], bot_fingers[fname][2]
        for f, add in ((112, 0.0), (126, -0.16)):
            p1.rotation_euler.x = -JOINT_CURLS[0] * 0.8 + add
            p1.keyframe_insert("rotation_euler", index=0, frame=f)
            p2.rotation_euler.x = -JOINT_CURLS[1] * 0.8 + add * 1.2
            p2.keyframe_insert("rotation_euler", index=0, frame=f)
    # カメラ: 緩やかな寄り
    for f, loc in ((1, (0, 0, 11.45)), (154, (0.15, -0.05, 10.75))):
        cam.location = loc
        cam.keyframe_insert("location", frame=f)
    # フェード
    fac = mix.inputs[0]
    for f, v in ((1, 1.0), (84, 1.0), (100, 0.0), (120, 0.0), (136, 0.92),
                 (154, 1.0)):
        fac.default_value = v
        fac.keyframe_insert("default_value", frame=f)

    bpy.ops.wm.save_as_mainfile(filepath=BLEND_PATH, check_existing=False)
    log(f"saved: {BLEND_PATH}")
    return scene


# ----------------------------------------------------------------------
# レンダー
# ----------------------------------------------------------------------
def render_stills(scene, frames):
    os.makedirs(RENDERS_DIR, exist_ok=True)
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    for f in frames:
        scene.frame_set(f)
        scene.render.filepath = os.path.join(RENDERS_DIR, f"key_F{f:03d}.png")
        bpy.ops.render.render(write_still=True)
        log(f"rendered key F{f}")


def render_preview(scene):
    os.makedirs(PREVIEW_DIR, exist_ok=True)
    scene.render.resolution_percentage = 50
    scene.render.image_settings.file_format = "PNG"
    scene.render.filepath = os.path.join(PREVIEW_DIR, "frame_####")
    scene.frame_start, scene.frame_end = FRAME_START, FRAME_END
    bpy.ops.render.render(animation=True)
    log("preview sequence rendered")


def main():
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else ["build"]
    mode = args[0] if args else "build"
    scene = build_scene()
    if mode == "still":
        frame = int(args[1]) if len(args) > 1 else 110
        render_stills(scene, (frame,))
    elif mode == "keys":
        render_stills(scene, KEY_FRAMES)
    elif mode == "full":
        render_stills(scene, KEY_FRAMES)
        render_preview(scene)
    log(f"mode={mode} done")


main()
