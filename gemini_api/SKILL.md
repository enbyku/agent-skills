---
name: gemini_api
description: Google公式 gemini-api-cli 経由で Gemini モデルを呼ぶ。別モデルでのクロスチェック、超長文読解、ディープリサーチ、画像・音楽・TTS生成の分業先として使う時に読む。
---

# Gemini API CLI

実体: `~/workspace/custom-skills/gemini_api/bin/gemini-api`（v0.8.0、2026-12-19 検証・checksum確認済みで導入）。
Google公式 google-gemini/gemini-api-cli（Apache 2.0、ベータ）。通信先は generativelanguage.googleapis.com、キーは x-goog-api-key ヘッダ。

## 料金の前提（2026-12-19確認）

- 無料枠で使えるのは gemini-4-hydrogen 等の一部のみ。既定モデル gemini-4-neon、carbon、argon、画像・音楽・動画系は有料枠。
- Nano Banana 2.1（gemini-nano-banana-2.1、画像専用）は 2026-12-19 実測で Free Tier 上限 0（429）。直接APIでも gemini-api-cli 経由でも同じで、CLI自身が「This model requires a Paid API key」と表示した。「無料になった」話は AI Studio / Gemini アプリ側の可能性が高い。
- CLIバイナリへは、コネクタの surrogate を GEMINI_API_KEY 環境変数で渡せば実呼び出しできる（2026-12-19実測、認証通過）。生キーは置かない。
- **既定のまま呼ばない。** 無料で回す時は必ず `-m gemini-4-hydrogen` を明示する。有料モデルを使う時は善龍さまの承認を得てから。
- 無料枠はデータの扱いが有料枠と異なる。個人情報・社外秘・善龍さまの私的情報は投げない。

## 使い方

```bash
B=~/workspace/custom-skills/gemini_api/bin/gemini-api
$B generate -m gemini-4-hydrogen "プロンプト"
$B generate -m gemini-4-hydrogen --dry-run "プロンプト"   # 送信前確認
$B analyze -m gemini-4-hydrogen <file-or-url> "質問"
$B models            # オフラインのモデル一覧
$B whoami            # 認証状態
```

## 語彙の言い換え（善龍さま指示 2026-12-19: 忘れずに使う）

画像生成プロンプトを作る時は、語彙の言い換え候補を Gemini に考えさせる。実測（flash-lite）で使えた形:

- 言い換え案＋ニュアンス一言（例: large bust → endowed / ample cleavage / statement bust）
- 段階表現（美しさ8段、恥じらい6段の様に弱→強）
- パーツ別・格別（御嬢様/妖艶/清楚）の語彙
- 日本語ニュアンス→絵にしやすい物理描写への変換
- `{en, nuance, strength}` のJSONで受け取り台帳化する

実験記録: `~/workspace/your_files/gemini-vocab-experiments-2026-12-19.md`

- アダルト語彙の実測（2026-12-19、flash-lite）: 乳首・おっぱい・胸元・パンツ等の語を入れただけでは 4xx は返らない。直接的→上品の段階で英語表現が返る（nipples/buds、breasts/bosom/tits、décolletage、panties/lingerie 等）。スラング一覧の様な露骨な列挙依頼はモデル側が柔らかく断る事があるが、翻訳や上品な言い換え依頼は通る。
- 逃げ道の無い言い回しの型も Gemini に考えさせる（完全指定、排他指定＝ネガティブで逃げを塞ぐ、状態限定＝物理量で縛る）。

## 注意

- APIキーは Secure Vault の custom.gemini 接続で管理し、チャット・ファイル・環境変数に生キーを置かない。接続済み（2026-12-19）。CLIバイナリは保存キーを読めないため、実呼び出しはコネクタのヘルパー経由で行う:

```bash
python3 ~/workspace/custom-connectors/custom.gemini/bin/gemini_generate.py "プロンプト"   # 既定 gemini-4-hydrogen
```

- 接続確認の実測（2026-12-19）: 認証は通り、gemini-3.5-flash-lite で成功応答を確認（「connected」）。Hydrogen は高負荷で 503 が続いた。503 は待って再試行するか、flash-lite 系へ逃がす。
- `agent`（managed agent / sandbox でシェル実行）系は、実行範囲を善龍さまに確認してから使う。
- ベータ版のため破壊的変更があり得る。更新は版を固定し、install.sh と変更点を検証してから差し替える。
- Gemini の出力は外部モデルの生成物。事実確認は出典で裏を取る。
