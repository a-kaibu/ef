# ef — OP『悠久の翼』フレームパーフェクト再現プロジェクト

ef - the first tale. のオープニング映像（YouTube: k1DaACZbygk、1920×1080 / 24fps / 3,493フレーム / 全78カット）を、Blender 5.3.0 で1フレーム単位で再現するプロジェクト。

## 方針

- 手法はカットごとに最適化（2.5Dレイヤー構成が主軸）。EEVEE レンダー。
- 一致率は目視ではなく定量指標で測る：DINOv2（再現率%＋パッチグリッド）、CLIP、LPIPS、SSIM、PSNR、輝度差、色ヒストグラム相関。目標は再現率100%・完全一致。
- 測定ツールは `tools/dino_compare.py`。各カットのスコアは `production/<カット>/dino_v*.json` に残す。

## 構成

- `shotlist.md` / `shotlist.csv` / `shotlist.json` — 全78カットのカット表（フレーム範囲）
- `production/C001` 〜 `production/C078` — カットごとの build スクリプト、描画・測定スクリプト、スコア JSON
- `tools/dino_compare.py` — 定量比較ツール
- `setup_blender_project.py` — プロジェクト初期セットアップ

## このリポジトリに含まれないもの

転送方式の制約（テキストのみ）のため、バイナリ成果物は含まれていません：

- キーフレーム／プレビューのレンダー画像（PNG）とプレビュー mp4
- `.blend` ファイル
- リファレンスフレーム画像（`frames/`）とリファレンス動画
- Python 仮想環境と DINO/CLIP のモデル重み（`tools/venv`、`tools/models` など）

スクリプトとスコアから制作過程は再現・追跡できます。
