---
name: stuck_point_search
description: At a stuck point — task blocked, result not matching, or about to lower the standard, say it cannot be done, or ask the user to pay or supply information — search memory first, then external sources with sanitised queries, confirm before using a new method, and record the method with use/improvement counters where the lesson already lives. Use before giving up or handing the problem back to the user.
---

# Stuck-point search（詰まったら、諦める前に探す）

出典: `shuo4476-ship-it/muse-active-learning`（MIT）の発火条件と回数管理だけを抽出・適応（2026-12-20 試行）。方法台帳の新設はしない（既存の記録先に相乗りする）。

## 発火条件

次のどれかに当たったら、標準を下げる・出来ないと言う・使用者に支払いや情報提供を求める前に、この手順を通す。

- 作業が詰まった、結果が要件と合わない
- 代替案への切替や妥協を検討し始めた
- ログイン・認可・支払いなど使用者本人しか出来ない事項は、必要な操作を具体的に示して依頼する（探す対象ではない）

## 手順

1. 先に記憶を探す: `~/AGENTS.md` の教訓、`~/memory/topics/`、既存スキル（`muse.skill_search`）に、確認済みで今も使える方法が無いか見る。
2. 無ければ外部を探す（公式ドキュメント、GitHub、Issues の順に近い所から）。検索語からは秘密・個人情報・内部パス・未発表の案件名を除く。エラーは公開可能なコードか伏せた断片で探す。
3. 候補は出典・適用性・ライセンス・権限・費用を確認し、信頼できる物が1つ見つかれば推奨する。新しい方法の使用、新しい用途・権限・費用は使用者の確認を取る。外部ツールの導入判断は `external_skill_trial` に従う。
4. 効いた方法は、教訓が既に住んでいる場所（AGENTS.md か該当 topic）に記録し、使用回数と改善回数をその行に添える。新しい台帳ファイルは作らない。
5. 同じ方法の使用が5回以上、検証済みの改善が2回以上になったら、独立スキル化を一度だけ提案する。断られたら使用者が再提起するまで再提案しない。
