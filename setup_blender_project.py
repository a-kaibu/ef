# setup_blender_project.py
# ef - the first tale. OP『悠久の翼』Blender再現プロジェクト 初期セットアップ
#
# 使い方（Blenderが入ったマシンで実行する）:
#   1. Blenderの Scripting ワークスペースでこのファイルを開いて Run Script
#      またはコマンドラインから:
#        blender --background --python setup_blender_project.py
#   2. 同じフォルダに ef-op-setup.blend が保存される
#   3. その .blend を開いて制作を開始する
#
# やること:
#   - シーン設定: 1920x1080 / 24fps / F1-3493（カット表と一致）
#   - カメラ REF_Cam に全フレーム画像シーケンスを背景画像として設定
#     （カメラビューで現フレームのリファレンスが見える）
#   - Video Sequencer に同じ画像シーケンスを REF_frames ストリップとして追加
#   - タイムラインに全78カットの開始マーカー C001-C078 (+ END) を追加
#
# 前提: このスクリプトと同じフォルダに frames/frame_000001.jpg ... frame_003493.jpg
#       と shotlist.json があること（プリプロダクション完了済みの構成）。
# 注意: 実機検証済み (2026-11-11, このVMに Blender 4.2.23 LTS を導入し
#       ヘッドレス実行で ef-op-setup.blend 生成 + 開き直し検証まで確認)。
#       初回実機実行で見つけた2件のバグ (TimelineMarker.selected、
#       Sequencer の連番自動検出なし) は修正済み。
#       2026-11-11 に Blender 5.3.0 でも再検証: SequenceEditor.sequences が
#       strips に改名されていたため互換コードを追加 (4.x でも動作する)。
#       実行時にエラーが出たら、表示された行番号とメッセージをななに伝えてほしい。
#       対応するBlenderバージョン: 4.2 / 5.3 で検証済み。

import os
import json

import bpy

# ----------------------------------------------------------------------
# パスと基本定数（カット表 shotlist.json / フレーム実測と一致）
# ----------------------------------------------------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FRAMES_DIR = os.path.join(BASE_DIR, "frames")
SHOTLIST_JSON = os.path.join(BASE_DIR, "shotlist.json")
BLEND_PATH = os.path.join(BASE_DIR, "ef-op-setup.blend")

FRAME_START = 1
FRAME_END = 3493
FPS = 24
RES_X = 1920
RES_Y = 1080

FIRST_FRAME = os.path.join(FRAMES_DIR, "frame_000001.jpg")


def log(msg):
    print("[setup] " + msg)


# ----------------------------------------------------------------------
# 1. シーン基本設定
# ----------------------------------------------------------------------
scene = bpy.context.scene
scene.render.resolution_x = RES_X
scene.render.resolution_y = RES_Y
scene.render.resolution_percentage = 100
scene.render.fps = FPS
scene.render.fps_base = 1.0
scene.frame_start = FRAME_START
scene.frame_end = FRAME_END
scene.frame_step = 1
scene.frame_current = FRAME_START
scene.render.filepath = os.path.join(BASE_DIR, "render", "frame_####")
scene.render.image_settings.file_format = "PNG"
scene.render.image_settings.color_mode = "RGB"
log(f"scene: {RES_X}x{RES_Y} {FPS}fps F{FRAME_START}-{FRAME_END}")

# ----------------------------------------------------------------------
# 2. カメラ + 背景リファレンス画像シーケンス
# ----------------------------------------------------------------------
cam_data = bpy.data.cameras.new("REF_Cam")
cam_data.lens = 50
cam_obj = bpy.data.objects.new("REF_Cam", cam_data)
bpy.context.collection.objects.link(cam_obj)
cam_obj.location = (0.0, -12.0, 0.0)
cam_obj.rotation_euler = (1.57079632679, 0.0, 0.0)  # X+90度: 位置(0,-12,0)から原点(+Y)方向を向く
scene.camera = cam_obj
log("camera REF_Cam created")

if os.path.isfile(FIRST_FRAME):
    img = bpy.data.images.load(FIRST_FRAME)
    img.source = "SEQUENCE"
    img.name = "REF_frames"
    bg = cam_data.background_images.new()
    bg.image = img
    bg.image_user.frame_start = FRAME_START
    bg.image_user.frame_duration = FRAME_END - FRAME_START + 1
    bg.image_user.use_auto_refresh = True
    bg.alpha = 0.5
    bg.frame_method = "FIT"
    bg.show_background_image = True
    cam_data.show_background_images = True
    log(f"camera background: image sequence {FRAMES_DIR} (3493 frames)")
else:
    log(f"WARNING: first frame not found: {FIRST_FRAME} "
        "(camera background skipped)")

# ----------------------------------------------------------------------
# 3. Video Sequencer にリファレンス画像シーケンスを追加
# ----------------------------------------------------------------------
if os.path.isfile(FIRST_FRAME):
    seq_editor = scene.sequence_editor_create()
    # Blender 5.x で SequenceEditor.sequences は strips に改名された
    # (5.3.0 実機で AttributeError を確認)。4.x 互換のためフォールバックする。
    strip_coll = getattr(seq_editor, "strips", None)
    if strip_coll is None:
        strip_coll = seq_editor.sequences
    strip = strip_coll.new_image(
        "REF_frames", FIRST_FRAME, 1, FRAME_START
    )
    # 実機検証 (Blender 4.2.23) で判明: sequences.new_image() は指定ファイル
    # 1枚だけのストリップを作り、連番を自動検出しない。単フレームのまま
    # frame_final_end を伸ばすと先頭フレームの静止画が引き伸ばされるだけ
    # なので、残りの連番ファイルを elements に追加して真のシーケンスにする。
    existing = {el.filename for el in strip.elements}
    missing = 0
    for n in range(FRAME_START + 1, FRAME_END + 1):
        fname = f"frame_{n:06d}.jpg"
        if fname in existing:
            continue
        if os.path.isfile(os.path.join(FRAMES_DIR, fname)):
            strip.elements.append(fname)
        else:
            missing += 1
    if missing:
        log(f"WARNING: {missing} frame files missing in {FRAMES_DIR} "
            f"(sequencer strip has {len(strip.elements)} elements)")
    log(f"sequencer: REF_frames strip F{strip.frame_final_start}-"
        f"F{strip.frame_final_end} ({len(strip.elements)} elements)")
else:
    log("WARNING: first frame not found (sequencer strip skipped)")

# ----------------------------------------------------------------------
# 4. カットマーカー (shotlist.json から全78カット)
# ----------------------------------------------------------------------
cuts = []
if os.path.isfile(SHOTLIST_JSON):
    with open(SHOTLIST_JSON, "r", encoding="utf-8") as f:
        cuts = json.load(f)
    log(f"shotlist: {len(cuts)} cuts loaded")
else:
    log(f"WARNING: shotlist not found: {SHOTLIST_JSON} (markers skipped)")

for cut in cuts:
    code = cut.get("code")
    start = cut.get("start")
    if code and isinstance(start, int):
        marker = scene.timeline_markers.new(name=code, frame=start)
        # Blender 4.x の TimelineMarker に selected は無い (正しくは select)。
        # 実機検証 (4.2.23) で AttributeError になったため修正。
        marker.select = False
if cuts:
    scene.timeline_markers.new(name="END", frame=FRAME_END)
    log(f"markers: {len(cuts)} cut markers + END at F{FRAME_END}")

# ----------------------------------------------------------------------
# 5. 保存
# ----------------------------------------------------------------------
bpy.ops.wm.save_as_mainfile(filepath=BLEND_PATH, check_existing=False)
log(f"saved: {BLEND_PATH}")
log("done. Open ef-op-setup.blend and start with C001.")
