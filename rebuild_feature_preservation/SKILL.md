# Rebuild Feature Preservation

## Inventory the settled build before rebuilding

- List every feature of the previous build before you replace any part of it. Cover format and aspect, layout, audio, animated or moving elements, timing and placement of choices, and every screen or surface that reuses a shared asset.

- Read the settled structure record beside the previous build itself. Treat a choice point, stage boundary, or unlock condition as placed where the record puts it, and do not move it to an earlier or more convenient point while rebuilding.

- Mark each inventoried feature as keep, change on the user's order, or remove on the user's order. Treat anything unmarked as keep, because silence during a rebuild is not permission to drop a feature.

- Keep the previous build runnable or recoverable until the replacement passes the comparison below. Do not overwrite the only copy of a working format, asset set, or assembly script while experimenting.

## Keep shared values in one source

- Put shared parameters, asset paths, labels, and structure values in one external source such as a config or data file. Read them from there everywhere they appear, so one change updates the game, gallery, thumbnails, and listing surfaces together.

- Sweep every sibling surface after changing a shared asset or value. Check galleries, covers, title screens, and previews by opening them, not by assuming they read the same source.

- Keep slots that are meant to differ actually different. When two positions share a base asset and differ only in one named layer, build them from that same base and verify the differing layer is present and not identical in both.

- Distinguish placeholder material from final material in the inventory. A rebuild with placeholders proves structure only, and it does not count as the finished work.

## Verify against the previous build

- Compare the replacement against the inventory feature by feature before presenting it. Play or run through the actual paths a user takes, including choice points and endings, instead of relying on unit checks or file presence alone.

- Check the easy-to-lose details by eye and ear. Confirm aspect and framing, music and sound, moving text or other animation, and the exact moment each choice or unlock appears.

- Report any feature that is missing, moved, or degraded as a defect in the same message that presents the rebuild. Do not present the rebuild as complete while a kept feature is absent, and do not wait for the user to catch the loss.

- Restore a lost feature from the previous build rather than recreating a similar one. When the user asked for the same thing, a lookalike in a different format is a failure, not a substitute.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Rebuild one slice first and compare it against the previous build before converting the whole set. A format or structure error found in one slice costs one redo instead of every asset.

- Keep a written feature checklist beside the project and update it when the user settles a new feature. The checklist is what the next rebuild is compared against.
