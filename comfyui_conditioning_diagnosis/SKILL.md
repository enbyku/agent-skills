# ComfyUI conditioning diagnosis for skin state changes

## Recognize a conditioning shape failure

- Treat a grey, olive or filmed patch that follows the masked region as a conditioning suspect when it survives changes to denoise, cfg, prompt weights, negative prompt, seed, LoRA strength and scheduler.

- Stop adding variable axes after a few such invariant failures and name the conditioning path in use, such as BrushNet, inpaint model conditioning or plain img2img.

- Check any diagnosis against the workflow actually submitted before acting on it, because a wrong node name sends the next trials down a dead line.

- Keep the checkpoint, sampler, steps, resolution and seed fixed while you test the conditioning change, so the comparison isolates one variable.

## Change the conditioning before the wording

- Remove BrushNet and generate the whole affected crop as img2img when masked generation keeps filming the skin, then protect the decided areas only through the merge alpha.

- Try inpaint model conditioning in place of BrushNet when the mask must stay inside the generation, and compare it against the previous result at the same seed.

- Start near denoise 0.5 for a whole crop colour change and near denoise 0.2 for a sheen pass over already correct colour, then adjust from what the eye sees. These are starting points observed on one SD1.5 line, not universal values.

- Lower denoise first when a sheen pass whitens the skin or blotches the face, because excess repaint draws discoloration instead of sheen on already coloured skin.

- Split face and body into separate steps when one pass cannot hold both, protecting the decided face pixels in the body step and touching face skin only in the sheen step.

## Prepare the canvas pixels

- Erase unwanted strap or garment pixels from the canvas itself by interpolating the surrounding skin before generating without BrushNet, because canvas pixels drive img2img and a negative prompt cannot remove them.

- Verify that each step reads the current output of the previous step before submitting, since a stale input silently reintroduces the old state.

- Expect a large inpainting fill to dull the surrounding skin, and plan one gentle colour correction pass or a split mask rather than repeating the same fill.

- Restore the decided face after any pass that redraws it, and show the restored result beside the base so the user can judge what changed.

## Verify and record the method

- Judge the result enlarged and at full size by eye, checking colour coherence across the mask boundary, the face, and any strap or garment remnants.

- Record the exact recipe that passed, including crop, canvas preparation, conditioning path, denoise, seed and merge method, so the next state change starts from the proven form.

- Qualify the record with the model line it was proven on, and retest the conditioning choice when the checkpoint family changes.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Finish a reusable asset or diff on the local side before queueing generation when the state can be composited, so GPU time goes only to what generation must decide.

- Use the mask finishing skill when the mask itself is the problem, and this skill when a good mask still produces filmed or incoherent colour.
