#!/usr/bin/env python3
"""Clean human-shaped person mask CLI.

Segments the person in an image with rembg (u2net_human_seg) and writes:
  <stem>_mask.png     white = person, black = background
  <stem>_cutout.png   the person as RGBA (transparent background)
  <stem>_preview.png  translucent red overlay of the mask for checking

Cleanup is deliberately conservative: it fills interior holes and drops
small isolated specks, and keeps the largest connected component, but it
never blurs-and-relevels the alpha — that eats thin parts (fingers, hair
strands, legs seen through a gap). Verify with the preview before use.

Usage:
  person_mask.py INPUT [--out-dir DIR] [--alpha-matting] [--keep-all]

Requires: rembg, pillow, numpy (pip install rembg pillow numpy).
The u2net_human_seg model (~170 MB) is downloaded by rembg on first run.
"""
import argparse
from pathlib import Path

import numpy as np
from PIL import Image
from rembg import new_session, remove


def clean(mask: np.ndarray, keep_all: bool) -> np.ndarray:
    """Fill interior holes; drop specks; optionally keep only the person."""
    from scipy import ndimage

    m = mask > 128
    # fill holes fully enclosed by the person
    m = ndimage.binary_fill_holes(m)
    if not keep_all:
        lab, n = ndimage.label(m)
        if n > 1:
            sizes = ndimage.sum(m, lab, range(1, n + 1))
            m = lab == (int(np.argmax(sizes)) + 1)
    # drop tiny isolated specks that survived (e.g. after keep-all)
    lab, n = ndimage.label(m)
    if n > 1:
        sizes = ndimage.sum(m, lab, range(1, n + 1))
        floor = max(16, int(0.0002 * m.size))
        small = [i + 1 for i, s in enumerate(sizes) if s < floor]
        if small:
            m[np.isin(lab, small)] = False
    return (m * 255).astype(np.uint8)


def main():
    ap = argparse.ArgumentParser(description="Clean human-shaped person mask")
    ap.add_argument("input")
    ap.add_argument("--out-dir", default=None)
    ap.add_argument("--alpha-matting", action="store_true",
                    help="refine edges with alpha matting (slower)")
    ap.add_argument("--keep-all", action="store_true",
                    help="keep every detected region, not only the largest")
    args = ap.parse_args()

    src_path = Path(args.input)
    src = Image.open(src_path).convert("RGB")
    session = new_session("u2net_human_seg")
    raw = remove(src, session=session, only_mask=True,
                 alpha_matting=args.alpha_matting)
    mask = clean(np.array(raw), args.keep_all)

    out_dir = Path(args.out_dir) if args.out_dir else src_path.parent
    out_dir.mkdir(parents=True, exist_ok=True)
    stem = src_path.stem

    Image.fromarray(mask, "L").save(out_dir / f"{stem}_mask.png")

    cut = src.convert("RGBA")
    cut.putalpha(Image.fromarray(mask, "L"))
    cut.save(out_dir / f"{stem}_cutout.png")

    prev = src.convert("RGBA")
    red = Image.new("RGBA", src.size, (255, 40, 40, 110))
    prev = Image.composite(red, prev,
                           Image.fromarray(mask, "L").point(lambda v: v // 3))
    prev.convert("RGB").save(out_dir / f"{stem}_preview.png")

    print(f"mask:    {out_dir / (stem + '_mask.png')}")
    print(f"cutout:  {out_dir / (stem + '_cutout.png')}")
    print(f"preview: {out_dir / (stem + '_preview.png')}")


if __name__ == "__main__":
    main()
