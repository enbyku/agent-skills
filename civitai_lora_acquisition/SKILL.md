# Civitai LoRA acquisition and license screening

## Screen candidates for the production line

- Start from the production constraint the user named, such as base model, sale use and speed, and keep that filter fixed while you search.

- Search the collection the user named and rank by download count inside that filtered set.

- Keep only candidates whose base model matches the production line, such as SD1.5 when the production line is SD1.5.

- Keep only candidates whose license allows selling generated images, and record the exact allowCommercialUse values you read.

- Exclude candidates tied to a real person when the result may be sold, and say why you excluded them.

## Verify the file before placement

- Present each kept candidate with its model page URL and its direct download URL in the same list, so the user never has to ask for the link twice.

- Download the file without a login when the API download URL allows it, and keep the file under ~/workspace/civitai-loras/ on the VM.

- Verify the downloaded file against the official hash before you hand it over, and report the file name and size you checked.

- State the author strength and trigger words from the model page, and keep them with the file name for the trial.

- Separate the LoRA license from character rights in your report, and flag any candidate where a real person or protected character is involved.

## Place the file and confirm arrival

- Placement branches by machine. win-gpu (current main line): place through the uploader route into its ComfyUI loras folder, then confirm via its LoraLoader / object_info list. yume (Mac, intentionally not started because it is heavy): only when the target needs yume, tell the user the exact Mac placement path, such as ~/yume-stories/comfyui/models/loras/, note that the user places it there, and check the yume LoraLoader list once yume is running. Do not treat yume being unreachable as an incident.

- Report which files have arrived on the target machine and which are still missing.

- Do not claim a file is placed until the loader list shows it, and name the missing files plainly.

## Run a one variable trial

- Change exactly one variable per trial, such as the new LoRA at its author strength with its trigger only, and keep model, sampler, steps, cfg, resolution and seed fixed while you decide direction.

- Judge the trial enlarged and at full size, and report what changed and what did not change, including any side effect you can see.

- Leave the next one variable question open when the effect is absent, such as strength, trigger or pipeline suppression, instead of guessing a cause.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [Civitai](https://civitai.com/) for model pages, license fields, download counts and API download URLs. Carry the model id and file id into `browser.browse` or a direct API read, and verify base model, allowCommercialUse and hash there.

- [Civitai.red](https://civitai.red/) for the JAPAN collection search the user named. Carry the same filters into the search, and verify the result on the Civitai model page before you download.

## Alternatives for better results

- Compare a checkpoint candidate on body line only when the user asks for a body fix, and judge face excluded, so a face you already decided stays fixed.

- Ask the user to place a file on the Mac when the VM cannot write that folder, and confirm arrival through the loader list instead of assuming placement.
