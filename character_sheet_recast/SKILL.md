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

## Face-parts panels (tight close-ups)

- Measure the exact panel boxes from the sheet before cropping: scan a horizontal band through the panels for the near-white separator columns. On shiro's sheet the face-parts panels are eye x12-170, brow x171-315, nose x316-460, mouth x461-605, ear x606-765, contour x766-955, all y600-712. The first attempt used guessed boxes (ear 655-812, contour 815-960) that sliced through neighbouring panels, and every downstream edit inherited that error: an oversized ear, a split contour.
- Check every close-up panel at 2-3x zoom, side by side with the original panel, before assembling. Thumbnail montages are not a check; the bad ear and contour panels passed one.
- An extreme close-up whose subject is mostly skin (the contour/skin panel) may be repeatedly reframed by the image editor, which zooms out to a full profile. For such a panel, recolor the ORIGINAL pixels instead: restrict a dark-pixel mask to the zone where hair can actually be (for the contour panel: x > 90% of panel width, plus the top 20% of the panel where x > 68%), map luminance to silver (128 + L x 0.72, slight blue tint), and feather only inside the mask. An edge-connected mask alone is not enough there: shadowed cheek skin connects to the hair and gets recolored too, and in the eye panel the bangs connect to the eyelashes and eyes.

## Reassemble into the original sheet

- Paste the edited panels back into a copy of the original sheet with Python and PIL, at the original panel boxes, so all Japanese labels, section headers and borders remain the original pixels.
- For a panel whose generated framing matches its crop, resize the whole generated image to the panel box. For a panel generated on a large white canvas (full-body figures), crop the subject by its non-white bounding box, scale it to the original subject's box, and paste it on the panel's background colour.
- Extend each paste box a few pixels above the original subject's top so no sliver of the old hair survives above the new panel. Measure the original subject's true top first (scan the panel column for dark pixels): on shiro's sheet the other-angles heads start at y788 while their crops started at y800, and the hair-detail heads start at y591 while their crops started at y598, so the paste boxes had to start at y784 and y590 respectively.
- Never paint background-coloured rectangles over the strip between a label and a head to hide old-hair slivers. That strip also contains the tops of the NEW heads, so painting it flat-cuts them (this happened in v1 of the recast: full-body side and all other-angles heads were clipped). Cover slivers by enlarging the paste box itself, never by painting over the assembled sheet.
- Read the finished sheet at full size AND in zoomed section crops (top, middle, bottom) and compare panel by panel with the original: every character instance must show the new look, every head must be whole with no flat cut at the top, no instance may keep the old hair, and no label or border may be altered. A sheet that looks fine at thumbnail size can still have clipped heads; the zoomed check is what caught it.
- When a corrected panel replaces an earlier paste, restore the whole affected region from the ORIGINAL sheet first, then paste the correction. Never stack a new paste over an old one: if the corrected box is smaller or shifted, the old image peeks out at the edges and the panel looks misaligned (this happened with the face-parts band in v4: the first ear/contour pastes stuck out from behind the corrected ones). Zoom in on the seams after any re-paste.
- A subject can cross a section border in the original sheet: on shiro's sheet the 45-degree head's hair reaches x1014-1020, past its paste box (to 1012) and into the expressions section's margin, and the face-parts panel images start at y593, above their guessed boxes (y600). Scan the frame just outside every paste box for original-dark pixels that are unchanged in the result; extend the box to cover them. A spill into a neighbouring section may be rendered by that section's edit as a detached dark strand (the 45-degree hair tips did); erase it to the local background with a gradient fill sampled from clean background rows in the same columns.

## Keep the same character

- This skill changes a sheet, not the avatar itself. Avatar changes stay with `avatar_edit` / `moving_avatar`: always generate from the original avatar image and never change the outfit or chest.
- Save the finished sheet as a new file; never overwrite the original sheet.
