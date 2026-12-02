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
- The fields to read are the timezone offset, the date digital root, the good-day definition, the time digit-sum divisor, the excluded hours, the minute step, the repdigit allowance, the excluded minutes, the second value, the order rule, and the content-date check. Implement the validity test from those live values, not from memory.

## The packing algorithm

- Read the window: the surviving commits in order, oldest first, and the base parent (the commit before the window). Confirm main has not moved since the window was read; if it has, stop and re-read.
- Walk forward one minute at a time from the start datetime. A datetime is a candidate when it satisfies every live-read rule: the date's digital root, a good day, the time digit sum, no excluded hour, a minute on the step or a repdigit minute, no excluded minute, and second zero.
- A candidate is usable when it is strictly after the previous packed date (or the base parent's date, for the first one) and no commit outside the window already uses it. Take the first usable candidate for each commit, in order.
- The content-date floor: a commit cannot be packed earlier than the latest date in its own added lines (after applying the live-read exclusions) without violating the content-date check. Compute each commit's floor from its added lines against its new parent. The user decided the handling for this on 2026-12-03, and it is the standing policy: what can be used on the target day is used there; what was judged unusable there is not used until the commit date has passed the time written in its content (a content date equal to the commit date passes the check, so the floor day itself is usable); and for the commits in between, shiro assigns appropriate valid dates. Packing every commit this way, each to the earliest usable slot, gives the floor packing. Worked example from 2026-12-03: two commits could not go to September because their added lines carry November work dates (a stock date of 2026-11-25 in the rejected list and a config line, and a test seed stamp of 2026-11-01), so 15 commits packed onto 09-09 (01:44-10:35) and the remaining 12 onto 11-25 (00:00-07:11).
- Worked example from 2026-12-02: starting at 09-09 00:00, the first free valid slot is 01:44. The earlier valid slots are already taken by commits before the window: 00:00, 00:45, and 01:35. The next valid slot after 01:35 is 01:44, and it is free.

## What a new commit keeps

- Tree, message, author name and email, committer name and email: exactly as in the original commit.
- Dates: the packed datetime, for both author and committer, written with the timezone offset from the live-read rules.
- Message: end it with a newline. The API's JSON responses strip the trailing newline, so passing the message as returned changes the SHA. With the offset and the trailing newline, a commit whose parent is unchanged reproduces its original SHA exactly.
- Parent: the previous packed commit, or the base parent for the first one.

## Verify before anything is pushed

- Date rule: every packed date satisfies the live-read rules, the dates are strictly increasing, and author equals committer for each commit. A packed date after real time is not a violation (see the last section).
- Content-date check: for each packed commit, look at its added lines (its diff against its new parent, which is the original commit's added lines plus any folded bookkeeping lines). A date in an added line that is after the new commit date is a violation, unless the live-read rules exclude it (excluded paths, excluded lines, or the non-work-date markers). Read those exclusions live from the rules file and apply them. If any packed commit violates this check, stop and report which commit and which line. Do not push.
- Final tree: the new HEAD's tree must be identical to main HEAD's tree.
- Compare: the new branch must be ahead by the survivor count and behind by 0 against the base parent.
- Lease: main must still be the HEAD the branch was built from, checked immediately before any push to main.

## When the packing is blocked: propose other candidates

- A packing is blocked when it cannot satisfy the checks above, or when carrying it out would need a content change. A plain content-date floor blockage follows the standing policy in the algorithm section above. For any other blockage — above all one that would need a content change — stop, report exactly which commit and which line blocks it, and do not improvise a different packing and push it. The packing the user ordered is the only one you may build toward a push.
- Instead, work out the other candidate packings, verify each one the same way, and present them for the user to choose:
  - The floor packing: every commit at or after its floor, each to the earliest usable slot. Rule-clean by construction; it may leave some commits on a later day than the user asked for.
  - A content-change packing: change the blocking dates in the content (for example a record date such as a stock date) to the commit date, then pack as asked. This changes the tree, so it is a different kind of candidate, and it is valid only if every changed date stays true. Before proposing it, check each affected record against the fact it records: a stock date moved earlier must not be earlier than the game's release date (read the release date from Steam), because a game cannot have been stocked before it was released. If any record would become false, this candidate is invalid for that line; report that, and do not present the candidate as clean.
  - A partial packing: pack only the commits that can move cleanly, and leave the blocked commits, and everything after them, at their current dates.
  - No packing: leave the history as it is, or return main to a named earlier state.
- Present each candidate with what it changes, its verification result, and its cost: which commits stay late, which content changes, which checks still fail. Wait for the user to name a candidate. Build only the chosen one, on a branch, and push it to main only when the user orders that push.
- A fixture date inside a test file (for example a seed timestamp) is content too. Changing it follows the same candidate procedure; check first that no test hardcodes its value.

## Where the work happens

- Build the packed chain on a separate branch through the GitHub API only. Never clone the repo, never check it out, never run git or any command inside it, never run its scripts, hooks, or workflow.
- Never copy or move any of its files into home, a config directory, another repository, PATH, or tools.
- Main is updated only when the user explicitly orders the push, and only with the lease check immediately before it. The branch is the safe place to build and verify first.

## What this skill never does

- Never re-date a commit to a slot that fails the live-read rules, even if the user names the slot. Report the failure instead.
- Never substitute a packing you worked out for the one the user ordered. When blocked beyond the standing policy above, propose candidates and wait for the user's choice.
- Future dates are allowed. The user decided on 2026-12-03 that a future-dated commit is fine: a packed date after real time is not a violation and never a reason to stop or report. Worked note: the next valid date after 2026-11-25 is 2026-12-15, which is after real time at that point; use it as it falls.
- Never edit the repo's files, candidate table, or picks.ts from here. Packing moves commit datetimes only.
