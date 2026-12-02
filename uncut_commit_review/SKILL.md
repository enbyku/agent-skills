# Uncut Commit Review

Review the Uncut repo's recent commits against the user's rule, and produce a fold plan for the bookkeeping-only ones. This skill only reads and plans. It never edits the repo, never commits, and never runs the repo's code.

## The rule

- Every commit in the Uncut repo must contain a new title (a new Find) or a new feature. A commit that only records bookkeeping is not allowed. This is the user's decision (2026-12-02).

- The commit-date rule's values live in `commit_date_rules.json` in the Uncut repo. That file is the only source of truth for the date rule. Read it live through the GitHub API each time you review, and never copy its values into this skill or any other file.

## Read the log

- Read the recent commits through the GitHub API only (the `custom.github` helper, `GET /repos/Amazingengine-yoshitaka/next-games-passed/commits?per_page=N`). Never clone the repo, never check it out, and never run git inside it.

- Convert each commit's author date to JST (+0900) before judging it, because the date rule is read in that timezone.

- Read the commit's author date and committer date separately. They must match.

## Classify each commit

- New title: the subject adds a Find article, of the form `feat: 発掘記事「<作品名>」(Steam <appid>) を追加`.

- New feature: the subject changes how the workflow behaves, of the form `feat(uncut): ...` or `fix(uncut): ...`, such as a rule change, a new mechanism, or a change to how records are sent.

- Bookkeeping only: neither of the above. Typical signs are a subject that only records dropped works in the rejected list, or a `chore:` subject that only updates ops files. A commit with no conventional-commit prefix that only records something also belongs here.

- Count the three groups and list every bookkeeping-only commit with its short hash, JST time, and subject.

## Check the date rule

- Read `commit_date_rules.json` live through the GitHub API (`.claude/skills/uncut-add-find/commit_date_rules.json` in the same repo). Use its values to check each commit: date digit root, good day, time digit sum, excluded hours, minute step or repdigit, excluded minutes, second, author equal to committer, strictly after the previous commit, and not in the future.

- Report how many commits violate the date rule, with the reason for each violation. Do not restate the rule's values in your report beyond what is needed to name the violated check.

## Produce the fold plan

- Fold each bookkeeping-only commit into the next commit after it that has a new title or a new feature, keeping the order and the content unchanged. The final tree must stay the same as before the fold.

- Never fold into a Find commit. A Find commit holds only the Find's footprint, so ops changes folded into it would break that rule. Fold into feature commits.

- If several bookkeeping-only commits sit between two substantive commits, fold all of them into the same next feature commit.

- Write the plan to a file: which commits fold into which, the resulting commit count, and the earliest commit that changes (everything from there to HEAD gets a new hash). Note that rewriting history needs a force push, and the rewrite tool is a CLI the user runs on their own side.

- The plan is the deliverable. Executing the fold and the force push happens on the repo's side (the user's own machine or Claude Code there), never from here.

## What this skill never does

- Never clone, check out, or open the Uncut repo in an editor. Never run git or any command inside it. Never run its scripts, hooks, or workflow.

- Never copy or move any of its files into home, a config directory, another repository, PATH, or tools.

- Never add rows to the candidate table, entries to picks.ts, or commits to the repo from here. The intake skill (`uncut_find_intake`) collects candidate facts; this skill reviews the log. Neither of them edits the repo.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- Use the GitHub API through the `custom.github` connector helper for all reads. If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
