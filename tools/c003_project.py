#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
C003 投影モデル: ゴボ窓 -> 床パッチ -> 画面座標 の較正・シフト量計算
(2026-11-14 09:18 run で新規作成。08:58 run の次手「/tmp/c003_cam.py 相当の
 投影モデルを再構築してシフト量を計算してから試すこと」への対応。
 /tmp は VM 置き換えで消えるため tools/ に永続化。)

使い方 (読み取り専用。blend は保存しない):
  ~/workspace/tools/blender-5.3.0-linux-x64/blender -b \
    ~/workspace/mv-ef-op/production/C003/c003_v10.blend \
    --python ~/workspace/mv-ef-op/tools/c003_project.py

やること:
  1. .blend 内の実カメラで PATCH_CENTERS 各点の床パッチ(ゴボ窓を SUN_DIR に
     沿って z=0 へ投影した四辺形)を画面ピクセルへ投影し、実測レンダーと照合。
  2. v12 (PATCH_CENTERS[3] (-2.4,-2.2)) の予測も出し、実測 still と照合。
  3. パッチ4 (q4) の画面ヤコビアンを有限差分で求める。
  4. (15,3) パッチ箱 (x156-208, y771-823, ref 151.1 / ren 52.6) を覆い、
     ref 暗部ストライプ (x282-360, y780-830, ref 34-45) にはみ出さない
     q4' をグリッド探索で求める。

前提 (build_c003_v10.py と同一の定数):
  SUN_DIR=(1,-0.10,-0.85)正規化, GOBO_DIST=7.0, WINDOW_SIZE=(1.2,0.9)
  gobo center=(0,0.5,0.6)-SUN_DIR*GOBO_DIST, PATCH_CENTERS は下記。
  DINO パッチ表記は (row, col)。(15,3) = row15,col3 -> x156-208, y771-823。
"""
import bpy
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view

RES_X, RES_Y = 1920, 1080
SUN_DIR = Vector((1.0, -0.10, -0.85)).normalized()
GOBO_DIST = 7.0
WINDOW_SIZE = (1.2, 0.9)  # (ww, wh)
PATCH_CENTERS = [(0.8, 1.2), (0.2, 2.8), (-0.4, 4.4), (-2.4, -2.9)]
Q4_V12 = (-2.4, -2.2)

# (15,3) box と ref 暗部ストライプ (実測 2026-11-14 09:18 run)
BOX = (156, 208, 771, 823)          # x0,x1,y0,y1
DARK = (282, 360, 780, 830)         # ref 34-45 の暗ストライプ


def log(msg):
    print(f"[c003_project] {msg}")


# --- gobo 幾何 (build_c003_v10.py と同一) ---
def gobo_basis():
    z_up = Vector((0, 0, 1))
    u = z_up.cross(SUN_DIR).normalized()
    v = SUN_DIR.cross(u)
    return u, v


U, V = gobo_basis()
GOBO_CENTER = Vector((0, 0.5, 0.6)) - SUN_DIR * GOBO_DIST


def solve_window_center(q):
    qv = Vector((q[0], q[1], 0.0))
    s = (qv - GOBO_CENTER).dot(SUN_DIR)
    p = qv - SUN_DIR * s
    rel = p - GOBO_CENTER
    return rel.dot(U), rel.dot(V)


def floor_patch_quad(q):
    """ゴボ窓 (WINDOW_SIZE) を SUN_DIR に沿って床 z=0 へ投影した四辺形(3D)。"""
    uc, vc = solve_window_center(q)
    ww, wh = WINDOW_SIZE
    corners = []
    for duc, dvc in ((-ww / 2, -wh / 2), (ww / 2, -wh / 2),
                     (ww / 2, wh / 2), (-ww / 2, wh / 2)):
        p3 = GOBO_CENTER + U * (uc + duc) + V * (vc + dvc)
        t = -p3.z / SUN_DIR.z
        corners.append(p3 + SUN_DIR * t)
    return corners


# --- 画面投影 (実カメラ) ---
scene = bpy.context.scene
cam = scene.camera
log(f"camera={cam.name} lens={cam.data.lens} res={scene.render.resolution_x}x{scene.render.resolution_y}")


def proj(p3):
    x, y, d = world_to_camera_view(scene, cam, Vector(p3))
    return (x * RES_X, (1.0 - y) * RES_Y)


def screen_quad(q):
    return [proj(p) for p in floor_patch_quad(q)]


def point_in_tri(px, py, a, b, c):
    def s(p, q, r):
        return (p[0] - r[0]) * (q[1] - r[1]) - (q[0] - r[0]) * (p[1] - r[1])
    d1 = s((px, py), a, b)
    d2 = s((px, py), b, c)
    d3 = s((px, py), c, a)
    neg = (d1 < 0) or (d2 < 0) or (d3 < 0)
    pos = (d1 > 0) or (d2 > 0) or (d3 > 0)
    return not (neg and pos)


def point_in_quad(px, py, quad):
    return (point_in_tri(px, py, quad[0], quad[1], quad[2])
            or point_in_tri(px, py, quad[0], quad[2], quad[3]))


def coverage(quad, box, n=13):
    x0, x1, y0, y1 = box
    hit = tot = 0
    for i in range(n):
        for j in range(n):
            px = x0 + (x1 - x0) * (i + 0.5) / n
            py = y0 + (y1 - y0) * (j + 0.5) / n
            tot += 1
            if point_in_quad(px, py, quad):
                hit += 1
    return hit / tot


# --- 1. 全パッチの v10 画面四辺形 ---
for i, q in enumerate(PATCH_CENTERS):
    quad = screen_quad(q)
    log(f"patch{i} q={q} screen quad=" +
        str([(round(a), round(b)) for a, b in quad]) +
        f" box15,3 coverage={coverage(quad, BOX):.2f}")

# --- 2. v12 予測 (q4=(-2.4,-2.2)) ---
quad12 = screen_quad(Q4_V12)
log(f"v12 q4={Q4_V12} screen quad=" +
    str([(round(a), round(b)) for a, b in quad12]) +
    f" box15,3 coverage={coverage(quad12, BOX):.2f}")

# --- 3. ヤコビアン (q4 付近、有限差分 h=0.05) ---
q4 = PATCH_CENTERS[3]
h = 0.05
cx = sum(p[0] for p in screen_quad(q4)) / 4.0
cy = sum(p[1] for p in screen_quad(q4)) / 4.0
cx_px = sum(p[0] for p in screen_quad((q4[0] + h, q4[1]))) / 4.0
cy_px = sum(p[1] for p in screen_quad((q4[0] + h, q4[1]))) / 4.0
cx_py = sum(p[0] for p in screen_quad((q4[0], q4[1] + h))) / 4.0
cy_py = sum(p[1] for p in screen_quad((q4[0], q4[1] + h))) / 4.0
ex = ((cx_px - cx) / h, (cy_px - cy) / h)
ey = ((cx_py - cx) / h, (cy_py - cy) / h)
log(f"q4 centroid screen=({cx:.0f},{cy:.0f})")
log(f"Jacobian dScreen/dWorldX per +1.0 X = ({ex[0]:+.0f},{ex[1]:+.0f}) px")
log(f"Jacobian dScreen/dWorldY per +1.0 Y = ({ey[0]:+.0f},{ey[1]:+.0f}) px")

# --- 4. グリッド探索 (改良版): 明部ストリップの箱カバー率で評価 ---
# v9 で第4窓は縦桟 4本 (u 方向 0.2/0.4/0.6/0.8、幅 0.16) + 横桟 2本
# (vc±wh/6、幅 0.10) のため、明部は 5x3=15 個の小四辺形。輪郭カバー率では
# なく明部ストリップのカバー率で評価する。箱の平均輝度 151 に対し明部 255・
# 暗部 50 とすると必要明部率は (151-50)/(255-50)=0.49 だが、開口率 0.364
# が上限のため到達可能な箱平均は ~125。暗ストライプへの明部はみ出しを罰する。
def strip_quads(q):
    """第4窓の明部ストリップ 15 個を 3D 床四辺形で返す。"""
    uc, vc = solve_window_center(q)
    ww, wh = WINDOW_SIZE
    u0, u1 = uc - ww / 2, uc + ww / 2
    v0, v1 = vc - wh / 2, vc + wh / 2
    ubars = [u0 + ww * f for f in (0.2, 0.4, 0.6, 0.8)]
    vbars = [vc - wh / 6, vc + wh / 6]
    usections = []
    cur = u0
    for ub in ubars:
        usections.append((cur, ub - 0.08))
        cur = ub + 0.08
    usections.append((cur, u1))
    vsections = []
    cur = v0
    for vb in vbars:
        vsections.append((cur, vb - 0.05))
        cur = vb + 0.05
    vsections.append((cur, v1))
    quads = []
    for a, b in usections:
        for c, d in vsections:
            pts = []
            for uu, vv in ((a, c), (b, c), (b, d), (a, d)):
                p3 = GOBO_CENTER + U * uu + V * vv
                t = -p3.z / SUN_DIR.z
                pts.append(proj(p3 + SUN_DIR * t))
            quads.append(pts)
    return quads


def bright_coverage(q, box, n=13):
    strips = strip_quads(q)
    x0, x1, y0, y1 = box
    hit = tot = 0
    for i in range(n):
        for j in range(n):
            px = x0 + (x1 - x0) * (i + 0.5) / n
            py = y0 + (y1 - y0) * (j + 0.5) / n
            tot += 1
            if any(point_in_quad(px, py, sq) for sq in strips):
                hit += 1
    return hit / tot


best = []
x = -4.4
while x <= -2.0 + 1e-9:
    y = -3.4
    while y <= -2.0 + 1e-9:
        q = (round(x, 2), round(y, 2))
        uc, vc = solve_window_center(q)
        if abs(uc) > 12.0 or abs(vc) > 9.0:
            y += 0.1
            continue
        bcov = bright_coverage(q, BOX)
        bspill = bright_coverage(q, DARK, n=9)
        score = bcov - 1.5 * bspill
        best.append((score, bcov, bspill, q[0], q[1], uc, vc))
        y += 0.1
    x += 0.1
best.sort(key=lambda t: -t[0])
log("top8 q4' candidates (score=brightcov-1.5*brightspill, 開口率上限 0.364):")
for score, bcov, bspill, qx, qy, uc, vc in best[:8]:
    quad = screen_quad((qx, qy))
    log(f"  q4'=({qx},{qy}) score={score:.2f} brightcov={bcov:.2f} "
        f"brightspill={bspill:.2f} uc={uc:.2f} vc={vc:.2f} "
        f"pred_box_mean~{bcov * 255 + (1 - bcov) * 52.6:.0f} (ref 151.1) "
        f"quad={[(round(a), round(b)) for a, b in quad]}")
qv10 = PATCH_CENTERS[3]
log(f"v10 q4={qv10} brightcov={bright_coverage(qv10, BOX):.2f} "
    f"brightspill={bright_coverage(qv10, DARK, n=9):.2f}")
log(f"v12 q4={Q4_V12} brightcov={bright_coverage(Q4_V12, BOX):.2f} "
    f"brightspill={bright_coverage(Q4_V12, DARK, n=9):.2f}")
log("DONE (blend は保存していません)")
