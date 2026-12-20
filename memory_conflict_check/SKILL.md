---
name: memory_conflict_check
description: Read-only cross-check of Muse's own memory files (MEMORY.md, memory/people and groups INDEX, memory/topics) for stale or mutually conflicting claims, producing a short 待核 (to-verify) list. Use when memory may have drifted, before acting on a lineup/status/schedule taken from memory, or when the user says memory looks wrong or outdated. Never edits memory files; corrections go through the normal memory route or the user's decision.
---

# Memory conflict check（記憶の衝突・失効チェック）

出典: `Rick-newbit/memory-curator`（MIT）の失効判断だけを抽出・適応（2026-12-20 試行）。大類ファイルへの再編・書式統一は Muse のシステム管理メモリと衝突するため持ち込まない。

## 手順（読み取り専用）

1. 同じ主題の主張を複数箇所から集める（`~/MEMORY.md`、`~/memory/people/INDEX.md`、`~/memory/groups/INDEX.md`、`~/memory/topics/*.md`）。片方だけ見て現行と決めない。
2. 硬いシグナルで判定する: 期限切れ、新しい日付の事実による置き換え、使用者の明確な訂正・撤回、実測による反証。硬ければ新しい方を現行とし、古い方を「置き換え済み」と特定する。
3. 軟いシグナル（長く話題に出ていない、古い気がする）だけでは失効と判定しない。要照合リストに入れ、何の証拠があれば決まるかを添える。
4. 同日で矛盾する、または日付不明の矛盾は自動判定せず、要照合リストで使用者の裁決を請う。使用者の最新の表明は常に最優先。
5. 報告は圧縮する: 衝突ごとに「主題 / 古い主張（出典） / 現行の主張（出典・日付）」を1行。要照合は別に短く列挙する。

## 境界

- メモリファイルは編集しない。修正は通常のメモリ経路か使用者の決定による。
- 私的メモリの内容を外部サービスへ送らない。照合はローカルで完結させる。
- 定期実行の配線は使用者が対応付けを確認するまでしない。
