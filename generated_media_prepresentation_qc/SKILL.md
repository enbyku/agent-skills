# Generated Media Pre-Presentation QC

## Respect verbatim and task-specific handling

- Do not apply invariant writing, automatic fixing, or regeneration to a verbatim pass-through production request. Pass the prompt through exactly as given and show the result as-is, without redrawing it on your own initiative.

- Limit your role on a verbatim pass-through request to inspection and a plain note. Note an obvious defect if you see one, and leave any redraw to a new instruction from the user.

- Follow a task-specific skill first where it defines how its results are checked or presented. Use this skill only for the checks that skill does not already define, and never let it override that skill's flow.

## Write the invariants before generating

- List the invariants the result must keep before you generate. Cover identity source, age band, outfit and silhouette, gaze and expression, label text, sequence order, and what must stay identical across a set.

- Name the defining prop or set piece of the source scene as an invariant of its own, with its shape and where it sits in frame. A recreation that drops the one object the scene is built around fails even when face, outfit, and labels all pass.

- Write countable elements as counts to verify, such as hands, openings, or panels, and note the required aspect ratio. Extra copies and a drifted ratio are defects the prompt alone will not catch.

- Separate reference roles before you attach references. Use one source for the face or identity, describe outfit and scene in words when an outfit reference would pull a different face or hair, and name silhouette and affect as identity features rather than decoration.

- State the first frame requirement for video before generating. Name the question, number, contradiction, or action that must already read at the opening frame.

## Inspect the actual output

- Open the actual output at full size before you claim a pass. Do not judge from a preview, a numeric proxy, a prompt echo, or another worker report alone.

- Compare identity beside the source image at a similar scale. Check face, hair, age band, body proportions, outfit, and silhouette as separate items.

- Build a time ordered frame strip for video and read it in order. Check pointing, lighting, movement, panel, and caption order against the intended sequence, and check the opening frame on its own.

- Read every in image label as a viewer would. Reject abstract diagrams whose subject cannot be identified from person specific or scene specific labels inside the image.

- Check the defining prop is present and count the countable elements in the actual output. Presenting a scene without its central object, or with more copies than ordered, makes the user the first checker again.

- Check gaze and expression against the brief itself. Treat drift toward downcast eyes, a soft smile, straining, or blushing as a defect when the brief did not ask for it.

- Lay a multi image set side by side and check unity across the whole set. Reject a prop, garment change, background change, or lighting change that appears in only one image and breaks the shared silhouette or setting.

- Verify the audio track on video when silence or specific speech was ordered. Do not assume the generator obeyed the prompt.

## Fix before presenting

- Fix any failed invariant yourself and recheck the replacement, outside verbatim pass-through requests and any flow a task-specific skill governs. Present only work that passes, or present a failure plainly as a failure with the failed item named.

- Change one variable per retry when the cause is unclear. Keep the seed and the passing invariants fixed while you isolate the defect.

- Sweep sibling surfaces after correcting a label, panel, or shared asset. Check every thumbnail, cover, title card, and still that reuses the same asset or wording, fix the same defect there in the same pass, and verify each surface before presenting any of them.

- Keep the frame strip or side by side comparison you checked. Report what you verified and what remains unverified instead of a bare pass claim.

- Leave the final taste judgment to the user. Do not make the user the first person to catch an obvious identity, age, order, label, gaze, unity, missing prop, or wrong count defect.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Generate a still first and lock identity, outfit, and proportions there before animating. A video rarely exceeds the asset it starts from.

- Extract feature points before recreating a known character in a new medium. Classify each feature as keep, weaken, or translate into real materials, and include silhouette and comic or dramatic affect in the keep list.

- Ask the user when an invariant is ambiguous and the wrong reading would waste a generation run. A short scope question is cheaper than a confident wrong set.
