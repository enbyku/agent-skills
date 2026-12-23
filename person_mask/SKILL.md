# Person Mask

Make a clean human-shaped mask of the person in an image, plus a cutout
and, when asked, a greenback （グリーンバック／抜き色） version. The
subject's own pixels are never regenerated or repainted — only the
background is replaced, so identity, face and outfit stay exact.

## Run it

```bash
python3 references/person_mask.py INPUT.png [--out-dir DIR] [--greenback]
    [--model isnet-general-use|u2net_human_seg] [--keep-all]
    [--clear-gap X0,Y0,X1,Y1:RULE ...]
```

Needs `rembg`, `pillow`, `numpy`, `scipy`. Models download on first run.
Outputs, next to the input unless `--out-dir` is set:

- `<stem>_mask.png` — white = subject, black = background (silhouette)
- `<stem>_cutout.png` — subject as RGBA, soft alpha kept
- `<stem>_preview.png` — translucent red overlay for checking
- `<stem>_greenback.png` — subject over pure green `#00FF00`
  (only with `--greenback`)

## Model choice: props decide

- Default `isnet-general-use` + alpha matting. It keeps held props and
  gives soft hair edges. Verified 2026-12-24 on the 元気 振舞 base
  (1280×1920): the red microphone, fingers and hair wisps survived.
- `u2net_human_seg` is person-only. On that same base it deleted the
  microphone entirely, leaving only the hand. Use it only when props
  must go and only the body shape is wanted.

## Rules that keep the mask clean

- Cleanup fills interior holes in the silhouette mask and drops small
  specks, and by default keeps only the largest component (the person).
  Use `--keep-all` only when the image genuinely holds more than one
  person. The cutout keeps its soft alpha; only alpha far from the kept
  component is zeroed.
- Never blur the alpha and re-level it to "smooth" the edge. That eats
  thin parts — fingers, hair strands, a leg seen through a gap — and
  the damage is invisible at thumbnail size. Always check
  `_preview.png` (and the greenback) at full size.
- Enclosed gaps keep residual background patches: between arm and
  torso, waist and arm, and between the legs. Segmentation alone
  leaves all three partly opaque. Clear each patch explicitly with
  `--clear-gap` in a tight box, choosing the colour rule that
  separates patch from skin/cloth:
  - `greyblue` — boat/sky grey-blue (`B >= R-15`); skin has `R >> B`.
  - `dark` — dark boat/post (`max < 85`); cloth and skin are bright.
  - `lightdesat` — pale wood strip (`R-B < 36 and R > 110`); leg
    shadow is darker and more saturated.
  Probe the patch pixel colours first, then pick the rule. Never
  flood-fill from a guessed seed point: a seed that lands on skin eats
  a rectangle of arm/leg before the mistake is visible (2026-12-24).
  Worked example (元気 振舞 base): `--clear-gap 330,790,356,920:greyblue
  --clear-gap 825,1120,886,1240:dark
  --clear-gap 604,1670,631,1920:lightdesat`.
- A cast shadow touching the legs has nearly the same colour as the
  wall behind it; no segmenter separates them reliably. If the preview
  shows the shadow included, fix that image by hand-tracing the
  boundary, not by re-running with different settings.
