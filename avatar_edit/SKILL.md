# Avatar Edit

Change an avatar or character's hair colour or accessories without changing the face.

## Start from the original image

- Use `avatar.get` to read the current avatar and record its image_path and visual description before you change anything.

- Pass the original image as `reference_image` to `avatar.create` when you want a new look that keeps the face, outfit and chest exactly as they are.

- Pass the same original image as `reference_images` to `avatar.edit` when you only want a small change to the current avatar.

- Never start from a regenerated image, a screenshot, or a description alone. The original image is the only source of truth for the face.

## Change only what the user asked for

- Change only the one detail the user named in their own words: hair colour, hair style or length, or an accessory such as a collar, earrings, glasses, a hat, or a hairpin.

- Keep everything else exactly as in the original image: the face, the expression, the eyes, the skin, the outfit, the pose, the background, and the chest.

- Do not add, remove, or restyle anything the user did not ask for, and do not "improve" the face, the outfit, or the lighting while you are at it.

## Check the preview against the original

- Read each preview with `muse.read` before you describe it and compare it side by side with the original image: face, hair, accessory, outfit, and chest.

- Treat any drift as a failure and remake the candidate from the original image: a different face, a different eye shape, a white shirt covering the chest, or a bralette changed to a harness.

- If the first candidate drifts, do not patch it with another edit on top of the drifted image. Go back to the original image and generate again.

## Keep the same character with exact crops

- When the same character has to appear again, build a reference sheet from exact crops of the original image with Python and PIL instead of regenerating the face with AI.

- Crop the full body, the face close up, the hair detail, and the accessory detail from the original image and paste them on a white sheet with labels.

- Leave expressions out of the exact crop sheet because new AI faces drift from the original face.

## Activate and confirm

- Wait for the user to pick one candidate and call `avatar.set` with that candidate_id.

- Call `avatar.get` again and confirm the image_path matches the candidate you set.

- Present the chosen version with its image path and ask the user to check it enlarged.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
