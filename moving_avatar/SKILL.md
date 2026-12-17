# Moving Avatar

静止画アバター変更の正本は `avatar_edit` スキル。本スキルは動画版（moving avatar）に固有の差分だけを持つ。原画参照・1点だけ変更・目視確認・exact crop シート化の手順は `avatar_edit` に従い、ここでは繰り返さない。

## 動画固有の差分

- 同じ顔・髪を動画でも使うため、原画を `media.generate_video` の画像参照として渡し、`avatar.get` の video_variants を読む。
- 動画は静止画シートより難しく、動きのために新規生成が要る分だけ顔が再びずれる。提示前に各フレームを原画の顔と照合する。
- 候補を選ぶのはユーザー。選ばれた candidate_id で `avatar.set` する。
- `avatar.get` を再度呼び、image_path が設定した候補と一致し、video_variants で video_available が true であることを確認してから、動く版が用意できたと言う。
- 動く版は画像・動画パス付きで提示し、拡大確認を頼む。

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.
