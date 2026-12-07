# Person Mask

Make a clean human-shaped mask of the person in an image, plus a cutout.

## Run it

```bash
python3 references/person_mask.py INPUT.png [--out-dir DIR] [--alpha-matting] [--keep-all]
```

Needs `rembg`, `pillow`, `numpy`, `scipy`. The `u2net_human_seg` model
downloads on first run. Outputs, next to the input unless `--out-dir` is set:

- `<stem>_mask.png` — white = person, black = background
- `<stem>_cutout.png` — the person as RGBA on transparency
- `<stem>_preview.png` — translucent red overlay for checking

## Rules that keep the mask clean

- Cleanup fills interior holes and drops small specks, and by default keeps
  only the largest component (the person). Use `--keep-all` only when the
  image genuinely holds more than one person.
- Never blur the alpha and re-level it to "smooth" the edge. That eats thin
  parts — fingers, hair strands, a leg seen through a gap — and the damage
  is invisible at thumbnail size. Always check `_preview.png` at full size.
- A cast shadow touching the legs has nearly the same colour as the wall
  behind it; no segmenter separates them reliably. If the preview shows the
  shadow included, fix that image by hand-tracing the boundary, not by
  re-running with different settings.
- Segmentation alone (u2net, isnet) leaves the gap between the legs partly
  opaque. When a downstream composite needs that gap clean, clear it from
  the cutout explicitly.
