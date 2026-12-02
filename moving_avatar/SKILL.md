# Moving Avatar

## Start from the original image

- Use `avatar.get` to read the current avatar and record its image_path and visual description before you change anything.

- Pass the original image as `reference_image` to `avatar.create` when you want a new look that keeps the outfit and chest exactly as they are.

- Pass the same original image as `reference_images` to `avatar.edit` when you only want a small change to the current avatar.

## Change only what the user asked for

- Change only hair, collar, colour or the one detail the user named in their own words.

- Keep the outfit, pose, background and chest exactly as in the original image.

- Read each preview with `muse.read` before you describe it and compare the chest and outfit with the original image.

- Treat a white shirt covering the chest or a bralette changed to a harness as a failure and remake the candidate from the original image.

## Keep the same character with exact crops

- Build a character sheet from exact crops of the original avatar with Python and PIL instead of regenerating the face with AI.

- Crop the full body, the face close up, the hair detail and the collar detail from the original image and paste them on a white sheet with labels.

- Leave expressions out of the exact crop sheet because new AI faces drift from the original face.

- Reuse the same cropped face and hair for video work by passing the original image as the image reference to `media.generate_video` and by reading the video_variants from `avatar.get`.

- Treat video as harder than a still sheet because motion needs a new generation step and the face can drift again, so check each video frame against the original face before you present it.

## Activate and confirm the moving version

- Wait for the user to pick one candidate and call `avatar.set` with that candidate_id.

- Call `avatar.get` again and confirm the image_path matches the candidate you set.

- Read the video_variants from `avatar.get` and confirm video_available is true before you say the moving version is ready.

- Present the moving version with its image and video paths and ask the user to check it enlarged.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
