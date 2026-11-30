# v6r36 (2026-11-16 16:48 JST 定時 run): R36 — 六角形＋上面クアッド（単一変数）。
# v6r19 土台（現行最良）。R35 は (11,25) を回復（0.499→0.557）したが白筋は
# 再現できず (11,26) は不動（0.449→0.453）、DINO 73.52% / SSIM 0.5111 で却下。
# 原因：箱キャップの上面は回転中心（自中心 z 0.955）のため R31 背上面より
# y が 0.035 低く、スクリーン y621-688 に出た（白筋は y608-615）。
# R36 は箱キャップを廃し、R31 矩形背の上面と同一平面のクアッドを置く
# （前縁 y=-0.2185, z=0.9803／後縁 y=-0.1789, z=0.9747、x -0.2296..-0.1562）。
# 判定：平均 DINO・平均 SSIM とも v6r19 (74.05% / 0.5111) を上回れば採用。
# v6r32 (2026-11-16 14:48 JST 定時 run): R32 — 第2椅子背を台形五角形メッシュに置換（単一変数）。
# v6r19 土台（現行最良）。R31 の矩形背は (19,31) 0.127→0.577 等の下部を改善したが、
# 輝帯 (x1456-1716・y668-874、ref lum 73-88) を覆い (15,28) -0.27・(16,30) -0.24・
# (19,25) -0.31 と悪化し、平均 DINO 74.09% / SSIM 0.5102 で却下（12連続却下）。
# ref 椅子背の形状（クロップ目視＋輝度確認）：上端は (1115,610)->(1625,930) の急斜線
# （傾き 0.63）、右端は (1625,930)->(1675,1080) でほぼ垂直、下端はフレーム下端で切れる。
# 13:58 run の「(1470,690)->(1780,1075)」は誤読（(1470,800)/(1530,800) が ref で明るい
# 床＝上端線より上にあるため）と判明し、R32 はクロップ確認の形状に従う。
# 五角形：TL(1344,754)＝ref 上端線上の点、TR(1625,930)＝ref 右上隅、BR(1675,1080)、
# BM(1550,1080)＝下端ニ—（(20,30)/(19,29)/(19,30) の被覆維持）、BL(1281,938) 不変。
# 頂点は diag_c002_r32_proj2.py の逆投影（往復誤差 <1px）。ポストは新上端・右端に
# 合わせて短縮（左 z 0.7921、右 z 0.6724）。ChairRight・座面・脚は不変。
# 判定：平均 DINO・平均 SSIM とも v6r19 (74.05% / 0.5111) を上回れば採用。
# v6r31 (2026-11-16 13:58 JST 定時 run): R31 — 第2椅子背フルハイト追加（単一変数）。
# v6r19 土台（現行最良）。ChairRight は不変（(14,24) を守る）。R27 の証拠：
# ChairRight を (1.20,1.4425,-0.24) へ +X 移動すると (19,31) 0.124→0.596、
# (19,30) 0.32→0.59、(20,30) 0.29→0.78、(19,29) 0.29→0.74 と改善したが、
# 旧位置を空けた代償で (14,24) 0.22→0.09、(13,23) 0.66→0.15、(12,23) 0.75→0.20
# などが崩壊し平均 DINO 74.05%→73.45% で却下。R30 の低カードは椅子背の形状・
# 構造が無く (19,31) 0.129 で失敗。R31 は ChairRight を残したまま、R27 と同一位置に
# 第2の椅子を丸ごと追加し、R27 の被覆だけを再現する（椅子背 bbox x1282-1728・
# y604-1072、ChairRight 背 x1100-1505 との和集合 x1100-1728 は ref x1050-1780 に近い）。
# 座面の z-fighting 回避のため第2椅子全体を z -0.005 下げる（背上端の画面シフト数 px・無視可）。
# 判定：平均 DINO・平均 SSIM とも v6r19 (74.05% / 0.5111) を上回れば採用。
# v6r19 (2026-11-16 03:38 JST 定時 run): R19 — 明デカールのアルベド 0.14→0.28（×2）。
# v6r10 土台（現行最良）。R16（明デカール単独・アルベド 0.14）は DINO +0.13 / SSIM +0.0021 と
# 微増方向だったが、明帯は lum 44.7→52.1（ref 65–79）と目標に届かず。02:48 run の次手 (a) として
# アルベド ~0.25–0.30 での再テストを行う。色相は維持し (0.14,0.135,0.12) を ×2 して (0.28,0.27,0.24)。
# 暗デカールは含めない（単一軸：明デカールのアルベドのみ。R18 併用は DINO +0.21 / SSIM +0.0028 で横ばい・タイ却下）。
# (19,31) パッチ自体の画素は v6r10 のまま（暗帯 lum ~43.9、ref 21.1）で、文脈の明化だけが変わる。
# 判定：平均 DINO・平均 SSIM とも v6r10 を上回れば採用。いずれか下がれば不採用（採用ルール通り）。
# v6r15 (2026-11-14 02:4x JST, 02:38 定時 run): R15 — (19,31) のより暗い床デカール（単一変数）。
# v6r14 土台。01:48 run の次手 (a)。R14 のデカールはパッチ (19,31) を縦方向に
# 完全に覆っていたが暗化量が平均 -4.2 と小さく、アルベド 0.05 がこの照明下では
# lum ~40 にしかならなかった（FILL 100＋アンビエントが強い）。量の不足が主因
# なら、より暗いアルベドで (19,31) が動くはず。ref は lum 22・RGB 16/22/27。
# アルベド (0.05,0.065,0.09) → (0.015,0.02,0.028)。デカールの位置・形状は不変。
# 判定：(19,31) が 0.25 以上に改善し、他パッチ・DINO が v6r10 を下回らなければ採用。
# v6r14 (2026-11-14 02:3x JST, 01:48 定時 run): R14 — (19,31) の床の影デカール（単一変数）。
# v6r10 土台（v6r12・v6r13 は不採用のため土台にしない）。01:08 run の次手 (b)。
# R13（ChairRight 大移動 (1.30,1.35,-0.36)）は (19,31) が 0.12→0.16-0.22 と
# 改善したものの (13,22) 0.73→0.15・(14,24) 0.23-0.38→0.08・(15,33) 0.65→0.14・
# (11,24) 0.45→0.14 と崩壊し DINO -0.6〜-1.0pt で不採用。椅子位置のレバーは
# (19,31) に対して枯渇したことが確定：被覆に足る移動は必ず周辺パッチを壊す。
# R14 は椅子を動かさず、(19,31) の床そのものを暗くする。ref の当該領域は
# 「影の床」（暗い冷色 lum 22）であり、FILL は影なしのため遮光カードでは
# 影が落ちず、暗色面のデカールで再現する。デカールのフットプリントは
# 投影較正で決定（/tmp/c002_r14_diag.py）。アルベドは ref 輝度に合わせ
# (0.05,0.065,0.09)。
# 判定：(19,31) が 0.25 以上に改善し、他パッチ・DINO が v6r10 を下回らなければ採用。
# v6r10 (2026-11-14 01:3x JST, 01:08 定時 run): R10 — 左前景家具の再配置（単一変数）。
# v6r10 (2026-11-14 01:3x JST, 01:08 定時 run): R10 — 左前景家具の再配置（単一変数）。
# v6r9 土台。(8,3) の構造修正：DeskLeftFront/ChairLeftFront を投影較正で
# ref の左前景の机・椅子位置に合わせる。00:48 run の診断：ref の左前景の机は
# y360–520・x0–250、丸い角は (210,427)。投影較正（/tmp/c002_r10_proj*.py、
# view_frame の角順は tr,br,bl,tl — 往復誤差 0.00 で検証済み）：
#  (a) 机天板の角 (210,427) を z=0.74 に逆投影 → (-0.91,1.55)。
#      far-right 角とすると机中心 (-1.48,1.24)。forward 検証：far-right 角は
#      (211,428) に一致、far-left・near 両角は画角外。near-right 仮説は
#      far-right 角が (398,243)（ref では明るい壁）に来るため却下。
#  (b) 椅子：背上端 (90,550)・座面 (90,750)・脚下端の逆投影から椅子中心
#      ≈ (-0.75,1.15)。机の -Y 側ではなく机の右側に引き出された状態
#      （ChairRight と同じく引き出し椅子）。机中心からのオフセットは
#      (+0.73,-0.09)。机の右脚 (x=-0.96) と椅子の左脚 (x=-0.95) が
#      ほぼ重なるが、ref でも枠が重なって見えるため許容。
# 判定：(8,3) が 0.12→0.25 以上に改善し、DINO・SSIM が v6r9 を下回らなければ採用。
# なお (8,3) の床点 (-1.71,2.40) は FarSpotL 軸から 11.1°、左上ストリップ点
# (-2.46,3.45) は 0.6° で、30° コーン（半角 15°）では分離不能。床の影付けは
# 家具の被覆でまかなう方針とし、スポットコーンの絞りは次回以降の単一変数テストへ。
# v6r9 (2026-11-14 01:1x JST, 00:48 定時 run): R9 — 椅子配置の中間点（単一変数）。
# v6n 土台（洗い出しなし・R5 椅子なし）。R7 の診断：R5 椅子（配置＋大型背）が
# (15,33) を 0.626->0.556 に落とす。配置と形状のどちらが主因か分離するため、
# v6n の椅子形状のまま配置だけを v6n (0.85,1.585,-0.12) と R5 (1.04,1.30,-0.36)
# の中間 (0.945,1.4425,-0.24) に移動。狙い：(19,31)/(11,27) の改善を維持しつつ
# (15,33) を 0.6 台に回復し、DINO・SSIM で v6n 超え。判定：DINO・SSIM・輝度・
# 色hist が v6n を上回れば採用。未達なら不採用（v6n が現行最良のまま）。
# なお本 run の (8,3) 診断：ref 左端は前景の机＋椅子（暗い机天板・椅子）と影の床
# （lum ~35）だが ren は裸の明るい床（lum ~92）。DeskLeftFront/ChairLeftFront
# は存在するが画角下部に寄りすぎて ref の位置に来ていない。次回以降で再配置を検討。
# build_c002.py
# ef - the first tale. OP『悠久の翼』再現制作 C002「午後の教室」v6
# v5 変更点 (v4 は輝度ほぼ一致したが DINO 71〜73%・SSIM 0.33〜0.37 で構造乖離。
# 最悪パッチ (12,22)＝中央右の窓光・少女の机領域から直す):
#   (1) カメラを寄せて低く: POS(1.7,-2.9,2.7)->(1.05,-1.05,2.05)、
#       TARGET(0.3,1.3,0.35)->(0.25,1.8,0.45)、LENS 40->38
#   (2) 窓十字をクッキリ: SUN_ANGLE 0.05->0.015、縦桟半幅 0.16->0.20、
#       横桟を2本化 (vc_c±wh/6、半幅0.12) で 2x3 枠に (ref の格子パッチに合わせる)
#   (3) 色味の冷却: 床テクスチャに Multiply ティント (0.58,0.72,1.0) で無彩色化
#       （テクスチャ平均 (96.7,77.2,55.8) は暖色で v4 は R 過多・B 不足。
#       影は青い FILL、光は暖かい SUN で色が付く）、板目を 0° に、
#       WORLD_BG を青寄りに (0.04,0.033,0.025)->(0.032,0.033,0.042)、
#       FILL 色 (1.0,0.88,0.75)->(0.90,0.93,1.0)・95、SUN 色 (1.0,0.92,0.75)->(1.0,0.94,0.84)・26
#   (4) 少女を暗く・青寄りに: uniform (0.16,0.16,0.20)->(0.13,0.14,0.18)、
#       hair (0.12,0.10,0.08)->(0.10,0.10,0.13)
# v5 は DINO/CLIP/LPIPS 改善したが輝度 -6〜-16%・色hist 低下・最悪パッチ (14,24)
# (右下前景＝ref は椅子背＋机、v5 は裸の床)。v6 はレイアウト寄せ:
#   (1) 光帯を少女の机の右へ: PATCH_CENTERS 中 (0.72,2.70)->(1.25,2.15)
#   (2) 少女を暗く: uniform (0.13,0.14,0.18)->(0.09,0.10,0.13)、hair ->(0.07,0.07,0.10)
#   (3) 前景家具を新カメラに合わせる: DeskFront (0.86,-0.1)->(0.9,0.5)
#       （下端に入る）、ChairRight (1.5,0.9)->(1.9,0.1)（右下の大きな椅子背）
#   (4) 輝度回復: SUN 26->32、FILL 95->100、机天板 (0.16,0.155,0.15)->(0.11,0.11,0.11)
#       （SUN 増で天板が飛ぶのを抑える）
# v6b (2026-11-13 08:20 JST, 08:08 定時 run): 残差異 (2)(少女の背中が明るい灰色・
# 画素 94) と (1)(光帯が少女の机にかかる) への一手:
#   (1) 胴だけ別マテリアルでさらに暗く: uniform_torso (0.02,0.022,0.028) を新設し
#       make_girl の torso のみ差し替え（腕・脚は uniform (0.05,0.055,0.07) のまま。
#       FILL が胴の平らな背面に直撃して画素 94 になっていたため）
#   (2) 光帯をさらに右へ: PATCH_CENTERS 中 (1.25,2.15)->(1.5,2.15)。
#       少女の机を完全に影にする方向
#       → 【スティル確認で却下・(1.25,2.15) に戻した】(1.5) では DeskRight 天板が
#       79.1->113.1 (+43%) と白飛びが悪化し、少女の机天板は 68.8 で不変だった。
#       少女の机天板の明るさは SUN パッチではなく FILL（影なし・100）によるもので、
#       パッチ移動では変わらない。パッチは約 2m 幅で机間の 0.55m の隙間には
#       入らず、右へ寄せるほど DeskRight 天板に光が乗るだけ。v6b の実質変更は
#       (1) の胴マテリアルのみ。机天板の白飛びは FILL 側の課題として次回以降へ。
#   注: header の v6 (2) は uniform ->(0.09,0.10,0.13) と書いてあるが、
#   実際のコード値は (0.05,0.055,0.07)（06:58 run でさらに暗くされていた）。
#   現行 build_c002.py は build_c002_v6a.py に保全済み。
# v6c (2026-11-13 09:20 JST, 08:08 定時 run の1回反復): v6b 測定で輝度が
# 大幅悪化 (F155 -31.0%、F163 -36.3%、F165 -42.2%。v5 は -6〜-16%)。
# 主因は v6 の床 Multiply ティント (0.58,0.72,1.0) による床アルベド暗化
# （床は画面の約65%。輝度係数 0.71）。冷却の色方向は維持し、輝度だけ回復:
# ティントを一様に ×1.35 倍 → (0.78,0.97,1.35)。
# R:B=0.58、G:B=0.72 の比率は不変（B>1 は Multiply では増幅として働く）。
# 期待: 床 +35%、全体輝度 50.5→約62。机天板・椅子背の白飛びは別課題のまま。
# v6c 測定 (09:54 JST): 期待外れ。F155 54.3 (-25.8%)、F163 35.3 (-31.1%)、
# F165 22.9 (-37.6%) と輝度回復は +7.5% に留まった。SSIM 0.37-0.39・色hist
# 0.34-0.65 は過去最高に改善したが、最悪パッチは全フレーム (14,24) のまま。
# 領域別輝度解析 (F163, 4x3 グリッド): r0c0 (左上遠方床) ref 65.7 vs 6.0 (-59.7)、
# r1c2 (中央右の主光パッチ) 79.9 vs 27.4 (-52.5)、r0c2 (上端) 47.4 vs 90.2 (+42.8
# =遠方パッチが上端に寄り過ぎ)、r2c1 (下端中央の机天板) 65.0 vs 28.9 (-36.1)。
# → ティントは主因ではなかった。v6d は光パッチの配置と前景家具の局所修正:
#   (1) 遠方パッチ (1.86,5.96)->(1.95,3.9): 上端の過輝を抑え中央右へ
#   (2) ChairRight (1.15,0.65)->(1.85,0.55) rot -0.12: DeskRight の椅子として
#       右下前景に大きな椅子背を置く (最悪パッチ (14,24) = ref は椅子背、現行は裸の床)
#   (3) DeskFront 天板だけ別マテリアル (0.32,0.30,0.28): ref の下端中央の机天板は
#       明るいベージュ (~150)。共有 desk_top (0.11) のままでは影部で ~29 と暗すぎる
# v6c は build_c002_v6c.py / scores_v6c.json に保全済み。
# v6b は build_c002_v6b.py / scores_v6.json に保全済み。
# v6d は build_c002_v6d.py / scores_v6d.json に保全済み。
# v6e は build_c002_v6e.py / scores_v6e.json に保全済み。
# v6g は build_c002_v6g.py / scores_v6g.json に保全済み。
# v6h (2026-11-13 12:37 JST, 12:18 定時 run の2回目反復): v6g の WORLD_BG ×2
# は mean +4.7・p50 32->36 で高輝度部は不変（p95 217・max 255・クリップ率
# 0.05% で v6f と同一）。アンビエントのレバーは効くが不足（mean 62.8 vs ref
# 72.9、p50 36 vs 51）。単一変数テスト：WORLD_BG をさらに ×2
# (0.064,0.066,0.084)->(0.128,0.132,0.168)（v6f 比 ×4）。スティルで mean・
# p95・白飛びとコントラストの潰れを確認してから full 描画へ。
# v6h は build_c002_v6h.py / c002_v6h.blend / scores_v6h.json に保全済み。
# v6i (2026-11-13 13:30 JST, 13:28 定時 run): v6h で F155 の色hist が
# 0.7135->0.4125 に急落（R チャンネル相関 0.17）。WORLD_BG ×4 の青寄り
# アンビエント（B/R=1.31）の青被りが疑われる。単一変数テスト：WORLD_BG の
# 色相だけを中性〜暖色寄りにし、エネルギー総和は v6h と同一に保つ
# (0.128,0.132,0.168)[和 0.428, B/R=1.31] -> (0.15,0.143,0.135)
# [和 0.428, B/R=0.90]。輝度は維持されるはず。FILL・SUN は据え置き。
# スティルで mean・p95・色hist を確認してから full 描画へ。
# v6k (2026-11-13 14:40 JST, 14:18 定時 run の2回目反復): 光帯の再設計。
# v6j スティルの定量診断で判明したゴボの構造バグを修正する（単一テーマ：光帯の形）。
# 【v6j の問題】(a) SUN-OFF 比較で太陽の寄与は平均 +42.3 だが、帯領域
# (x1120–1280,y360–600) には +2.7 しか届かず、光は上端 (+93) と下端
# (+189) に偏っていた。中央パッチ (0.57,3.06) の光が床に届いていない。
# (b) 原因：新 PATCH_CENTERS では3窓の uc 区間が重なる
# （遠方 [-5.06,-3.06]・中央 [-3.49,-1.49]・手前 [-1.92,0.08]）。
# 旧 build_gobo の「窓間の縦柱」は窓が uc 方向に分離している前提で、
# 重なる区間に柱 (Gobo_03 uc[-3.49,-3.06]、Gobo_04 uc[-1.92,-1.49]) を
# 置いて中央窓の左右を全高で塞いでいた。残る開口は縦桟で分断された
# 0.37m 幅のスリットのみで、パッチ中心 (uc=-2.49, vc=-0.99) は縦桟・
# 横桟の真裏。c002.blend の Gobo_* 実測で確認済み。
# 【修正】(1) build_gobo を vc ストリップ方式に書き換え：全窓の vc 境界で
# 帯を切り、各帯で窓の uc 区間をマージして隙間だけを壁にする（窓の重なり
# に対応）。(2) 窓を (2.0,1.4)->(1.2,0.9) に縮小：パッチが幅広すぎて
# 平均輝度が +18.8% オーバーしていた。帯幅を ref 並み (~400-500px) に。
# 太陽エネルギーは 32 のまま（ピーク輝度を維持し、面積で平均を調整）。
# (3) 桟を細く：縦桟半幅 0.20->0.08、横桟半幅 0.12->0.05（ref の格子は細い）。
# (4) パッチ中心を窓縮小に合わせて帯中心線上で間隔 1.49m に詰める：
# (-0.23,1.80)/(0.57,3.06)/(1.37,4.32)（画面 (0.37,0.68)/(0.64,0.43)/(0.85,0.20)）。
# v6j は build_c002_v6j.py として保全する（下の PATCH_CENTERS 変更前）。
# v6l (2026-11-13 14:47 JST, 14:18 定時 run の3回目反復): SUN_ENERGY 32->52。
# v6k スティルで帯は連続・対角になったが暗すぎる。SUN-OFF 比較の定量：
# ベース (FILL+環境) 27.7、太陽の寄与 +14.5 (SUN=32)、平均 42.2 (ref 51.2)。
# 帯領域 (x1120–1280,y360–600) は 42.4 (ref 109.9)、太陽の寄与は +14.3 のみ。
# 太陽は線形に効くため、平均 51.2 に合わせるには太陽の寄与 +23.5 が要る：
# 32*(23.5/14.5)=51.9 -> 52。帯のピークも ~90->~146 と ref 並みになる見込み。
# 窓サイズ・ゴボ・パッチ位置は v6k のまま。v6k は build_c002_v6k.py に保全。
# v6i は build_c002_v6i.py に、v6h は build_c002_v6h.py / c002_v6h.blend に保全済み。
# v6j 事前診断の優先順 (1)。単一変数：PATCH_CENTERS のみ変更、他は v6i のまま。
# 14:10 診断：render の明るい塊は x960–1600, y0–240 にあり、ref の対角帯
# (x1120–1280, y360–600 を通る) より約300px 上で断片化。輝度ピクセル相関
# 0.003・エッジ相関 0.023 と構造が無相関。平均輝度は合っているのに場所が違う。
# 対応：カメラ投影の逆変換（/tmp/c002_proj2.py、往復検証済み）で ref 帯の
# 中心線を床座標に変換し、3パッチをその線上に等間隔で配置：
#   画面 (0.24,0.81)->(-0.49,1.38)、(0.64,0.43)->(0.57,3.06)、(0.90,0.15)->(1.64,4.74)
#   （帯中心線：(-0.76,0.96)→(1.90,5.16)、間隔 1.99m ずつ。フットプリントは
#   帯方向に ±1.3m 程度のため継ぎ目は重なり、連続帯になる見込み）
# 現行 (0.04,0.72)->画面 (0.31,1.19 画角外下)、(1.25,2.15)->(0.79,0.71)、
# (1.86,5.96)->(0.94,0.00 上端) は帯中心線から外れており、遠方パッチが
# 上端の明るい帯 (y0–130) を作っていた。v6d の教訓：遠方パッチ単独の移動
# (1.86,5.96)->(1.95,3.9) は DINO -3.4pt だったが、あれは帯中心線から
# 外れた位置 (x=1.95 で帯は y≈5.2) への移動だった。今回は3パッチ全てを
# 帯中心線上に置く構造的な置き直し。机天板への光の spill は小さい見込み
# （高さ z=0.74 でのパッチは +0.87m x シフトするため、少女の机天板は
# 右端の僅かな範囲のみ。少女本体 (x≈0, z≈1.0) には当たらない）。
# v6i は build_c002_v6i.py に、v6h は build_c002_v6h.py / c002_v6h.blend に保全済み。
# v6e (2026-11-13 10:48 JST, 10:48 定時 run): v6d で DINO が 3.4〜4.6pt 低下
# した要因分離の単一変数テスト。3変更のうち遠方パッチの移動だけを v6c に戻す:
# PATCH_CENTERS[2] (1.95,3.9)->(1.86,5.96)。ChairRight (0.85,1.585) と
# DeskFront 天板 (0.32,0.30,0.28) は v6d のまま。DINO が ~74〜75% に戻れば
# パッチ移動が原因、戻らなければ椅子（暗すぎ・大きすぎ・位置）が原因。
# v5 は build_c002_v5.py / c002_v5.blend / compare_F163_v5.jpg に保全済み。
#
# v6m (2026-11-13 15:40 JST, 15:38 定時 run): 左上・上部の明るい背景 (a)。
# v6l 測定の問題：上部バンド全体が暗い。F155 の領域別実測 (v6l render vs ref)：
#   top band y0-120: ref 101.6 vs ren 40.4 (-61.2)、左端ストリップ x0-320,y0-360:
#   ref 98.8 vs ren 34.1 (-64.7)、最悪パッチ (1,22) [x1141-1193,y51-102]:
#   ref 73.2 vs ren 35.7 (-37.5)。中段・下段バンドは既に +4.2/+2.7 と合っている。
# 投影逆変換 (/tmp/c002_proj3.py)：(1,22) 中心は床 (0.04,4.85)、左端ストリップ
# 中心は床 (-2.46,3.45)、上部バンド y=100px は床 y≈4.15-5.12。すなわち問題領域は
# 遠方床 y≈2.8-5.2, x≈-3.6..+1.6 の帯。SUN はゴボで遮られ、FILL は遠方で
# 斜角・減衰し、WORLD_BG 0.15 では届かない。側壁 (x=-3/-4) や奥壁 (y=7/8) は
# 画面上端より上 (画角外) のため、壁ではなく遠方床そのものを明るくする。
# 【v6m 修正履歴】当初は単一スポット 70W (コーン 49°) を試したがスティルで
# 効果ほぼゼロ (最悪パッチ 35.7→35.7、左端 34.1→34.2)。診断 (/tmp/c002_spot_test.py、
# c002.blend の FarSpot に 2000W を設定して描画)：最悪パッチ 70.1 (ref 73.3)、
# 左端 61.6 (ref 98.8)、上部バンド 68.4 (ref 101.7) と線形に応答することを確認。
# ただし全体平均が 68.6->100.1 と上がりすぎ (49° コーンが中段・下段まで照らす)。
# 対応：コーンを 30° に絞った 2 スポットに分割し、照射範囲を遠方床に限定。
#   FarSpotL: 左端ストリップ中心 (-2.5,3.5) 狙い。2000W/49° で +27.5 (軸外 20°・
#   blend 減衰あり) だったので、30° コーン (立体角比 2.64x) で 1300W とし +65 を狙う。
#   FarSpotC: 最悪パッチ (0.0,4.8) 狙い。2000W/49° で +34.4 (軸外 11°) だったので
#   30° コーンで 700W とし +35 を狙う。2 本のコーンは重ならない (相互に軸外 19-21°)。
#   少女の机 (0,2.6) は SpotL 軸外 8.9°・距離 6.7m で照らされるが、天板アルベド
#   0.11 (床 0.30) のため +36 程度に留まり、ref の机天板 89 に近づく方向。
#   中段床 (0,1,0) は両コーンの軸外 19° 以上でほぼ 0。影なし (ゴボ SUN が帯の影を担当)。
# 色は SUN 寄りの暖色 (1.0,0.93,0.82)。位置は共通で窓側高所 (4.0,0.0,5.5)。
# 【v6m 修正2】15:52 JST：2 スポットのスティル実測で SpotL +19.5 / SpotC +14.8
# と予測の 1/3 程度しか出ず、中段バンドが +15.5 と spill。原因は (1) スポット energy
# は 4π に対する総電力でコーンは集光しない (2) (4,0,5.5) からは角度分離が不足。
# SpotL を左側高所 (-6,0,5) へ移し 2000W・30°、SpotC を 1500W・20° に絞る
# (詳細はパラメータ部のコメント参照)。単一スポット版・2 スポット初版はこの
# ファイルの v6m 初版として上書き (git 管理外のため履歴はこのコメントのみ)。
# 【v6m 修正3】16:03 JST：SpotL 2000W のスティルで最悪パッチ -3.1・左端 -17.7 まで
# 接近。SpotL を 2800W に上げると最悪パッチ -0.6・左端 -5.9 とほぼ一致
# (上部中央 -9.8・上部バンド -28.6・少女机天板 -27.1 は残るが、全体平均は
# +6.4 とやや過多のためここで止める)。この設定でフル描画・測定へ。
# v6n (16:12 JST, 本 run の2回目反復): スポット色のみ暖色 (1.0,0.93,0.82) ->
# 寒色 (0.84,0.91,1.00) に。v6m で色hist・DINO が低下したため (詳細は
# FARSPOT_COLOR のコメント参照)。エネルギー・位置・コーンは v6m のまま。
# v6l は build_c002_v6l.py に保全。v6m は本ファイルの v6n 適用前として上書き
# (scores_v6m.json・キー描画で再現可能)。
#
# 使い方:
#   blender --background --python build_c002.py -- still [163]  # 構図確認用 50% TAA8
#   blender --background --python build_c002.py -- keys         # キーフレーム 100% TAA32
#   blender --background --python build_c002.py -- full         # keys + プレビュー全18f
#   blender --background --python build_c002.py -- build        # .blend 保存のみ

import math
import os
import sys

import bpy
from mathutils import Matrix, Vector

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
BLEND_PATH = os.path.join(BASE_DIR, "c002_v6r36.blend")
RENDERS_DIR = os.path.join(BASE_DIR, "renders")
PREVIEW_DIR = os.path.join(BASE_DIR, "preview_frames")
TEX_FLOOR = os.path.join(BASE_DIR, "floor_planks.png")

RES_X, RES_Y, FPS = 1920, 1080, 24
FRAME_START, FRAME_END = 155, 172
KEY_FRAMES = (155, 163, 165)

# ----------------------------------------------------------------------
# 構図パラメータ (ワールド: 床は XY 平面 z=0, 机は -Y を向く)
# ----------------------------------------------------------------------
CAM_POS = (1.0, -0.7, 2.6)
CAM_TARGET = (0.25, 1.9, 0.5)
CAM_ROLL_DEG = 0.0
LENS = 38.0

SUN_DIR = Vector((-1.0, -0.10, -0.85)).normalized()  # 光の進行方向 (+X の窓から)
SUN_ENERGY = 52.0
SUN_ANGLE = 0.015
GOBO_DIST = 7.0            # ゴボ壁までの距離 (太陽方向)
GOBO_SIZE = (16.0, 12.0)  # ゴボ壁の大きさ (u 幅 x v 高さ)
WINDOW_SIZE = (1.2, 0.9)  # v6k: (2.0,1.4) から縮小。帯幅を ref 並みに
# 床に落としたい光パッチの中心 (x, y): 左下・中央・右上へ斜めに並ぶ
# (v6: 中央パッチを (0.72,2.70)->(1.25,2.15) に。v5 では少女の机が光帯に
# 入り天板が白飛びしていた。ref の光帯は少女の机の右を通る)
# v6k: 窓縮小に合わせて帯中心線上で間隔 1.49m に詰める。
# 画面位置 (0.37,0.68)/(0.64,0.43)/(0.85,0.20)。v6j の値は保全済み。
PATCH_CENTERS = [(-0.23, 1.80), (0.57, 3.06), (1.37, 4.32)]

# v6f: FILL 100->120（輝度回復の単一変数テスト。v6e の 100 は保全済み）
FILL_ENERGY = 120.0
# v6i: WORLD_BG 色相のみ中性〜暖色寄りに（エネルギー総和は v6h と同一 0.428。
# 輝度維持＋F155 色hist 回復の単一変数テスト。v6h の値は保全済み）
WORLD_BG = (0.15, 0.143, 0.135)

# v6m: 遠方床スポット 2 本 (左上・上部の明るい背景用)。影なし。
# 修正2 (15:52 JST): スティル実測で SpotL +19.5 / SpotC +14.8 と予測の 1/3 程度
# しか出ず、かつ中段バンドが +15.5 と spill した。原因：(1) Blender 5.3 のスポット
# energy は全立体角 (4π) に対する総電力で、コーンはマスクであって集光しない
# (2000W/49° の診断で確認：実測の照度は 4π モデルと一致)。(2) (4,0,5.5) からは
# 左端・上部中央・中段床の角度分離が 15-20° しかなく、30° コーンでは分離できない。
# 対応：SpotL を左側高所 (-6,0,5) へ移し、左端ストリップを軸上に、上部中央
# (12° 軸外)・中段床 (24° 軸外) をコーン外に置く。距離 7.0m・入射角 cos 0.71 で
# 旧 SpotL の約 2 倍の効率 (0.031/W) のため 2000W で +65 を狙う。SpotC はコーンを
# 20° に絞り 1500W (最悪パッチ +32 を狙う。上部中央は 11.2° 軸外でほぼ 0、
# 中央パッチは 14° 軸外でほぼ 0)。少女の机天板は両コーン外のため今回は見送り。
# v6m 修正4 (16:12 JST, v6n): スポット色を暖色→寒色に。v6m 測定で色hist が
# F155 0.4241->0.2950、F163 0.6160->0.5045 と低下し、DINO も -1.0〜-1.6pt。
# 画素 RGB 実測 (F155)：左端ストリップ ref (106,97,91) B/R=0.86 に対し ren
# (103,91,76) B/R=0.74、最悪パッチ ref (74,72,75) B/R=1.02 に対し ren (81,70,62)
# B/R=0.77、全画面 ref (70.4,73.8,74.3) に対し ren (83.4,78.3,71.3) と R 過多・
# B 不足。スポット色 (1.0,0.93,0.82)[B/R=0.82] が暖かすぎる。単一変数：色のみ
# (0.84,0.91,1.00)[B/R=1.19] にし、エネルギー総和は 2.75 で同一に保つ
# (輝度はほぼ不変、色相のみ変更)。エネルギー・位置・コーンは v6m のまま。
FARSPOT_COLOR = (0.84, 0.91, 1.00)
FARSPOT_BLEND = 0.5
# v6m 修正2: SpotL は左側高所 (-6,0,5) から左端ストリップへ (30° コーン)。
FARSPOT_L_LOC = (-6.0, 0.0, 5.0)
FARSPOT_L_TARGET = (-2.5, 3.5, 0.0)   # 左端ストリップ中心
FARSPOT_L_ENERGY = 2800.0
FARSPOT_L_SIZE_DEG = 30.0
# SpotC は窓側高所 (4,0,5.5) から最悪パッチへ (20° コーンに絞る)。
FARSPOT_C_LOC = (4.0, 0.0, 5.5)
FARSPOT_C_TARGET = (0.0, 4.8, 0.0)    # 最悪パッチ (1,22) 中心の床
FARSPOT_C_ENERGY = 1500.0
FARSPOT_C_SIZE_DEG = 20.0


def log(msg):
    print("[c002] " + msg)


def link(obj):
    bpy.context.collection.objects.link(obj)
    return obj


def key(obj, attr, frame, value):
    setattr(obj, attr, value)
    obj.keyframe_insert(attr, frame=frame)


# ----------------------------------------------------------------------
# マテリアル
# ----------------------------------------------------------------------
def principled(name, color, roughness=0.9, metallic=0.0):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = (*color, 1.0)
    bsdf.inputs["Roughness"].default_value = roughness
    bsdf.inputs["Metallic"].default_value = metallic
    return mat


def floor_material():
    mat = bpy.data.materials.new("FloorWood")
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = nt.nodes["Principled BSDF"]
    bsdf.inputs["Roughness"].default_value = 0.85
    tex = nt.nodes.new("ShaderNodeTexImage")
    tex.image = bpy.data.images.load(TEX_FLOOR)
    tex.location = (-300, 0)
    # v5: 床テクスチャを冷却 (Multiply ティント)。テクスチャ平均は暖色
    # (96.7,77.2,55.8) で v4 は R 過多・B 不足 (ref 平均は (70.4,73.8,74.3))。
    # v6c: ティントを一様に ×1.35 倍 (0.58,0.72,1.0)->(0.78,0.97,1.35)。
    # 冷却の色方向 (R:B=0.58、G:B=0.72) は維持し輝度だけ回復する。
    # v6b ではティント暗化で全体輝度が -31% まで悪化したため。
    tint = nt.nodes.new("ShaderNodeMixRGB")
    tint.blend_type = "MULTIPLY"
    tint.inputs[0].default_value = 1.0
    tint.inputs[2].default_value = (0.78, 0.97, 1.35, 1.0)
    tint.location = (-150, 0)
    # v2: 板目を 90° 回転 (リファレンスの板目方向) + 5x タイルで板幅 0.4m に
    coord = nt.nodes.new("ShaderNodeTexCoord")
    coord.location = (-700, 0)
    mapping = nt.nodes.new("ShaderNodeMapping")
    mapping.location = (-500, 0)
    mapping.inputs["Rotation"].default_value = (0, 0, math.radians(0))  # v5: 0° (ref の板目は画面左下→右上＝ワールドX方向)
    mapping.inputs["Scale"].default_value = (5.0, 5.0, 1.0)
    nt.links.new(coord.outputs["UV"], mapping.inputs["Vector"])
    nt.links.new(mapping.outputs["Vector"], tex.inputs["Vector"])
    nt.links.new(tex.outputs["Color"], tint.inputs[1])
    nt.links.new(tint.outputs["Color"], bsdf.inputs["Base Color"])
    return mat


# ----------------------------------------------------------------------
# ジオメトリ
# ----------------------------------------------------------------------
def box(name, loc, scale, mat, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(location=loc)
    ob = bpy.context.object
    ob.name = name
    ob.scale = scale
    ob.rotation_euler = rot
    if mat:
        ob.data.materials.append(mat)
    return ob


def cylinder_between(name, p_from, p_to, radius, mat):
    a, b = Vector(p_from), Vector(p_to)
    dirv = b - a
    bpy.ops.mesh.primitive_cylinder_add(radius=radius, depth=dirv.length,
                                        vertices=16)
    ob = bpy.context.object
    ob.name = name
    ob.location = (a + b) * 0.5
    ob.rotation_mode = "QUATERNION"
    ob.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(
        dirv.normalized())
    if mat:
        ob.data.materials.append(mat)
    return ob


def make_desk(name, x, y, rot_z, mats, books=False, bag=False, top_mat=None):
    """学校机: 天板 1.15x0.62, 高さ 0.74。脚は金属チューブ 4 本 + 棚板。
    top_mat 指定時は天板だけ別マテリアル (v6d: DeskFront の明るい天板用)。"""
    g = link(bpy.data.objects.new(name, None))
    g.location = (x, y, 0)
    g.rotation_euler = (0, 0, rot_z)

    def add(ob):
        ob.parent = g
        ob.matrix_parent_inverse = Matrix.Identity(4)
        return ob

    add(box(name + "_top", (0, 0, 0.74), (0.575, 0.31, 0.023),
            top_mat if top_mat is not None else mats["desk_top"]))
    # 棚板 (本置き)
    add(box(name + "_shelf", (0, 0, 0.45), (0.50, 0.25, 0.015),
            mats["metal"]))
    # 脚 4 本 (v2: チューブを細く 0.022->0.014)
    for sx in (-0.52, 0.52):
        for sy in (-0.26, 0.26):
            add(cylinder_between(name + f"_leg{sx}{sy}",
                                 (sx, sy, 0.02), (sx, sy, 0.72), 0.014,
                                 mats["metal"]))
    # 側面の横バー 2 本
    for sy in (-0.26, 0.26):
        add(box(name + f"_bar{sy}", (0, sy, 0.18), (0.52, 0.010, 0.010),
                mats["metal"]))
    if books:
        add(box(name + "_book1", (0.10, 0.02, 0.485), (0.16, 0.11, 0.02),
                mats["book"], rot=(0, 0, 0.06)))
        add(box(name + "_book2", (0.08, 0.0, 0.525), (0.15, 0.10, 0.018),
                mats["book2"], rot=(0, 0, -0.04)))
        add(box(name + "_book3", (0.12, 0.04, 0.562), (0.13, 0.09, 0.016),
                mats["book"], rot=(0, 0, 0.10)))
    if bag:
        # 通学カバン: 机の +X 側面に吊るす
        add(box(name + "_bag", (0.62, 0.0, 0.50), (0.065, 0.18, 0.22),
                mats["bag"]))
        add(box(name + "_bagstrap", (0.60, 0.0, 0.72), (0.02, 0.16, 0.02),
                mats["bag"]))
    return g


def make_chair(name, x, y, rot_z, mats):
    """椅子: 座面 0.46x0.44 (z=0.44), 背もたれは -Y 側 (椅子は +Y を向く)。
    リファレンスでは椅子はカメラ側 (-Y) に背を向けて置かれている。"""
    g = link(bpy.data.objects.new(name, None))
    g.location = (x, y, 0)
    g.rotation_euler = (0, 0, rot_z)

    def add(ob):
        ob.parent = g
        ob.matrix_parent_inverse = Matrix.Identity(4)
        return ob

    add(box(name + "_seat", (0, 0, 0.44), (0.23, 0.22, 0.02),
            mats["chair"]))
    # 背もたれ (座面の -Y 側、後方へ 8° 傾ける)
    add(box(name + "_back", (0, -0.235, 0.72), (0.23, 0.02, 0.26),
            mats["chair"], rot=(-0.14, 0, 0)))
    for sx in (-0.20, 0.20):
        for sy in (-0.19, 0.19):
            add(cylinder_between(name + f"_leg{sx}{sy}",
                                 (sx, sy, 0.02), (sx, sy, 0.43), 0.013,
                                 mats["metal"]))
    for sx in (-0.20, 0.20):
        add(cylinder_between(name + f"_post{sx}",
                             (sx, -0.21, 0.44), (sx, -0.26, 0.95), 0.011,
                             mats["metal"]))
    return g


def make_girl(name, x, y_desk, mats):
    """机に向かう少女 (後ろ姿のシルエット)。机の -Y 側に座り +Y を向く
    (カメラは -Y 側にあり、背中と長髪が見える)。グループを Z で 180° 回転し、
    ローカル -Y (腕・机方向) がワールド +Y を向くようにする。"""
    g = link(bpy.data.objects.new(name, None))
    g.location = (x, y_desk - 0.58, 0)
    g.rotation_euler = (0, 0, math.pi)

    def add(ob):
        ob.parent = g
        ob.matrix_parent_inverse = Matrix.Identity(4)
        return ob

    # 胴 (前傾。角を丸めるためサブディビジョン)
    # v6b: 胴だけ uniform_torso (0.02) を使用
    torso = add(box(name + "_torso", (0, 0, 0.98), (0.21, 0.14, 0.30),
                    mats["uniform_torso"], rot=(0.15, 0, 0)))
    sub = torso.modifiers.new("round", "SUBSURF")
    sub.levels = 2
    sub.render_levels = 2
    # 頭
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.10, location=(0, -0.03, 1.30))
    head = bpy.context.object
    head.name = name + "_head"
    head.data.materials.append(mats["hair"])
    add(head)
    # 長髪: 背中へ垂れる (v3: SUBSURF + スムーズで箱感を減らし丸みを付ける)
    hair_back = add(box(name + "_hair_back", (0, 0.10, 1.05), (0.12, 0.035, 0.25),
                        mats["hair"], rot=(0.10, 0, 0)))
    hb_sub = hair_back.modifiers.new("round", "SUBSURF")
    hb_sub.levels = 2
    hb_sub.render_levels = 2
    for poly in hair_back.data.polygons:
        poly.use_smooth = True
    for sx in (-0.10, 0.10):
        add(box(name + f"_hair_side{sx}", (sx, 0.02, 1.15),
                (0.025, 0.03, 0.175), mats["hair"]))
    # 腕: 肩から机へ
    for sx in (-0.16, 0.16):
        add(cylinder_between(name + f"_arm{sx}",
                             (sx, -0.02, 1.10), (sx * 0.8, -0.38, 0.80),
                             0.035, mats["uniform"]))
    # 脚: 太もも (机の下) + すね + 靴
    for sx in (-0.09, 0.09):
        add(cylinder_between(name + f"_thigh{sx}",
                             (sx, 0.05, 0.55), (sx, -0.30, 0.50), 0.055,
                             mats["uniform"]))
        add(cylinder_between(name + f"_shin{sx}",
                             (sx, -0.30, 0.50), (sx, -0.32, 0.10), 0.045,
                             mats["uniform"]))
        add(box(name + f"_shoe{sx}", (sx, -0.36, 0.06), (0.05, 0.09, 0.035),
                mats["shoe"]))
    return g


# ----------------------------------------------------------------------
# ゴボ壁 (窓穴つき遮光壁)。太陽方向に垂直な平面に置き、窓形の光を落とす。
# ----------------------------------------------------------------------
def gobo_basis():
    z_up = Vector((0, 0, 1))
    u = z_up.cross(SUN_DIR).normalized()   # ゴボ平面の横軸
    v = SUN_DIR.cross(u)                   # ゴボ平面の縦軸 (右手系: u x v = d)
    return u, v


def solve_window_center(q, center, u, v):
    """床の目標パッチ中心 Q (x, y, z=0) を通る太陽光線とゴボ平面の交点を求め、
    ゴボ平面座標 (uc, vc) を返す。"""
    qv = Vector((q[0], q[1], 0.0))
    s = (qv - center).dot(SUN_DIR)
    p = qv - SUN_DIR * s
    rel = p - center
    return rel.dot(u), rel.dot(v)


def gobo_box(name, center, u, v, uc0, uc1, vc0, vc1, mat):
    """ゴボ平面座標の矩形 [uc0,uc1]x[vc0,vc1] を厚さ 0.06 の箱で作る。"""
    uc = (uc0 + uc1) * 0.5
    vc = (vc0 + vc1) * 0.5
    w = uc1 - uc0
    h = vc1 - vc0
    loc = center + u * uc + v * vc
    rot_mat = Matrix((u, v, SUN_DIR)).transposed()
    bpy.ops.mesh.primitive_cube_add(location=tuple(loc))
    ob = bpy.context.object
    ob.name = name
    ob.rotation_mode = "QUATERNION"
    ob.rotation_quaternion = rot_mat.to_quaternion()
    ob.scale = (w * 0.5, h * 0.5, 0.03)
    if mat:
        ob.data.materials.append(mat)
    return ob


def build_gobo(mats):
    u, v = gobo_basis()
    center = Vector((0, 0.5, 0.6)) - SUN_DIR * GOBO_DIST
    log(f"gobo center={tuple(round(c, 2) for c in center)} u={tuple(round(c, 2) for c in u)} v={tuple(round(c, 2) for c in v)}")
    wu, hv = GOBO_SIZE
    ww, wh = WINDOW_SIZE
    centers = [solve_window_center(q, center, u, v) for q in PATCH_CENTERS]
    for q, (uc, vc) in zip(PATCH_CENTERS, centers):
        log(f"patch {q} -> window center uc={uc:.2f} vc={vc:.2f}")
    # 窓の区間 (v2: 各窓は自分の vc 中心を使う。旧版の vc 平均化は
    # パッチを最大 ~1m ずらすバグだった — 桟の十字も一緒にずれていた)
    wins = []
    for (uc, vc) in centers:
        wins.append((uc - ww / 2, uc + ww / 2, vc - wh / 2, vc + wh / 2))
    # v6k: vc ストリップ方式で壁を構築。旧方式（下帯・上帯＋窓間の縦柱）は
    # 窓が uc 方向に分離している前提で、uc が重なる窓があると柱が窓の
    # 内部に入り開口を塞ぐバグがあった（v6j で中央窓が実質閉塞）。
    # 全窓の vc 境界で帯を切り、各帯で窓の uc 区間をマージし、隙間だけを
    # 壁にする。帯の境界は窓の vc0/vc1 そのものなので、各帯は各窓の
    # vc 範囲に完全に入るか完全に出るかのいずれかになる。
    vc_edges = sorted({-hv / 2, hv / 2}
                      | {w[2] for w in wins} | {w[3] for w in wins})
    pieces = []
    for a, b in zip(vc_edges, vc_edges[1:]):
        if b - a < 1e-6:
            continue
        ivs = sorted((w[0], w[1]) for w in wins
                     if w[2] <= a + 1e-9 and w[3] >= b - 1e-9)
        merged = []
        for s, e in ivs:
            if merged and s <= merged[-1][1] + 1e-9:
                merged[-1] = (merged[-1][0], max(merged[-1][1], e))
            else:
                merged.append((s, e))
        cur = -wu / 2
        for s, e in merged:
            if s > cur + 1e-9:
                pieces.append((cur, s, a, b))
            cur = max(cur, e)
        if cur < wu / 2 - 1e-9:
            pieces.append((cur, wu / 2, a, b))
    # 桟 (各窓の中央に縦桟・横桟。v6k: 窓縮小に合わせて細く
    # 縦桟半幅 0.20->0.08、横桟半幅 0.12->0.05 — ref の格子は細い)
    for (uc0, uc1, vc0, vc1) in wins:
        uc_c = (uc0 + uc1) * 0.5
        vc_cw = (vc0 + vc1) * 0.5
        wh = vc1 - vc0
        pieces.append((uc_c - 0.08, uc_c + 0.08, vc0, vc1))   # 縦桟
        for vc_bar in (vc_cw - wh / 6, vc_cw + wh / 6):        # 横桟 x2
            pieces.append((uc0, uc1, vc_bar - 0.05, vc_bar + 0.05))
    for i, (uc0, uc1, vc0, vc1) in enumerate(pieces):
        gobo_box(f"Gobo_{i:02d}", center, u, v, uc0, uc1, vc0, vc1,
                 mats["gobo"])
    log(f"gobo: {len(pieces)} pieces, {len(wins)} windows")
    return center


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
    bg.inputs[0].default_value = (*WORLD_BG, 1.0)
    bg.inputs[1].default_value = 1.0

    mats = {
        "floor": floor_material(),
        "desk_top": principled("DeskTop", (0.11, 0.11, 0.11), 0.9),
        # v6d: 下端中央 DeskFront の天板専用。ref は明るいベージュ (~150)。
        # 共有 desk_top (0.11) では影部で ~29 しか出ないため 0.32 に。
        "desk_top_front": principled("DeskTopFront", (0.32, 0.30, 0.28), 0.9),
        "metal": principled("MetalFrame", (0.12, 0.14, 0.16), 0.5, 0.3),
        "chair": principled("ChairDark", (0.12, 0.13, 0.14), 0.85),
        "book": principled("BookDark", (0.15, 0.16, 0.20), 0.9),
        "book2": principled("BookBrown", (0.20, 0.16, 0.12), 0.9),
        "uniform": principled("UniformNavy", (0.05, 0.055, 0.07), 0.95),
        # v6b: 胴専用。FILL が平らな背面に直撃して画素 94 になっていたため
        # uniform (0.05) よりさらに暗く (0.02)。腕・脚は uniform のまま。
        "uniform_torso": principled("UniformTorso", (0.02, 0.022, 0.028), 0.95),
        "hair": principled("HairDark", (0.04, 0.04, 0.06), 0.9),
        "shoe": principled("ShoeDark", (0.07, 0.06, 0.06), 0.7),
        "bag": principled("BagBrown", (0.08, 0.055, 0.035), 0.9),
        "gobo": principled("GoboBlack", (0.02, 0.02, 0.02), 1.0),
        # v6r14: (19,31) の床の影デカール用。ref は暗い冷色 (lum 22、RGB 16/22/27)。
        # 椅子背アルベド (0.12) が lum ~35-55 で出る照明下で lum ~22 を狙い
        # (0.05,0.065,0.09) とする。FILL は影なしのため遮光カードではなく
        # 暗色面そのもので影を再現する（2.5D 的な手法）。
        "floor_shadow": principled("FloorShadow", (0.015, 0.02, 0.028), 1.0),
        # v6r19: (19,31) の文脈＝上側バンドの床明化用。ref は x1500-1740・
        # y650-950 で lum 65-79 だが ren は 44-46 と暗い。R16 のアルベド 0.14 では
        # 明帯 lum 52.1 までしか届かなかったため、0.28（×2）に上げて再テスト。
        "floor_bright": principled("FloorBright", (0.28, 0.27, 0.24), 1.0),
        "wall": principled("WallDark", (0.05, 0.045, 0.04), 0.95),
    }

    # 床 (30x24。画面上端まで届くよう広めに)
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=(0, 0, 0))
    floor = bpy.context.object
    floor.name = "Floor"
    floor.scale = (15.0, 12.0, 1.0)
    floor.data.materials.append(mats["floor"])

    # v6r19: 暗デカールは置かない（単一軸：明デカールのアルベドのみ）。
    # R15/R18 で暗帯の画素一致（lum 43.3→23.8、ref 21.1）は確認済みだが
    # (19,31) DINO は不動だったため、今回は文脈明化だけを分離して検証する。

    # v6r16: (19,31) の文脈明化デカール。投影較正 (/tmp/c002_r16_diag.py):
    # スクリーン帯 x1500-1740・y650-950 の床 z=0 への逆投影は四角形
    # TL(1.183,2.475) TR(1.634,2.605) BL(1.240,1.701) BR(1.623,1.811)。
    # 軸平行ボックスでは下端が y1002 まで食み出すため、回転ボックスで近似
    # （中心 (1.420,2.148)、半幅 (0.235,0.388)、rot_z +0.28≒+16°）。
    # 上端 y650 付近の ref は lum ~39 で ren とほぼ一致するため、食み出し
    # (y609) は軽微。下端は暗帯 y950 に届かないよう半幅を絞ってある。
    # DeskRight (1.7,2.6) の脚下に一部入るが床上の薄板のため問題なし。
    # ChairRight の脚 (x<=1.15)・DeskFront とは干渉しない。
    box("FloorBrightDecal", (1.420, 2.148, 0.005), (0.235, 0.388, 0.005),
        mats["floor_bright"], rot=(0, 0, 0.28))

    # 奥壁 (v3: 画面上端の薄い帯 = 床の遠端と背景の境目を隠す暗色の壁)
    bpy.ops.mesh.primitive_cube_add(location=(0, 8.0, 3.0))
    wall = bpy.context.object
    wall.name = "BackWall"
    wall.scale = (15.0, 0.05, 3.0)
    wall.data.materials.append(mats["wall"])

    # 机・椅子・人物の配置 (リファレンス F155 の構図に合わせる)。
    # 机は +Y (教室の前) を向き、椅子・人物は机の -Y 側 (カメラ側)。
    # v2: 画面構図優先で再配置 — 少女の机と右机は同じ列 (y≈2.3-2.6)、
    # 手前中央の机と右下の大きな椅子を前景に、左机を中景の左端に
    make_desk("DeskGirl", 0.0, 2.6, 0.0, mats, bag=True)
    make_chair("ChairGirl", 0.0, 1.95, 0.0, mats)
    make_girl("Girl", 0.0, 2.6, mats)
    make_desk("DeskRight", 1.7, 2.6, 0.0, mats, books=True)
    # 右机の椅子は手前に引き出された状態 (v6d: (1.85,0.55) は world_to_camera_view
    # で画角外 (x=1.167) と判明し却下。椅子背の中心を最悪パッチ (14,24) の中心
    # (カメラ座標 x=0.66, y=0.31) に合わせるため、背中心 (0.85,1.35,0.72)
    # → カメラ (0.663,0.327) を満たす椅子中心 (0.85,1.585) に配置。DeskFront
    # (y<=0.81)・DeskRight (x>=1.125) とは干渉しない。回転 -0.12 で右下へ向ける)
    make_chair("ChairRight", 0.945, 1.4425, -0.24, mats)
    # v6r31: R27 と同一位置の第2椅子（ChairRight は不変）。座面 z-fighting
    # 回避で全体を z -0.005。背は ChairRight 背の 6cm 奥に並び、和集合で
    # x1100-1728 を覆う。
    _chair2 = make_chair("ChairRight2", 1.20, 1.4425, -0.24, mats)
    _chair2.location.z = -0.005
    # v6r36 (R36): ChairRight2 の背を六角形メッシュに置換（単一変数）。
    # R32 台形 + R31 高さの平坦上端（x1344-1404）+ 垂直ステップ（x1404-1456）。
    # 巻き順 TL,BL,BM,BR,TR,TM,TF はカメラ側 (-Y) を向く法線になる（R33 と同方向）。
    _back_old = bpy.data.objects.get("ChairRight2_back")
    if _back_old is not None:
        bpy.data.objects.remove(_back_old, do_unlink=True)
    _trap_verts = [
        (-0.2296, -0.2187, 0.9792),  # TL (1344,622) R31 height
        (-0.2296, -0.2912, 0.4645),  # BL (1281,938)
        (0.1581, -0.2982, 0.4147),   # BM (1550,1080)
        (0.3009, -0.2869, 0.4952),   # BR (1675,1080)
        (0.1910, -0.2597, 0.6882),   # TR (1625,930)
        (-0.0382, -0.2511, 0.7493),  # TM (1456,824) step bottom, on R32 edge line
        (-0.1562, -0.2151, 1.0042),  # TF (1404,624) flat end, on R31 edge line
    ]
    _trap_mesh = bpy.data.meshes.new("ChairRight2_back_mesh")
    _trap_mesh.from_pydata(_trap_verts, [],
                           [(0, 1, 2), (0, 2, 3), (0, 3, 4), (0, 4, 5), (0, 5, 6)])
    _trap_mesh.update()
    _back_new = bpy.data.objects.new("ChairRight2_back", _trap_mesh)
    _back_new.data.materials.append(mats["chair"])
    link(_back_new)
    _back_new.parent = _chair2
    _back_new.matrix_parent_inverse = Matrix.Identity(4)
    # ポストは新上端・右端に合わせて短縮（さもないと背の上にはみ出す）。
    for _sx, _ztop in ((-0.20, 0.9893), (0.20, 0.6724)):
        _post_old = bpy.data.objects.get(f"ChairRight2_post{_sx}")
        if _post_old is not None:
            bpy.data.objects.remove(_post_old, do_unlink=True)
        _post_new = cylinder_between(
            f"ChairRight2_post{_sx}", (_sx, -0.21, 0.44), (_sx, -0.26, _ztop),
            0.011, mats["metal"])
        _post_new.parent = _chair2
        _post_new.matrix_parent_inverse = Matrix.Identity(4)
    # v6r36 (R36): 平坦上端 TL->TF 区間の上面クアッド（単一変数・追加）。
    # R31 矩形背の上面と同一平面の 4 頂点クアッド。巻き順 FL,FR,BR,BL で法線は
    # 上向き (+Z 寄り)。箱キャップ（R35）は位置ずれのため除去する。
    _cap_old = bpy.data.objects.get("ChairRight2_topcap")
    if _cap_old is not None:
        bpy.data.objects.remove(_cap_old, do_unlink=True)
    _cap_verts = [
        (-0.2296, -0.2185, 0.9803),  # FL (1344,622) 側
        (-0.1562, -0.2185, 0.9803),  # FR (1404,624) 側
        (-0.1562, -0.1789, 0.9747),  # BR
        (-0.2296, -0.1789, 0.9747),  # BL
    ]
    _cap_mesh = bpy.data.meshes.new("ChairRight2_topcap_mesh")
    _cap_mesh.from_pydata(_cap_verts, [], [(0, 1, 2), (0, 2, 3)])
    _cap_mesh.update()
    _cap = bpy.data.objects.new("ChairRight2_topcap", _cap_mesh)
    _cap.data.materials.append(mats["chair"])
    link(_cap)
    _cap.parent = _chair2
    _cap.matrix_parent_inverse = Matrix.Identity(4)
    make_desk("DeskFront", 0.9, 0.5, 0.0, mats, top_mat=mats["desk_top_front"])
    # 手前中央の机の椅子は画面外 (リファレンスでも机の手前に椅子は見えない)
    # v6r10: 左前景の机・椅子を投影較正で ref 位置へ。机中心 (-1.48,1.24)
    # （far-right 角が画像 (211,428)＝ref の丸い角 (210,427) に一致）。
    # 椅子は机の右側に引き出された位置 (-0.75,1.15)（背上端・座面・脚の逆投影）。
    make_desk("DeskLeftFront", -1.48, 1.24, 0.0, mats)
    make_chair("ChairLeftFront", -0.75, 1.15, 0.0, mats)
    make_desk("DeskBackRight", 2.2, 4.2, 0.0, mats)
    make_chair("ChairBackRight", 2.2, 3.55, 0.0, mats)

    # ゴボ壁 (窓光)
    build_gobo(mats)

    # ライト
    sun_data = bpy.data.lights.new("Sun", "SUN")
    sun_data.energy = SUN_ENERGY
    sun_data.angle = SUN_ANGLE
    sun_data.color = (1.0, 0.94, 0.84)
    sun = link(bpy.data.objects.new("Sun", sun_data))
    sun.rotation_mode = "QUATERNION"
    sun.rotation_quaternion = SUN_DIR.to_track_quat("-Z", "Y")

    fill_data = bpy.data.lights.new("FillArea", "AREA")
    fill_data.energy = FILL_ENERGY
    fill_data.shape = "RECTANGLE"
    fill_data.size = 8.0
    fill_data.size_y = 5.0
    fill_data.color = (0.90, 0.93, 1.0)
    try:
        fill_data.use_shadow = False
    except Exception as e:
        log(f"fill shadow off skipped: {e}")
    fill = link(bpy.data.objects.new("FillArea", fill_data))
    fill.location = (3.5, -2.0, 4.5)
    fill.rotation_mode = "QUATERNION"
    aim = Vector((0, 0.5, 0)) - Vector(fill.location)
    fill.rotation_quaternion = aim.to_track_quat("-Z", "Y")

    # v6m: 遠方床スポット 2 本 (左上・上部の明るい背景)。影なし。
    for name, loc, target, energy, size_deg in (
            ("FarSpotL", FARSPOT_L_LOC, FARSPOT_L_TARGET, FARSPOT_L_ENERGY,
             FARSPOT_L_SIZE_DEG),
            ("FarSpotC", FARSPOT_C_LOC, FARSPOT_C_TARGET, FARSPOT_C_ENERGY,
             FARSPOT_C_SIZE_DEG)):
        spot_data = bpy.data.lights.new(name, "SPOT")
        spot_data.energy = energy
        spot_data.spot_size = math.radians(size_deg)
        spot_data.spot_blend = FARSPOT_BLEND
        spot_data.color = FARSPOT_COLOR
        try:
            spot_data.use_shadow = False
        except Exception as e:
            log(f"farspot shadow off skipped: {e}")
        spot = link(bpy.data.objects.new(name, spot_data))
        spot.location = loc
        spot.rotation_mode = "QUATERNION"
        aim = Vector(target) - Vector(loc)
        spot.rotation_quaternion = aim.to_track_quat("-Z", "Y")
        log(f"farspot {name}: loc={loc} target={target} energy={energy} size={size_deg}deg")

    # カメラ
    cam_data = bpy.data.cameras.new("Cam")
    cam_data.lens = LENS
    cam = link(bpy.data.objects.new("Cam", cam_data))
    cam.location = CAM_POS
    cam.rotation_mode = "QUATERNION"
    aim = Vector(CAM_TARGET) - Vector(CAM_POS)
    q = aim.to_track_quat("-Z", "Y")
    if CAM_ROLL_DEG:
        from mathutils import Quaternion
        q = q @ Quaternion((0, 0, 1), math.radians(CAM_ROLL_DEG))
    cam.rotation_quaternion = q
    scene.camera = cam

    # フェード用 黒オーバーレイ (カメラ子, C001 と同じ方式)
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

    # コンポジター: 軽いブルーム (C001 と同じ)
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
        gl.inputs["Strength"].default_value = 0.0
        gl.inputs["Size"].default_value = 0.7
        ng.links.new(rl.outputs["Image"], gl.inputs["Image"])
        ng.links.new(gl.outputs["Image"], gout.inputs["Image"])
        log("compositor: bloom glare set")
    except Exception as e:
        log(f"compositor skipped: {e}")

    # ------------------------------------------------------------------
    # アニメーション: 静止 + 終盤フェードアウト (F160=0 -> F170=1)
    # ------------------------------------------------------------------
    fac = mix.inputs[0]
    # v4: ガンマ補正フェードキー。表示 (sRGB) でリニアな減光 (F160=1.0 -> F170=0)
    # にするには、シーンリニア空間の factor は 1-(1-t)^2.2 (t=0..1 を10分割)。
    # 単純な LINEAR 0->1 (v3) では表示上 F163 が 0.84倍にしかならなかった。
    fade_keys = ((155, 0.0), (160, 0.0),
                 (161, 0.207), (162, 0.388), (163, 0.544), (164, 0.675),
                 (165, 0.782), (166, 0.867), (167, 0.929), (168, 0.971),
                 (169, 0.994), (170, 1.0), (172, 1.0))
    for f, v in fade_keys:
        fac.default_value = v
        fac.keyframe_insert("default_value", frame=f)
    # v3: フェードをリニア補間に (リファレンスは -7.3/f のリニア減光。
    # Bezier だと立ち上がりが遅く F163 で ref 0.70倍に対し v2 は 0.89倍だった)
    try:
        ad = nt.animation_data
        if ad and ad.action:
            act = ad.action
            fcurves = []
            if hasattr(act, "fcurves"):
                fcurves = list(act.fcurves)
            else:
                # Blender 4.4+ layered actions: layers -> strips -> channelbags
                for layer in act.layers:
                    for strip in layer.strips:
                        for cb in strip.channelbags:
                            fcurves.extend(cb.fcurves)
            for fc in fcurves:
                for kp in fc.keyframe_points:
                    kp.interpolation = "LINEAR"
            log(f"fade interpolation set to LINEAR ({len(fcurves)} fcurves)")
    except Exception as e:
        log(f"fade LINEAR set skipped: {e}")

    bpy.ops.wm.save_as_mainfile(filepath=BLEND_PATH, check_existing=False)
    log(f"saved: {BLEND_PATH}")
    return scene


# ----------------------------------------------------------------------
# レンダー
# ----------------------------------------------------------------------
def render_stills(scene, frames, res_pct=100, taa=32, out_dir=None):
    out_dir = out_dir or RENDERS_DIR
    os.makedirs(out_dir, exist_ok=True)
    scene.render.resolution_percentage = res_pct
    scene.render.image_settings.file_format = "PNG"
    try:
        scene.eevee.taa_render_samples = taa
    except Exception as e:
        log(f"taa set failed: {e}")
    for f in frames:
        scene.frame_set(f)
        scene.render.filepath = os.path.join(out_dir, f"key_F{f:03d}.png")
        bpy.ops.render.render(write_still=True)
        log(f"rendered key F{f}")


def render_preview(scene):
    os.makedirs(PREVIEW_DIR, exist_ok=True)
    scene.render.resolution_percentage = 50
    scene.render.image_settings.file_format = "PNG"
    scene.render.filepath = os.path.join(PREVIEW_DIR, "frame_####")
    try:
        scene.eevee.taa_render_samples = 4
    except Exception as e:
        log(f"taa set failed: {e}")
    scene.frame_start, scene.frame_end = FRAME_START, FRAME_END
    bpy.ops.render.render(animation=True)
    log("preview sequence rendered")


def main():
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else ["build"]
    mode = args[0] if args else "build"
    scene = build_scene()
    if mode == "still":
        frame = int(args[1]) if len(args) > 1 else 163
        render_stills(scene, (frame,), res_pct=50, taa=16,
                      out_dir=os.path.join(BASE_DIR, "renders"))
        # still は check_ という別名で保存し直す (keys と区別)
        src = os.path.join(RENDERS_DIR, f"key_F{frame:03d}.png")
        dst = os.path.join(RENDERS_DIR, f"check_F{frame:03d}.png")
        if os.path.exists(src):
            os.replace(src, dst)
            log(f"check still -> {dst}")
    elif mode == "keys":
        render_stills(scene, KEY_FRAMES)
    elif mode == "full":
        render_stills(scene, KEY_FRAMES)
        render_preview(scene)
    log(f"mode={mode} done")


main()
