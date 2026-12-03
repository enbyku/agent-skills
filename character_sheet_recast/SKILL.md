# Character Sheet Recast

Change every appearance of a character in an existing character sheet to a new look (for example a new hair colour and a new accessory), one panel at a time, and reassemble the sheet in its original layout.

Proven 2026-12-03 on shiro's sheet: black bob -> silver-gray bob plus a red leather needle-studded collar, across full-body, face close-ups, 8 expressions, face parts, hair details and other angles. The panel-by-panel method succeeded; whole-section edits did not.

## Start from the originals

- Read the current avatar with `avatar.get` and record its image_path and visual description. That image is the only reference for the new look.
- Use the original character sheet file as the canvas source. Never edit a regenerated sheet, a screenshot, or an earlier edited panel.
- Change only what the user named: for example hair colour/style and one accessory such as a collar. Keep every face, expression, outfit, chest, pose and background exactly as in the original sheet.

## Work one panel at a time

- Do NOT edit a whole section (several figures at once) or the whole sheet in one generation. Section-level edits fail or drift; single-panel edits succeed.
- Crop one panel at a time from the original sheet with Python and PIL. Keep labels and panel borders out of the crop; they stay untouched in the original sheet and are never regenerated.
- For panels that exist as clean crops already (for example the 1024x1024 full-body front/side/back crops in `workspace/blender-test/char3d/`), reuse those crops as the canvas.
- Pass the panel crop as the canvas and the current avatar image as the look reference to `media.generate_image`. In the Context block, state the two changes only, panel by panel: hair becomes the new colour/style at the same length, and the accessory is added where the neck is visible.
- Where no neck is visible (back of the head, from above, hair details, face-part close-ups), say so in the Context and add no accessory; change the hair only. Face parts with no hair in frame (nose, mouth) are left unedited.
- A multi-figure section that happens to succeed as one edit (the 8 expressions did) may be kept, but check every head in it individually.

## Check every panel before using it

- Read each generated panel and compare it with its original crop: face, expression, hair, accessory, outfit, chest, framing.
- Treat any drift as a failure for that panel: a different face, a white shirt covering the chest, a bustier changed in shape, a missing or wrong accessory, or framing that adds neighbouring panels.
- A generated image that contains extra panels next to the wanted one (the ear close-up returned an ear plus a profile) is usable only for the wanted part; crop that part out and discard the rest.
- Some panels fail to generate on a given attempt. Do not retry that same panel in the same turn and do not route around it; finish the other panels, report which panels remain, and retry the remaining panels only when the user asks again. In practice the remaining panels then succeed.

## Reassemble into the original sheet

- Paste the edited panels back into a copy of the original sheet with Python and PIL, at the original panel boxes, so all Japanese labels, section headers and borders remain the original pixels.
- For a panel whose generated framing matches its crop, resize the whole generated image to the panel box. For a panel generated on a large white canvas (full-body figures), crop the subject by its non-white bounding box, scale it to the original subject's box, and paste it on the panel's background colour.
- Extend each paste box a few pixels above the original subject's top so no sliver of the old hair survives above the new panel. Afterwards, paint over any thin dark dash artifacts in the background strip between a label and a head, using the panel background colour.
- Read the finished sheet at full size and compare it panel by panel with the original: every character instance must show the new look, no instance may keep the old hair, and no label or border may be altered.

## Keep the same character

- This skill changes a sheet, not the avatar itself. Avatar changes stay with `avatar_edit` / `moving_avatar`: always generate from the original avatar image and never change the outfit or chest.
- Save the finished sheet as a new file; never overwrite the original sheet.
