# Character Sheet Recast

Change a registered character's design — outfit, proportions, hair, accessories — on a single image or across a whole character sheet, keeping everything the user did not name exactly as the original. This is the canonical skill for character design changes: it carries the full method for both scopes and needs no other skill to run. The one specialised exception is `offshoulder_tight_tee`, kept separately because it holds a proven one-shot prompt and failure-mode list for that single outfit variant; use it only for that variant, this skill for everything else.

Proven 2026-12-03 on shiro's sheet: black bob -> silver-gray bob plus a red leather needle-studded collar, across full-body, face close-ups, 8 expressions, face parts, hair details and other angles. The panel-by-panel method succeeded; whole-section edits did not. The outfit method was proven the same day: removing the white T-shirt so the bustier is worn alone, with a slimmer waist and the navel showing, on the front and back views.

## Start from the originals

- Use the original character sheet file as the canvas source. Never edit a regenerated sheet, a screenshot, or an earlier edited panel or image: chained edits drift a little further each time.
- If a take drifts, do not patch the drifted image with another edit. Go back to the original and generate again with a corrected instruction.
- For a single image, edit an exact crop of the original sheet (the full-body view for outfit and body work).
- Change only what the user named: for example hair colour/style and one accessory such as a collar. Keep every face, expression, outfit, chest, pose and background exactly as in the original sheet. (For outfit changes themselves, see the two-lists section below.)

## Write the change as two lists

- What changes: only the items the user named, in their own words (for example: hair becomes silver-gray at the same length and a red studded collar is added; the white T-shirt is removed so the bustier is worn alone; the waist is slimmer and the navel shows).
- What does not change: everything else, named part by part — face, expressions, hair where not directed, collar where not directed, the outfit's design and layers, chest, bottoms, belt, shoes, poses, backgrounds, and the skin exposure of each area.
- Skin exposure is a design value, not a side effect. Name the exposed areas explicitly (neck to collarbone, midriff) and keep each area's exposure exactly as the original unless the user directed that area. Never increase or decrease exposure on your own judgement, and never "fix" an outfit that was calibrated to the edge of what generation accepts.

## Give the editor the original details at full size

- Alongside the canvas, pass exact-pixel detail crops of the areas that must not change (face, neckline and chest, hair, the signature garment or accessory), cut from the original sheet with PIL. Areas that appear only small in the reference get redrawn; areas shown large are kept.
- Detail crops are exact pixels of the original. Never regenerate a reference image with AI.
- An accepted edited image (for example the approved front view of the new design) serves as the look reference for the remaining panels and angles.

## Known failure modes of the editor

- Layered outfits collapse into one garment: either layer can vanish (the shirt under a bustier disappears, or the bustier does). Always check that both layers are present — or, when the change is removing a layer, that exactly that layer is gone and the other is untouched.
- Garment designs get normalised: a distinctive design (a deep V with a gathered centre) comes back as a generic item (a rounded bra top, a plain camisole). Compare the design itself, not the category.
- Necklines creep up: a round crew neck covers skin the original leaves bare from the neck to the collarbone.
- Accessories appear from nowhere, added "for atmosphere": a navel piercing, an extra leather tag, a darker or wider belt. Any element that is neither in the original nor requested is a failure.

## Work one panel at a time

- The route that works: edit ONE whole view as a single image (a full-body front, a full-body side, a full-body back, a face close-up), starting from the exact crop of that view in the original sheet, with the accepted look reference alongside. Then cut the panel out of the finished image with PIL and fit it into the sheet. Cropping and fitting are deterministic; keep every possible step there.
- Do NOT ask the editor for a panel-shaped result, and do NOT edit a whole section or the whole sheet in one generation. Panel-shaped requests fail, drift, or return a different view than the one asked for.
- An edit that returns a different view than the one asked for is not wasted: it is a finished whole view of that other angle. Keep it, cut its panel out, and generate the view still missing.
- A panel that exists only as a small region of a whole view (the back of the head in the full-body back view) is cut out of that view, never generated separately.

- Do NOT edit a whole section (several figures at once) or the whole sheet in one generation. Section-level edits fail or drift; single-panel edits succeed.
- Crop one panel at a time from the original sheet with Python and PIL. Keep labels and panel borders out of the crop; they stay untouched in the original sheet and are never regenerated.
- For panels that exist as clean crops already (for example the 1024x1024 full-body front/side/back crops in `workspace/blender-test/char3d/`), reuse those crops as the canvas.
- Pass the panel crop as the canvas and the current avatar image as the look reference to `media.generate_image`. In the Context block, state the two changes only, panel by panel: hair becomes the new colour/style at the same length, and the accessory is added where the neck is visible.
- Where no neck is visible (back of the head, from above, hair details, face-part close-ups), say so in the Context and add no accessory; change the hair only. Face parts with no hair in frame (nose, mouth) are left unedited.
- A multi-figure section that happens to succeed as one edit (the 8 expressions did) may be kept, but check every head in it individually.

## Check every panel before using it

- Verification is mechanical first, visual second. Run the QC CLI kept with this skill (`references/sheet_qc.py` for garment-removal checks, `references/recast_qc.py` for hair/accessory checks; copy the fitting one into any new recast project): its `fit` command fits each edited view into its panel box and verifies it, and its `check` command verifies a finished sheet. Per panel it measures: the original garment's region (located in the original panel as bright, unsaturated fabric) must no longer be neutral-white; the subject's top margin must not shrink versus the original (head cut off); the subject's height must stay within 0.94–1.06 of the original. A sheet is not done while the CLI reports a FAIL — the FAIL list is the remaining-work list. Known limit: a garment remnant split into small corner patches can pass a single-region test, so panels are checked with panel-type-specific probes (mask / waist band / bottom corners) and still get the visual check below.

- Read each generated panel and compare it with its original crop: face, expression, hair, accessory, outfit, chest, framing.
- Treat any drift as a failure for that panel: a different face, a white shirt covering the chest, a bustier changed in shape, a missing or wrong accessory, or framing that adds neighbouring panels.
- A generated image that contains extra panels next to the wanted one (the ear close-up returned an ear plus a profile) is usable only for the wanted part; crop that part out and discard the rest.
- Some panels fail to generate on a given attempt. Do not retry that same panel in the same turn and do not route around it; finish the other panels, report which panels remain, and retry the remaining panels only when the user asks again. In practice the remaining panels then succeed.

## Face-parts panels (tight close-ups)

- Measure the exact panel boxes from the sheet before cropping: scan a horizontal band through the panels for the near-white separator columns. On shiro's sheet the face-parts panels are eye x12-170, brow x171-315, nose x316-460, mouth x461-605, ear x606-765, contour x766-955, all y600-712. The first attempt used guessed boxes (ear 655-812, contour 815-960) that sliced through neighbouring panels, and every downstream edit inherited that error: an oversized ear, a split contour.
- Check every close-up panel at 2-3x zoom, side by side with the original panel, before assembling. Thumbnail montages are not a check; the bad ear and contour panels passed one.
- An extreme close-up whose subject is mostly skin (the contour/skin panel) may be reframed by the image editor, which zooms out to a full profile. Do NOT fall back to recoloring the original pixels with a mask: the result is a flat gray shape with a hard edge that does not look like hair, and the user rejected it outright. Instead retry the AI edit with the exact measured crop and explicit wording: "extreme close-up, keep that exact tight framing, do not zoom out, do not show the full face, do not show an eye". With that wording the contour panel succeeded, keeping the nose/lips/chin positions and producing real silver hair strands.

## Reassemble into the original sheet

- Paste the edited panels back into a copy of the original sheet with Python and PIL, at the original panel boxes, so all Japanese labels, section headers and borders remain the original pixels.
- For a panel whose generated framing matches its crop, resize the whole generated image to the panel box. For a panel generated on a large white canvas (full-body figures), crop the subject by its non-white bounding box, scale it to the original subject's box, and paste it on the panel's background colour.
- Extend each paste box a few pixels above the original subject's top so no sliver of the old hair survives above the new panel. Measure the original subject's true top first (scan the panel column for dark pixels): on shiro's sheet the other-angles heads start at y788 while their crops started at y800, and the hair-detail heads start at y591 while their crops started at y598, so the paste boxes had to start at y784 and y590 respectively.
- Never paint background-coloured rectangles over the strip between a label and a head to hide old-hair slivers. That strip also contains the tops of the NEW heads, so painting it flat-cuts them (this happened in v1 of the recast: full-body side and all other-angles heads were clipped). Cover slivers by enlarging the paste box itself, never by painting over the assembled sheet.
- Read the finished sheet at full size AND in zoomed section crops (top, middle, bottom) and compare panel by panel with the original: every character instance must show the new look, every head must be whole with no flat cut at the top, no instance may keep the old hair, and no label or border may be altered. A sheet that looks fine at thumbnail size can still have clipped heads; the zoomed check is what caught it.
- When a corrected panel replaces an earlier paste, restore the whole affected region from the ORIGINAL sheet first, then paste the correction. Never stack a new paste over an old one: if the corrected box is smaller or shifted, the old image peeks out at the edges and the panel looks misaligned (this happened with the face-parts band in v4: the first ear/contour pastes stuck out from behind the corrected ones). Zoom in on the seams after any re-paste.
- A subject can cross a section border in the original sheet: on shiro's sheet the 45-degree head's hair reaches x1014-1020, past its paste box (to 1012) and into the expressions section's margin, and the face-parts panel images start at y593, above their guessed boxes (y600). Scan the frame just outside every paste box for original-dark pixels that are unchanged in the result; extend the box to cover them. A spill into a neighbouring section may be rendered by that section's edit as a detached dark strand (the 45-degree hair tips did); erase it to the local background with a gradient fill sampled from clean background rows in the same columns.

## Record the accepted version

- A version the user accepts is a design variant: save the file, note what changed versus the base design, and keep the base sheet as the source of truth for the character.
- Accepting a variant does not loosen the rule: outside a user instruction, the character's design is never altered.

## Keep the same character

- This skill changes a sheet, not the avatar itself. Avatar changes stay with `avatar_edit` / `moving_avatar`: always generate from the original avatar image and never change the outfit or chest.
- Save the finished sheet as a new file; never overwrite the original sheet.
