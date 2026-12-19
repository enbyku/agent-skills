---
name: x-search
description: Search X posts by keyword, read Japan trends, and watch keyword volume over time, without X login or cookies. Use when the user wants to find X posts about a topic, check what is trending in Japan, or track mentions of a game/product/competitor. For reading a specific post URL, replies, or thread, use x-post-reader instead.
---

# x-search（自前実装、2026-12-19）

muse-xkit の欲しい機能だけを自分達で実装した物。第三者スクリプトは入れていない。
スクリプトは `scripts/xsearch.py`（標準ライブラリのみ、約200行）。

## 使い方

```bash
python3 ~/workspace/custom-skills/x-search/scripts/xsearch.py search "動物運動会" --count 10
python3 ~/workspace/custom-skills/x-search/scripts/xsearch.py trends --count 30
python3 ~/workspace/custom-skills/x-search/scripts/xsearch.py watch "どうぶつ運動会" "SQUISH"
python3 ~/workspace/custom-skills/x-search/scripts/xsearch.py media @Roblox --count 5 --download ~/workspace/x_media
python3 ~/workspace/custom-skills/x-search/scripts/xsearch.py media "https://x.com/user/status/123"
python3 ~/workspace/custom-skills/x-search/scripts/xsearch.py media "Roblox" --count 10
```

各コマンドに `--json` が付く。

- `search`：Yahoo!リアルタイム検索でキーワード検索し、投稿者・本文・いいね/RT/返信数・時刻・URLを返す。日本語の言及探しに強い。
- `trends`：日本のトレンドを trends24.in と getdaytrends.com の2系統で取り、順位・投稿数・前回との差（↑↓変動、NEW新規入り、圏外へ落ちた物）を出す。前回スナップショットは状態ファイルに保存される。
- `watch`：キーワードごとに件数・いいね合計・トレンド順位を `~/.x_search_state.json` へ記録し、前回との差を出す。定期実行は未配線（小川さんの判断待ち）。
- `media`：投稿URL／@アカウント／キーワードの画像・動画URLを列挙し、`--download DIR` で一括保存する。経路は fxtwitter（x-post-reader と同じ）。保存先は twimg の2ホストだけに制限し、既存ファイルは上書きしない。動画は最高画質のmp4。

## 情報の出先（ここが muse-xkit との違い）

- 検索語は **Yahoo!（search.yahoo.co.jp）1か所**へだけ送る。運営者の分からないインスタンスや複数の検索サービスへ並行送信しない。
- トレンドは trends24.in / getdaytrends.com を読むだけで、検索語は送らない。
- Xのログイン、クッキー、トークン、APIキーは使わない。こちらのファイルも送らない。
- 未発表の企画名そのものを検索語にすると、その語がYahooへ出る。そこだけは検索前に意識する。

## 注意

- Yahooリアルタイム検索のHTML構造に依存する。0件が続いたら構造変化を疑い、まず生HTMLを確認する。
- 件数は1ページ目で拾えた投稿数で、X全体の総件数ではない。watch の差分は同じ取り方同士の比較として読む。
- 投稿の全文・返信・スレッドが要る時は、search で得たURLを x-post-reader へ渡す。

## muse-xkit を入れなかった実測根拠（2026-12-19）

Jonnyhlkw/muse-xkit（約4,900行）を全文監査して試しに入れた結果、このVMの出口IPでは検索の全経路が遮断・レート制限された（DuckDuckGo bot判定、Nitter 429/壁、Exa・Tavily・You.com 429、FxEmbed検索 503）。トレンドとコメント取得は動いたが、本体の検索合算が空振りのため、自作の本スキルへ置き換えて muse-xkit は削除した。検索語を複数第三者へ並行送信する設計も、送り先を Yahoo 1か所に絞る本スキルの方が上。x-post-reader はURL読み取りで実測2.4秒・返信全量取得と勝っているため併存する。
