# Timed Browser Registration

## Map every timed stage first

- List each stage the user timed separately before scheduling anything, such as provisional registration, the verification mail itself, final registration, and a later form submission. A round time for one stage does not imply the others may land off round.

- Confirm the fallback for a missed stage before the first attempt. When the user wants round times, slip the whole stage to the next agreed round slot instead of sending a few minutes late.

- Work backwards from the send or submit moment and start preparation at least five minutes earlier. Browser operation, sign-in approval, and form checks are slow enough that starting at the target minute misses it.

- Treat a scheduled job as unproven until it actually starts. Check that preparation has begun inside the lead window, and start the same preparation directly when the scheduled run has not appeared.

## Freeze the exact identifier

- Verify the exact identifier variant that will be submitted before the timed attempt, character for character. Plus addressing, dotted local parts, and other mailbox aliases can be rejected by a site or treated as a different account even when they reach the same inbox.

- Re-check the saved login identifier after the user edits it in secure storage. Do not assume an edit landed in the form the timed attempt will use, and stop before sending when the variant differs from the one the user approved.

- Search the connected mailbox across all folders, including spam and trash, when an earlier verification mail cannot be found. A normal inbox search missing the mail does not prove the address differs.

- Keep registration details the user supplies for one form inside that form. Do not record account, bank, or address details in memory, notes, or this skill.

## Keep one screen from provisional to final

- Keep the same browser window and the same code entry screen alive from provisional registration through final registration. A fresh browser may not be able to return to a code screen that only exists in the original session.

- Settle the code path before the timed send. Confirm how the code will reach the waiting screen, what approval card the user may see, and what happens if that path fails, so the fallback is a decision already made rather than a new question after expiry.

- Watch the code expiry against the final registration slot. When the final slot would fall after expiry, redo provisional registration at the next round slot instead of holding an expired code.

- Report a missed stage with the next round slot already set. Name what failed, whether anything was sent, and the new preparation and send times in the same message.

## Reach press-only state for form registration

- Fill and validate the whole form well before the submit minute, through the confirmation screen when the site has one. The timed moment should contain only the final press.

- Surface optional checkboxes and category choices while there is still time to change them. A choice noticed at the confirmation screen minutes before submission forces a rushed decision or a wrong default.

- Verify completion on the site itself and by any completion mail. Report which of the two you actually saw, and do not claim the mail arrived when only the site confirmed.

## Available connectors

- [Gmail](/opt/hatch/connectors/gmail/CONNECTOR.md) for finding verification and completion mail across all folders when the registration address is a connected Gmail account.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Rehearse the full path once without the timed send when the site allows reaching the final screen safely. Discovering a rejected identifier variant or a broken code path during rehearsal costs no round slot.

- Split a long registration into an account stage and a profile or circle stage with separate round times. Each stage then fails and retries on its own instead of expiring the other.
