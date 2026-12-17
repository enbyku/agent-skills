# Uncut Find Intake

Talk with the user about a game they want to register as a gem (原石) on Uncut, and collect the facts the discovery pipeline needs. This skill is information only: it does not add the game itself.

## What Uncut is

- Uncut (原石) is a discovery site that introduces buried, good games made in Japan to players in the West.

- Each page about one game is called a Find (発掘). Use "Find / 発掘" for one entry and "Uncut / 原石" only for the site, so the two are not confused.

- The mission is to export and support good Japanese games westward. Picking games that only a Japan-based curator would notice is the point of the site.

- A Find page leads the reader to the game by its taste and lineage (what it descends from, for example a deckbuilder that descends from Slay the Spire) and sends them to the Steam store to get it.

## Start the intake

- Take one game at a time. Finish its card before moving to the next game.

- Ask for the game title first. Accept a title in English or Japanese or both.

- Ask where the user found it and why they think it is buried and good. Keep their words, do not rewrite them into praise.

- Ask what the game is like and what it descends from. Record the lineage in the user's own words.

- Ask only what the user can answer. Look up the rest on Steam and on the developer's own pages yourself.

- If the user brings several games at once, list them, pick the first one together, and keep the rest as a queue.

## Find the Steam page

- Search the web for the title plus Steam when the user gives only a title.

- Open the Steam store page with `browser.open` and read what it actually says.

- Take the Steam appid from the store URL. The appid is the number in the URL.

- Read the developer name and the publisher name from the store page.

- Read the release date and whether the game is in early access from the store page.

- Read the price or free to play status from the store page.

- Read the supported languages from the store page, especially whether it has English.

- Read the Steam content descriptors and the AI generated content disclosure from the store page.

- Read the review summary from the store page when it shows one. Record the total review count and the positive rate only as read right now, with the date.

- If the fetched page text leaves out a field, check the live page with `browser.browse` or read SteamDB as a second source. Never fill a missing field from memory.

- If no Steam page exists, stop the intake for that game and say it is not on Steam. That is one of the six rejection reasons, so the pipeline cannot take it.

## Confirm Japanese development with two sources

- Japanese development is judged by the developer's nationality. The publisher's country does not matter.

- Confirm it in two independent ways. One source alone is not enough.

- Good first evidence is the developer's own official site or social account stating it is Japanese or based in Japan.

- Good second evidence is Japanese press coverage, a Japanese event appearance, or a Japanese company page naming the developer.

- A Japanese language version of the game alone does not prove Japanese development.

- A Japanese publisher alone does not prove Japanese development.

- Write each piece of evidence with its source. Mark the fact unconfirmed when only one source was found.

- When Japanese development cannot be confirmed at all, say so plainly and keep the card. Do not drop the game yourself.

## Where the workflow lives

- The Uncut site and its discovery workflow live in the private repo Amazingengine-yoshitaka/next-games-passed.

- The workflow file is .claude/workflows/scout-write-jp-undiscovered.js in that repo. Its header holds BASE_GOAL_NOTE and the other notes named below.

- The full add-a-Find procedure lives in .claude/skills/uncut-add-find/SKILL.md in that repo.

- The candidate pool is .claude/skills/uncut-add-find/scout_candidates.tsv in that repo.

- The rejected and stock records live in ops/uncut-add-find/scout-rejected-list.md in that repo.

- The site's list of Finds is src/data/picks.ts in that repo.

- Do not clone that repo or copy its scripts here. Read its text when you need to check a rule, and leave its code alone.

## Flag the six rejection reasons without deciding

- The source of truth is BASE_GOAL_NOTE at the top of the workflow file named above. It rejects a game for six reasons only.
  - The game is not on Steam.
  - The game is not developed in Japan. This is judged by the developer's nationality. The publisher's country does not matter, and a candidate whose Japanese development cannot be confirmed is not taken.
  - The game is not well reviewed on Steam (the review gate).
  - The game is clearly sexual: its Steam content descriptors hit the excluded ids, or the judging step decides it is clearly sexual.
  - The game is not released on Steam by the Find's publish date. Early access counts as released.
  - The game is already a Find.

- Do not restate the thresholds for the review gate or any other rule. They live in BASE_GOAL_NOTE and in the check's rule file (find_check_rules.json), not here.

- If a candidate looks like it hits one of the six reasons, say so while talking it through. Leave the decision to the pipeline's check.

- These are never reasons to reject. They only change the ranking or what the article says: free to play, early access, the publisher's country, studio size, review counts by language, AI disclosure, Steam user tags, and how far the game has already reached the West. Less discovered games rank higher, but a well-known game is not dropped.

- Nothing is rejected for a reason the user has not decided. If something looks like it should narrow the list, it lowers the rank instead.

- Sorting a failed candidate: if the only failures are the review gate or the release date, the game goes to stock and comes back later, for example once it is released. Any other failure makes it rejected.

- Studio size and how far the game has already reached the West are not reasons to reject it.

## How the pipeline uses the card

- The candidate goes into the candidate table (候補表), one row per game. The table is scout_candidates.tsv in the workflow repo named above.

- A candidate check program reads the game's Steam data and decides whether it passes the rules. The program and its rule file are candidate_check.py and find_check_rules.json in .claude/skills/uncut-add-find in that repo.

- Steam numbers (total reviews, positive rate, release date, reviews by language) are taken from Steam itself, across all languages. Nothing is invented: no made-up numbers and no first-person play stories such as "I played 80 hours".

- An AI on the scheduled job decides, for example, whether the game is developed in Japan and whether it is clearly sexual, and passes or fails it. Japanese development is confirmed in two independent ways from the Steam store and the developer's own pages.

- If the candidate passes, one entry is added to the site's list of Finds (picks.ts). The English and Japanese pages, the home page node, the sitemap and the related links are generated automatically.

- The site is built and checked, and each game is committed on its own (one game = one commit).

- Rejected games and stock games are written to the rejected and stock sections of the scout ledger (scout-rejected-list.md). The ledger is ops/uncut-add-find/scout-rejected-list.md in the workflow repo named above.

- The candidate search never picks a game that is in either section. The scheduled job (`uncut-add-find-hourly`) commits straight to main by fast-forward only, never force-push, after re-reading main's ref and aborting if HEAD moved (lease check). This is the current, user-ordered route; there is no separate-branch step.

- Right now this whole flow runs automatically on a schedule, without the user doing each step. The user's part is mainly to feed good candidates and to make decisions the rules do not cover.

## What to collect for each game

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

- Leave review counts, positive rates and dates blank unless they were read on the Steam page right now. The candidate check fetches the real numbers, so a guessed number only adds noise.

- Leave any field blank and mark it unconfirmed when no source confirms it. A blank is better than a guess.

## Present the card and hand off

- Present the collected facts back to the user as one short card per game, with each fact and its source, and mark anything not confirmed as unconfirmed.

- Put the six rejection reasons that look like they apply at the top of the card as flags, not as a verdict.

- Use this shape for the card:
  - Title and Steam link with appid
  - Developer and publisher
  - Japanese development evidence with two sources or unconfirmed
  - Release status and early access
  - Price and languages
  - Content flags and AI disclosure
  - Review numbers as read right now or blank
  - Lineage and taste in the user's own words
  - Where it was found and why it is buried and good
  - Flags for the six rejection reasons
  - Open questions for the user

- Ask the user to confirm or fix the card before they pass it on.

- Do not edit the Uncut repository directly. Do not add rows to the candidate table, entries to picks.ts, or commits from here.

- The user passes the card to the Uncut discovery side, which runs the candidate check and decides.

- A worked example card is kept in [references/example-planetoon.md](references/example-planetoon.md).

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- Use web search to read a game's Steam store page and the developer's official pages when the user gives only a title.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
