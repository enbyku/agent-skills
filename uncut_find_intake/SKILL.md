# Uncut Find Intake

Talk with the user about a game they want to register as a gem (原石) on Uncut, and collect the facts the discovery pipeline needs. This skill is information only: it does not add the game itself.

## What Uncut is

- Uncut (原石) is a discovery site that introduces buried, good games made in Japan to players in the West.

- Each page about one game is called a Find (発掘). Use "Find / 発掘" for one entry and "Uncut / 原石" only for the site, so the two are not confused.

- The mission is to export and support good Japanese games westward. Picking games that only a Japan-based curator would notice is the point of the site.

- A Find page leads the reader to the game by its taste and lineage (what it descends from, for example a deckbuilder that descends from Slay the Spire) and sends them to the Steam store to get it.

## How a game is judged

- The rules for what rejects a candidate outright and what only ranks it are kept in one place: the BASE_GOAL_NOTE at the top of the Uncut discovery workflow. That note is the source of truth. Do not restate its thresholds or invent your own.

- Two things are required: the game is developed in Japan, and it is well reviewed on Steam.

- Being buried is a ranking signal, not a cut-off: few reviews, few English reviews, or no coverage in major media make a game rank higher, not fail.

- Some things do fail a candidate, for example a game that is not released yet, a game the pipeline cannot confirm as developed in Japan, or content that is clearly sexual. The exact rules and values live in the workflow and its rule files, not here.

- Studio size and how far the game has already reached the West are not reasons to reject it.

- When the user is unsure whether a game qualifies, collect the facts below and leave the decision to the pipeline's check. Do not reject or accept on the pipeline's behalf.

## Where and how unsuitable gems are filtered out

- The source of truth is BASE_GOAL_NOTE in the discovery workflow. It rejects a game for six reasons only:
  - The game is not on Steam.
  - The game is not developed in Japan. This is judged by the developer's nationality. The publisher's country does not matter, and a candidate whose Japanese development cannot be confirmed is not taken.
  - The game is not well reviewed on Steam (the review gate).
  - The game is clearly sexual: its Steam content descriptors hit the excluded ids, or the judging step decides it is clearly sexual.
  - The game is not released on Steam by the Find's publish date. Early access counts as released.
  - The game is already a Find.

- These are never reasons to reject. They only change the ranking or what the article says: free to play, early access, the publisher's country, studio size, review counts by language, AI disclosure, Steam user tags, and how far the game has already reached the West. Less discovered games rank higher, but a well-known game is not dropped.

- Nothing is rejected for a reason the user has not decided. If something looks like it should narrow the list, it lowers the rank instead.

- Machine step: a candidate check program reads the game's real numbers from Steam and gives a pass or fail for each item. Which items exist and which ones stop a candidate is set in the check's rule file (find_check_rules.json). Japanese development is shown there only as material, not decided.

- Sorting a failed candidate: if the only failures are the review gate or the release date, the game goes to stock and comes back later, for example once it is released. Any other failure makes it rejected.

- AI judging step: an AI on the scheduled job decides, for example, whether the game is developed in Japan and whether it is clearly sexual, and passes or fails it. Japanese development is confirmed in two independent ways from the Steam store and the developer's own pages.

- Records: rejected games and stock games are written to the rejected and stock sections of the scout ledger (scout-rejected-list.md). The candidate search never picks a game that is in either section. The scheduled cloud job pushes to a separate branch set in its settings, not straight to main. When its records reach main is not confirmed here.

- What this means for this skill: if a candidate the user brings looks like it hits one of the six reasons, say so while talking it through. Do not turn a game away for any of the non-reasons, such as being free or in early access.

## How one game becomes a Find

- The candidate goes into the candidate table (候補表), one row per game.

- A candidate check program reads the game's Steam data and decides whether it passes the rules.

- Steam numbers (total reviews, positive rate, release date, reviews by language) are taken from Steam itself, across all languages. Nothing is invented: no made-up numbers and no first-person play stories such as "I played 80 hours".

- If the candidate passes, one entry is added to the site's list of Finds (picks.ts). The English and Japanese pages, the home page node, the sitemap and the related links are generated automatically.

- The site is built and checked, and each game is committed on its own (one game = one commit).

- Right now this whole flow runs automatically on a schedule, without the user doing each step. The user's part is mainly to feed good candidates and to make decisions the rules do not cover.

## What to collect from the user

- Collect these for each game. They follow the columns of the candidate table, so the facts can be passed on as they are.

- Game title, in English and in Japanese if it has one.

- The Steam store URL, or the Steam appid (the number in the store URL).

- Developer and publisher names.

- Why the developer counts as Japanese: where the studio or person is based, a Japanese official site or social account, Japanese press or event appearances. Write where each piece of evidence came from.

- Whether the game is released on Steam yet, and whether it is in early access.

- Whether it is free or paid.

- Supported languages, especially whether it has English.

- Any content the user knows may be adult or sensitive, so the check can look at it.

- What the game is like and what it descends from (its lineage or origin game), in the user's own words.

- Where the user found it and why they think it is buried and good.

- Leave review counts, positive rates and dates blank unless the user read them on the Steam page right now. The candidate check fetches the real numbers, so a guessed number only adds noise.

## Hand off, do not edit the repo

- Do not edit the Uncut repository directly. Do not add rows to the candidate table, entries to picks.ts, or commits from here.

- Present the collected facts back to the user as a short list per game, with each fact and its source, and mark anything not confirmed as unconfirmed.

- The user passes the list to the Uncut discovery side, which runs the candidate check and decides.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- Use web search to read a game's Steam store page and the developer's official pages when the user gives only a title.
