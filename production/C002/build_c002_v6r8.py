# v6r8 (2026-11-14 00:5x JST, 00:48 定時 run): R8 — 床ティント冷却（単一変数）。
# v6r6 測定：(15,33) 0.527 と v6n 0.626 に届かず、全画面輝度 +11.8、色hist 0.162
# と暖色・明るさ過多のまま。床テクスチャの暖色アルベドが全画面の暖色を牽引している
# 可能性。変更：床ティント (0.78,0.97,1.35)->(0.70,0.95,1.45) のみ（R を下げ B を
# 上げて冷却）。SpotR 400W・椅子 R5 配置・その他は v6r6 のまま。狙い：色hist の改善
# と (15,33) の冷色化で v6n 超え。判定：DINO・SSIM・輝度・色hist が v6n を上回れば
# 採用。未達なら不採用（v6n が現行最良のまま）。
# v6r6 (2026-11-14 00:2x JST, 00:18 定時 run): R6 — SpotR のみ半減（単一変数）。
# v6r5 測定：(15,33) は 0.47->0.51 に改善したが v6n の 0.63 には届かず、全画面
# 輝度 +13.9 (v6n +5.4)、色hist 0.16 (v6n 0.30) と暖色・明るさ過多のまま。
# v6n の暗い滑らかな床が (15,33) 0.63 を取ったことから、DINO は暗い滑らかな床を
# 好む可能性。変更：SPOTR_ENERGY 800W->400W（中心 +31->+15 狙い）。色・コーン・
# 位置・ターゲットは維持。狙い：(15,33) を v6n 並み 0.6 台に回復しつつ全画面輝度を
# v6n 並みに近づける。判定：DINO・SSIM・輝度・色hist が v6n を上回れば採用。
# 未達なら不採用（v6n が現行最良のまま）。
# v6r5 (2026-11-13 23:3x JST, 23:08 定時 run の2回目反復): SpotR の弱化＋冷却。
# v6r4 測定：(15,33) 0.29->0.47 に回復したが v6n の 0.63 には届かず、(14,33)
# 0.465->0.295・(16,33) 0.447->0.311 と悪化、全画面輝度 +16.1 (v6n +5.4) と
# 色hist 0.17 (v6n 0.30) も悪化。画素実測 (F155 (15,33))：v6r4 は lum 91.5・
# std 2.5 と滑らかさ・明るさは ref (107.4, std 9.5) に近いが、色が暖かい
# (RGB 98.2/91.5/84.9 に対し ref 93.9/110.1/118.3)。床の暖色アルベドに対し
# 洗い出し光が強すぎ・暖かすぎるのが原因と判断。変更：SpotR のみ弱化＋冷却。
# エネルギー 1200W->800W (中心 +46->+31 狙い)、色を FARSPOT_COLOR
# (0.84,0.91,1.00) から専用 SPOTR_COLOR (0.70,0.85,1.00) へ。コーン 30°・
# 位置・ターゲットは維持。FarSpotL/C の色は変更しない (ループに色引数を追加)。
# v6r4 (2026-11-13 23:2x JST, 23:08 定時 run): 第4ゴボ窓を除去し、右床へ柔らかい洗い出し光 SpotR を追加。
# 診断 (23:08 run): (15,33) の崩壊は v6n->v6o で発生 (0.626->0.095)。v6o の椅子大型化で
# (15,33)・(15,32)・(15,34)・(11,24) が崩壊し、(16,32)・(16,33)・(11,27) は改善。
# v6p の第4窓は (15,33) を 0.10->0.23-0.28 に部分回復させただけ。画素実測 (F155):
# ref は滑らかで冷たい明るい床 (lum 107.4, std 9.5, RGB 93.9/110.1/118.3)。
# v6n は滑らかで暗い床 (lum 45.2, std 1.5) で DINO 0.63。v6p/v6r3 は硬い縁の窓形
# 光溜まり (lum 68.2/54.8, std 26.3/22.1) で DINO 0.27-0.30。切り抜き目視でも
# 第4窓の光溜まりは暖色の矩形＋桟の筋で、ref の滑らかな冷色の明るさと構造が違う。
# さらに v6r3 では (16,33) が lum 222 まで吹き上がる (椅子移動で光溜まりが露出)。
# 対策：硬い窓形プールをやめ、影なし・寒色・広角のスポットで右床を滑らかに洗う。
# 変更：(a) PATCH_CENTERS から第4パッチ (1.62,2.18) を除去 (3窓に戻す)。
# (b) SpotR を追加：真上 (1.62,2.18,6.0) から同床点を狙う。椅子背は垂直面のため
# 真上からの光はグレージングでほぼ当たらず、水平の床・天板のみ洗われる。寒色
# FARSPOT_COLOR (0.84,0.91,1.00)、影なし、30° コーン、blend 0.5。エネルギー
# 1200W は SpotC 実測 (1500W/8.3m で +32、効率 ~0.031/W@7m) から 6m で +50 狙い。
# 椅子は R3 配置 (1.04,1.30,-0.36) のまま。(11,24)/(11,27)/(19,31) を維持しつつ
# (15,33) と輝度バランスを v6n 並みに戻す狙い。
# v6r3 (2026-11-13 22:33 JST, 22:08 定時 run): R3 — R2 の微調整。
# R2 の結果：(11,27) は 0.12→0.62 に回復（傾き仮説・確認）したが (11,24) が
# 0.42→0.33 に低下。上辺が y≈572 とパッチ内に 7px 入ったため。
# 較正済み投影モデルの細かい探索で、y@1271∈[545,560] かつ y@1427>617 を満たすのは
# pos (1.04-1.06,1.30)・rot -0.30〜-0.36 のみ。中央値 (1.04,1.30,-0.36) を採用
# （予測 y@1271=559、y@1427=625。ref の上辺傾き 0.41px/px とも一致）。
# 変更（単一変数）：ChairRight (1.00,1.30,rot-0.30) → (1.04,1.30,rot-0.36)。
# 狙い：(11,24) を 0.4 台に回復しつつ (11,27) 0.6 台を維持し、DINO・SSIM で v6n 超え。
# 判定：(11,24) が 0.4 台に回復し (11,27) が 0.5 以上を維持し、DINO・SSIM が v6n を
# 上回れば採用（現行最良の更新）。未達なら不採用（v6n が現行最良のまま）。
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
# v6n は build_c002_v6n.py / c002_v6n.blend に保全済み。
# v6o (2026-11-13 17:05 JST, 16:58 定時 run): 最悪パッチ (19,31)＝右下前景の
# 椅子背 (c) の作り直し。v6n 測定：全フレームの最悪パッチが (19,31)
# [x1608-1660,y977-1028] に統一。画素実測：ref は暗く冷たい (lum 15.0,
# RGB 11.1/15.0/18.8) のに対し ren は暖かく明るい (lum 27.5, RGB 31.3/26.5/
# 24.8)＝ref では椅子背パネル、ren では暖色の床が写っている。右下象限の
# 標準偏差も ref 28.0 に対し ren 4.0 と平板。原因：現行 ChairRight
# (0.85,1.585,rot-0.12, 背 0.46x0.52) は画面で x0.55-0.76・y0.48-0.86 と
# 小さく、ref の椅子背 (x0.57-0.99・y0.55-画面外下、金属チューブ枠付き)
# を覆えない。投影探索 (/tmp/c002_chair_proj3.py)：背もたれ4隅を ref の
# チューブ上辺 TL(0.573,0.556)/TR(0.920,0.790)・下辺画面外に合わせると
# 最良は x=1.10,y=1.15,rot=-0.20,背半幅 w=0.37・半高 h=0.40 (score 0.0030。
# 位置・回転だけでは最良 0.0256 で幅が足りず、背の大型化が必須と判明)。
# 変更：(1) make_chair に back_w/back_h 引数を追加 (既定 0.23/0.26 で他椅子は
# 不変)。ChairRight のみ back_w=0.37, back_h=0.40 (0.74x0.80m)。
# (2) 椅子背の金属枠を新設：従来の post は背の上端 (z 0.85) を 0.10 突き抜けて
# 2本の棒に見えていた (ChairGirl でも同じ)。側面チューブを背の側辺に沿わせ
# (座面 z0.44→上辺)、上辺チューブで結ぶ U 字枠に。マテリアル chair_tube
# (0.36,0.38,0.42) は ref の明るい青灰チューブ (lum ~90) 用。
# DeskFront (0.9,0.5) との干渉なし (背中心 (1.05,0.92)、机 y 最大 0.81)。
# 他の変更なし (スポット色・SUN・FILL・WORLD_BG は v6n のまま)。
# v6p (2026-11-13 17:57 JST, 17:48 定時 run): 最悪パッチ (15,33) の再診断と修正。
# v6o ログの「椅子上辺が約35px高くパネルが明るい床を覆った」は誤りと判明：
# (1) 投影実測 (/tmp/c002_v6p_proj.py)：ChairRight_back 上辺は x=0.905 で
# 画像 y≈829px。パッチ (15,33) は y771-822 で上辺の 7px 上＝パネルは覆わない。
# back_h 感度も小さい (0.04 で約10px)。(2) 影テスト (/tmp/c002_v6p_shadowtest.py)：
# ChairRight を消したスティルでパッチ輝度は 41.2->29.7 とむしろ暗化＝椅子の
# 影ではなく、パッチ位置の床に太陽光が届いていないのが原因。ref 74.9 に対し
# ren はベース (FILL+環境) のみ ~30。(3) 画素実測：ref は x1738 で y710-850 が
# 明るい床 (75)、ren は同位置が暗い床。光帯の3パッチは帯中心線
# (-0.23,1.80)-(0.57,3.06)-(1.37,4.32) 上にあり、パッチ位置の床点 (1.62,2.18)
# は帯中心線から x で 1.6m 右に外れている (カメラ光線と床の交点 /tmp/c002_v6p_floor.py)。
# 変更：PATCH_CENTERS に第4パッチ (1.62, 2.18) を追加 (単一変数。窓サイズ・
# SUN・FILL・椅子は v6o のまま)。ゴボに第4の窓ができ、太陽光が当該床に落ちる。
# 椅子は光線を遮らない (床点への光線は z=1.12 で x≈2.94、椅子は x<=1.43)。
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
BLEND_PATH = os.path.join(BASE_DIR, "c002_v6r8.blend")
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
# v6p: 最悪パッチ (15,33) の床点 (1.62,2.18) に第4パッチを追加 (画面 (0.905,0.738))。
# v6r4: 第4パッチ (1.62, 2.18) を除去 (硬い窓形プールが (15,33) を壊すため)。
# 右床の明るさは SpotR の洗い出しで補う。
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
# v6r4: 右床の洗い出しスポット (上記ヘッダ参照)。
SPOTR_LOC = (1.62, 2.18, 6.0)
SPOTR_TARGET = (1.62, 2.18, 0.0)
SPOTR_ENERGY = 400.0
SPOTR_SIZE_DEG = 30.0
SPOTR_COLOR = (0.70, 0.85, 1.00)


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
    tint.inputs[2].default_value = (0.70, 0.95, 1.45, 1.0)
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


def make_chair(name, x, y, rot_z, mats, back_w=0.23, back_h=0.26):
    """椅子: 座面 0.46x0.44 (z=0.44), 背もたれは -Y 側 (椅子は +Y を向く)。
    リファレンスでは椅子はカメラ側 (-Y) に背を向けて置かれている。
    back_w/back_h: 背もたれの半幅・半高 (既定 0.23/0.26 = 0.46x0.52m)。
    v6o: 前景椅子 (ChairRight) は ref で大きく描かれるため back_w=0.37,
    back_h=0.40 で大型化。金属枠は背の側辺に沿う U 字チューブ
    (従来の post は上端を突き抜けて棒に見えていたため廃止)。"""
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
    # 傾き -0.14 rad: 背の側辺は z に対して y が tan(0.14)=0.141 だけ
    # -Y へ倒れる。側辺上の高さ z での y は edge_y(z)。
    tilt = -0.14
    add(box(name + "_back", (0, -0.235, 0.72), (back_w, 0.02, back_h),
            mats["chair"], rot=(tilt, 0, 0)))

    def edge_y(z):
        return -0.235 + math.tan(-tilt) * (z - 0.72)

    z_top = 0.72 + back_h * math.cos(tilt)
    y_top = edge_y(z_top)
    # 側面チューブ: 座面 (z=0.44) から背の上辺まで、背の側辺に沿う
    for sx in (-(back_w - 0.01), (back_w - 0.01)):
        add(cylinder_between(name + f"_tube_side{sx:+.2f}",
                             (sx, edge_y(0.44), 0.44), (sx, y_top, z_top),
                             0.013, mats["chair_tube"]))
    # 上辺チューブ: 左右の側面チューブの上端を結ぶ
    add(cylinder_between(name + "_tube_top",
                         (-(back_w - 0.01), y_top, z_top),
                         ((back_w - 0.01), y_top, z_top),
                         0.013, mats["chair_tube"]))
    for sx in (-0.20, 0.20):
        for sy in (-0.19, 0.19):
            add(cylinder_between(name + f"_leg{sx}{sy}",
                                 (sx, sy, 0.02), (sx, sy, 0.43), 0.013,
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
        # v6o: 椅子背の金属枠 (チューブ)。ref は明るい青灰 (lum ~90)。
        "chair_tube": principled("ChairTube", (0.36, 0.38, 0.42), 0.35, 0.5),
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
        "wall": principled("WallDark", (0.05, 0.045, 0.04), 0.95),
    }

    # 床 (30x24。画面上端まで届くよう広めに)
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=(0, 0, 0))
    floor = bpy.context.object
    floor.name = "Floor"
    floor.scale = (15.0, 12.0, 1.0)
    floor.data.materials.append(mats["floor"])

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
    # 右机の椅子は手前に引き出された状態 (v6o: 投影探索 /tmp/c002_chair_proj3.py
    # で ref の椅子背のチューブ上辺に合わせた配置・大型化。旧 (0.85,1.585)
    # rot -0.12・背 0.46x0.52 は画面で小さく最悪パッチ (19,31) を覆えなかった。
    # 新配置は DeskFront (y<=0.81)・DeskRight (x>=1.125) と干渉しない)
    # v6r1: 上辺をパッチ (11,24) 上端 (y≈555) に合わせるため位置のみ補間移動。
    # (v6p (1.10,1.15,-0.20) → v6n (0.85,1.585,-0.12) への f=0.52)
    make_chair("ChairRight", 1.04, 1.30, -0.36, mats,
               back_w=0.37, back_h=0.40)
    make_desk("DeskFront", 0.9, 0.5, 0.0, mats, top_mat=mats["desk_top_front"])
    # 手前中央の机の椅子は画面外 (リファレンスでも机の手前に椅子は見えない)
    make_desk("DeskLeftFront", -1.0, 0.9, 0.0, mats)
    make_chair("ChairLeftFront", -1.0, 0.25, 0.0, mats)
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
    for name, loc, target, energy, size_deg, color in (
            ("FarSpotL", FARSPOT_L_LOC, FARSPOT_L_TARGET, FARSPOT_L_ENERGY,
             FARSPOT_L_SIZE_DEG, FARSPOT_COLOR),
            ("FarSpotC", FARSPOT_C_LOC, FARSPOT_C_TARGET, FARSPOT_C_ENERGY,
             FARSPOT_C_SIZE_DEG, FARSPOT_COLOR),
            ("SpotR", SPOTR_LOC, SPOTR_TARGET, SPOTR_ENERGY,
             SPOTR_SIZE_DEG, SPOTR_COLOR)):
        spot_data = bpy.data.lights.new(name, "SPOT")
        spot_data.energy = energy
        spot_data.spot_size = math.radians(size_deg)
        spot_data.spot_blend = FARSPOT_BLEND
        spot_data.color = color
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
