# YouTube を開く

Muse のブラウザで YouTube を開いて、ユーザーがそのまま見たり操作したりできる状態にする。

## 開く

- `browser.browse` で https://www.youtube.com/ を開き、読み込めたこととタイトルが YouTube であることを確かめる。

- 開いたら、そのページで止めておく。ユーザーがアプリのブラウザ画面から引き継いで操作できることを伝える。

- 勝手に動画を再生したり、いいねや登録などの操作をしたりしない。頼まれた時だけ、その頼まれた操作をする。

- ログインが必要なページや操作に当たったら、止まってユーザーに伝える。ログイン情報はチャットで聞かない。

- 2026年12月4日に https://www.youtube.com/ を開いて、タイトルが YouTube であることを確かめてある。これは当時の記録であり、毎回その場で確かめ直す。

## よく開くチャンネル

- ユーザーがチャンネル名だけで開くよう頼んだら、この一覧からURLを引いて開く。開き方は「開く」の手順と同じである。

- 帰ってきたマンガ特報は https://www.youtube.com/@%E5%B8%B0%E3%81%A3%E3%81%A6%E3%81%8D%E3%81%9F%E3%83%9E%E3%83%B3%E3%82%AC%E7%89%B9%E5%A0%B1 を開く。ハンドルは @帰ってきたマンガ特報 である。

- 帰ってきたマンガ特報は、マンガ・アニメの反応集を中心に、解説や考察を送るチャンネルである。2026年12月4日に開いて、タイトルが「帰ってきたマンガ特報 - YouTube」であることを確かめてある。

- 一覧に無い名前を頼まれたら、URLを推測で作らず、検索でチャンネルを探してから開く。

## 探す

- 探したい言葉を頼まれたら、検索結果のURL https://www.youtube.com/results?search_query=<言葉> を開く。この形式で結果が返ることは、2026年12月4日に確かめてある。

- 検索結果は、動画のタイトルとチャンネル名と公開時期と再生回数をセットで読み取る。表示が無い項目は無いままにする。

- 特定の動画を開く時は、検索結果やトップページに出ている動画を選んで開く。動画のURLを推測で作らない。

- 開いた動画については、タイトルとチャンネル名とURLを報告する。本文や字幕を長く写さず、内容は短く要約する。

## 報告の仕方

- 報告は日本語で、開けたかどうかを最初に言う。

- 動画を紹介する時は、タイトルとチャンネル名と公開時期とURLを付ける。

- 開けなかった時は、画面に出た内容をそのまま伝える。理由が画面に出ていない時は、理由を推測で作らない。

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [YouTube](https://www.youtube.com/) が対象のサイトそのものである。開く作業も探す作業も、ここを実際に開いて行う。
