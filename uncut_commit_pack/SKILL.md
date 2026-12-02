# Uncut Commit Pack

Pack the Uncut repo's commits into the earliest free valid time slots (re-date them), on a separate branch through the GitHub API only. This skill re-dates commits. It never changes their content, and it never touches main except by a force push the user explicitly orders.

## What packing means

- The user says "詰めろ" (pack it). That means: take the commits in order, oldest first, and give each one the next valid datetime that is free, starting from a start datetime the user gives.
- The first packed date must be strictly after the base parent's date (the commit before the window), because the order rule forbids equal or earlier dates. Each following date must be strictly after the previous packed date.
- A slot is free when no commit outside the rewritten window already uses it. Slots taken by commits before the window must be skipped, even if they are valid.
- Only the author and committer dates change. Tree, message, author and committer names and emails stay exactly as they are. Author date must equal committer date.
- The published values in picks.ts and their order do not change, so the published check is unaffected by packing. The packing only moves commit datetimes.

## The source of truth

- All rule values live in `commit_date_rules.json` in the Uncut repo. Read that file live through the GitHub API every time you pack, and use its values to decide what is valid. Never copy its values into this skill or any other file.
- The fields to read are the timezone offset, the date digital root, the good-day definition, the time digit-sum divisor, the excluded hours, the minute step, the repdigit allowance, the excluded minutes, the second value, the order rule, the content-date check, and the future check. Implement the validity test from those live values, not from memory.

## The packing algorithm

- Read the window: the surviving commits in order, oldest first, and the base parent (the commit before the window). Confirm main has not moved since the window was read; if it has, stop and re-read.
- Walk forward one minute at a time from the start datetime. A datetime is a candidate when it satisfies every live-read rule: the date's digital root, a good day, the time digit sum, no excluded hour, a minute on the step or a repdigit minute, no excluded minute, and second zero.
- A candidate is usable when it is strictly after the previous packed date (or the base parent's date, for the first one) and no commit outside the window already uses it. Take the first usable candidate for each commit, in order.
- The content-date floor: a commit cannot be packed earlier than the latest date in its own added lines (after applying the live-read exclusions). Compute that floor first, from the commit's added lines against its new parent, and never place the commit on a day before the floor. If the floor forces a later day, the following commits pack after it in order. Worked example from 2026-12-03: two commits could not go to September because their added lines carry November work dates (a stock date of 2026-11-25 in the rejected list and a config line, and a test seed stamp of 2026-11-01), so 15 commits packed onto 09-09 (01:44-10:35) and the remaining 12 onto 11-25 (00:00-07:11).
- Worked example from 2026-12-02: starting at 09-09 00:00, the first free valid slot is 01:44. The earlier valid slots are already taken by commits before the window: 00:00, 00:45, and 01:35. The next valid slot after 01:35 is 01:44, and it is free.

## What a new commit keeps

- Tree, message, author name and email, committer name and email: exactly as in the original commit.
- Dates: the packed datetime, for both author and committer, written with the timezone offset from the live-read rules.
- Message: end it with a newline. The API's JSON responses strip the trailing newline, so passing the message as returned changes the SHA. With the offset and the trailing newline, a commit whose parent is unchanged reproduces its original SHA exactly.
- Parent: the previous packed commit, or the base parent for the first one.

## Verify before anything is pushed

- Date rule: every packed date satisfies the live-read rules, the dates are strictly increasing, none is in the future, and author equals committer for each commit.
- Content-date check: for each packed commit, look at its added lines (its diff against its new parent, which is the original commit's added lines plus any folded bookkeeping lines). A date in an added line that is after the new commit date is a violation, unless the live-read rules exclude it (excluded paths, excluded lines, or the non-work-date markers). Read those exclusions live from the rules file and apply them. If any packed commit violates this check, stop and report which commit and which line. Do not push.
- Final tree: the new HEAD's tree must be identical to main HEAD's tree.
- Compare: the new branch must be ahead by the survivor count and behind by 0 against the base parent.
- Lease: main must still be the HEAD the branch was built from, checked immediately before any push to main.

## Where the work happens

- Build the packed chain on a separate branch through the GitHub API only. Never clone the repo, never check it out, never run git or any command inside it, never run its scripts, hooks, or workflow.
- Never copy or move any of its files into home, a config directory, another repository, PATH, or tools.
- Main is updated only when the user explicitly orders the push, and only with the lease check immediately before it. The branch is the safe place to build and verify first.

## What this skill never does

- Never re-date a commit to a slot that fails the live-read rules, even if the user names the slot. Report the failure instead.
- Never pack past real time. If the next valid slot would be after real time, stop and report it.
- Never edit the repo's files, candidate table, or picks.ts from here. Packing moves commit datetimes only.
