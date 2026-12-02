# Uncut Buried Candidates

Propose buried game candidates for Uncut — games that came out a while ago and stayed undiscovered — and hand the user a card for each. This skill searches and proposes. It is information only: it never edits the Uncut repo, never adds rows to the candidate table or entries to picks.ts, and never decides pass or fail.

## What Uncut is, and what buried means

- Uncut (原石) is a discovery site that introduces buried, good games made in Japan to players in the West. Each page about one game is a Find (発掘).
- A buried game came out well in the past and was never dug up: few reviews, little or no Western reach, often a Steam page in Japanese only. The older it is, the better reviewed, and the fewer its reviews, the more buried it is.
- Recent releases are not buried. A game that came out in the last few months is the pipeline's fresh intake, not this skill's quarry, however good it is. Prefer the game that has sat undiscovered for years over the one that just launched.
- Buried is a ranking preference, not a rejection rule. Age, review count, and Western reach change the rank, never the pass or fail. The six rejection reasons are the same as in the intake skill, and their thresholds live in BASE_GOAL_NOTE and find_check_rules.json — read them there, never restate them here.

## Where to look

- Steam store search, filtered to older release dates and Japanese games, worked through past years rather than the current one, so that well-reviewed but little-reviewed games surface.
- SteamDB and overlooked-gem coverage, for older Japanese indie and doujin titles that never got an English release.
- Japanese developers' and circles' back catalogues. An older title by a developer whose newer game is known is often buried.
- Prefer games whose Steam page is Japanese-only, or that never received Western coverage. Those are the ones only a Japan-based curator would notice, which is the site's point.

## Exclude what is already known

- Read the site's list of Finds (src/data/picks.ts) and the rejected and stock sections of the ledger (ops/uncut-add-find/scout-rejected-list.md) through the GitHub API, in the private repo Amazingengine-yoshitaka/next-games-passed.
- Never propose a game whose appid is already a Find, or already recorded as rejected or stock. The candidate search never picks a game that is in either section.
- Read those files' text only. Do not clone that repo, check it out, or run any of its code.

## Verify each candidate

- Open the Steam store page with `browser.open` and read what it actually says: developer and publisher, release date, early access, price or free to play, supported languages (especially whether it has English), content descriptors and the AI generated content disclosure, and the review summary as read right now, with the date.
- Record the release date and how long ago the game came out. That age is the buried measure.
- Confirm Japanese development with two independent sources, the same standard as the intake skill: the developer's own site or social account, plus Japanese press, a Japanese event appearance, or a Japanese company page. A Japanese language version or a Japanese publisher alone does not prove it. Mark the fact unconfirmed when only one source was found.
- Flag the six rejection reasons that look like they apply, at the top of the card, without deciding. Leave the decision to the pipeline's check.
- Never invent Steam numbers, and never write first-person play stories. Leave a field blank and mark it unconfirmed when no source confirms it. A blank is better than a guess.

## Present the shortlist

- Present one short card per game, in the intake card's shape, plus two lines the intake card does not have: the release date with how long ago it came out, and why it stayed buried (no English, no Western coverage, a circle that stopped, a store page nobody translated, and so on).
- Rank the cards most buried first: older, better reviewed, fewer reviews, less Western reach.
- Hand the shortlist to the user to choose from. The chosen game goes through the intake skill for its full card and lineage. This skill does not add anything to the candidate table itself.

## Where the workflow lives

- The Uncut site and its discovery workflow live in the private repo Amazingengine-yoshitaka/next-games-passed.
- The workflow file is .claude/workflows/scout-write-jp-undiscovered.js in that repo; its header holds BASE_GOAL_NOTE, the source of truth for the rules.
- The full add-a-Find procedure is .claude/skills/uncut-add-find/SKILL.md in that repo. The candidate pool is scout_candidates.tsv beside it, and the check's rule file is find_check_rules.json beside it.
- The rejected and stock records are ops/uncut-add-find/scout-rejected-list.md, and the site's list of Finds is src/data/picks.ts.
- Read that repo's text through the GitHub API when a rule or a list needs checking. Leave its code alone.
