#!/usr/bin/env python3
"""Clean person mask / cutout / greenback CLI.

Segments the subject in an image with rembg and writes:
  <stem>_mask.png     white = subject, black = background (silhouette)
  <stem>_cutout.png   subject as RGBA, soft alpha kept (transparent bg)
  <stem>_preview.png  translucent red overlay for checking
  <stem>_greenback.png  subject over pure green #00FF00 (--greenback)

Model choice matters (learned 2026-12-24, 元気 振舞 base, 1280x1920):
  isnet-general-use (default) + alpha matting keeps held props — a red
  microphone survived — and gives soft hair edges. u2net_human_seg is
  person-only: the same microphone was deleted entirely. Use
  --model u2net_human_seg only when props must go and only the body
  shape is wanted.

Cleanup is deliberately conservative: the silhouette mask fills interior
holes and drops small specks, keeping the largest component. The cutout
keeps the soft alpha as-is (no blur-and-relevel: that eats fingers and
hair strands) and only zeroes alpha far from the kept component.
Enclosed gaps (arm/torso, waist/arm, between legs) can still hold
residual background patches; clear those explicitly with --clear-gap
(see SKILL.md) and verify with the preview at full size.

Usage:
  person_mask.py INPUT [--out-dir DIR] [--model MODEL] [--greenback]
                 [--no-alpha-matting] [--keep-all]
                 [--clear-gap X0,Y0,X1,Y1:RULE ...]
  RULE is greyblue | dark | lightdesat.

Requires: rembg, pillow, numpy, scipy. Models (~170 MB each) download
on first run.
"""
import argparse
from pathlib import Path

import numpy as np
from PIL import Image
from rembg import new_session, remove

GAP_RULES = ("greyblue", "dark", "lightdesat")


def clean_mask(mask: np.ndarray, keep_all: bool) -> np.ndarray:
    """Silhouette: fill interior holes; drop specks; keep the person."""
    from scipy import ndimage

    m = ndimage.binary_fill_holes(mask > 128)
    if not keep_all:
        lab, n = ndimage.label(m)
        if n > 1:
            sizes = ndimage.sum(m, lab, range(1, n + 1))
            m = lab == (int(np.argmax(sizes)) + 1)
    lab, n = ndimage.label(m)
    if n > 1:
        sizes = ndimage.sum(m, lab, range(1, n + 1))
        floor = max(16, int(0.0002 * m.size))
        small = [i + 1 for i, s in enumerate(sizes) if s < floor]
        if small:
            m[np.isin(lab, small)] = False
    return (m * 255).astype(np.uint8)


def clean_alpha(alpha: np.ndarray, keep_all: bool) -> np.ndarray:
    """Soft alpha, untouched near the subject; zero far-away specks."""
    from scipy import ndimage

    core = alpha > 128
    lab, n = ndimage.label(core)
    if n <= 1:
        return alpha
    sizes = ndimage.sum(core, lab, range(1, n + 1))
    if keep_all:
        floor = max(16, int(0.0002 * alpha.size))
        keep = np.isin(lab, [i + 1 for i, s in enumerate(sizes)
                             if s >= floor])
    else:
        keep = lab == (int(np.argmax(sizes)) + 1)
    # keep soft fringe (hair wisps) within a few px of the kept core
    near = ndimage.binary_dilation(keep, iterations=5)
    out = alpha.copy()
    out[~near] = 0
    return out


def gap_condition(src: np.ndarray, rule: str) -> np.ndarray:
    """Background-like colours inside an enclosed gap, vs skin/cloth.

    greyblue:   boat/sky grey-blue (B >= R-15); skin has R >> B.
    dark:       dark boat/post (max < 85); cloth and skin are bright.
    lightdesat: pale wood strip (R-B < 36 and R > 110); leg shadow is
                darker and more saturated.
    """
    r, g, b = (src[:, :, i].astype(int) for i in range(3))
    if rule == "greyblue":
        return b >= r - 15
    if rule == "dark":
        return src.max(axis=2) < 85
    if rule == "lightdesat":
        return ((r - b) < 36) & (r > 110)
    raise ValueError(f"unknown gap rule: {rule}")


def clear_gaps(alpha: np.ndarray, src: np.ndarray,
               specs: list[str]) -> np.ndarray:
    """Clear residual background in tight boxes: X0,Y0,X1,Y1:RULE.

    Colour condition inside a tight box only — never flood-fill from a
    guessed seed point: a seed that lands on skin eats a rectangle of
    arm/leg before the mistake is visible (2026-12-24). Probe the patch
    pixel colours first, then pick the rule that separates them.
    """
    out = alpha.copy()
    for spec in specs:
        box, _, rule = spec.rpartition(":")
        x0, y0, x1, y1 = (int(v) for v in box.split(","))
        cond = gap_condition(src, rule)
        sub = np.zeros_like(out, dtype=bool)
        sub[y0:y1, x0:x1] = cond[y0:y1, x0:x1]
        cleared = int((sub & (out > 0)).sum())
        out[sub] = 0
        # soft fringe slivers left in the box go too; solid subject stays
        fringe = out[y0:y1, x0:x1]
        fringe[(fringe > 0) & (fringe < 200)] = 0
        print(f"clear-gap {spec}: cleared {cleared}")
    return out


def main():
    ap = argparse.ArgumentParser(description="Clean person mask/cutout")
    ap.add_argument("input")
    ap.add_argument("--out-dir", default=None)
    ap.add_argument("--model", default="isnet-general-use",
                    choices=["isnet-general-use", "u2net_human_seg"],
                    help="isnet keeps held props (default); "
                         "u2net_human_seg is person-only, drops props")
    ap.add_argument("--greenback", action="store_true",
                    help="also write <stem>_greenback.png over #00FF00")
    ap.add_argument("--alpha-matting", action="store_true",
                    help="(default on; kept for compatibility)")
    ap.add_argument("--no-alpha-matting", action="store_true",
                    help="skip alpha matting (faster, harder edges)")
    ap.add_argument("--keep-all", action="store_true",
                    help="keep every detected region, not only the largest")
    ap.add_argument("--clear-gap", action="append", default=[],
                    metavar="X0,Y0,X1,Y1:RULE",
                    help=f"clear residual background in a tight box; "
                         f"RULE one of {', '.join(GAP_RULES)}; repeatable")
    args = ap.parse_args()

    src_path = Path(args.input)
    src = Image.open(src_path).convert("RGB")
    session = new_session(args.model)
    cut = remove(src, session=session,
                 alpha_matting=not args.no_alpha_matting,
                 alpha_matting_foreground_threshold=240,
                 alpha_matting_background_threshold=10,
                 alpha_matting_erode_size=10)
    alpha = clean_alpha(np.array(cut)[:, :, 3], args.keep_all)
    if args.clear_gap:
        alpha = clear_gaps(alpha, np.array(src), args.clear_gap)
    mask = clean_mask(alpha, args.keep_all)

    out_dir = Path(args.out_dir) if args.out_dir else src_path.parent
    out_dir.mkdir(parents=True, exist_ok=True)
    stem = src_path.stem
    alpha_img = Image.fromarray(alpha, "L")

    Image.fromarray(mask, "L").save(out_dir / f"{stem}_mask.png")
    print(f"mask:    {out_dir / (stem + '_mask.png')}")

    cut = src.convert("RGBA")
    cut.putalpha(alpha_img)
    cut.save(out_dir / f"{stem}_cutout.png")
    print(f"cutout:  {out_dir / (stem + '_cutout.png')}")

    if args.greenback:
        green = Image.new("RGB", src.size, (0, 255, 0))
        green.paste(src, mask=alpha_img)  # subject pixels unchanged
        green.save(out_dir / f"{stem}_greenback.png")
        print(f"greenback: {out_dir / (stem + '_greenback.png')}")

    prev = src.convert("RGBA")
    red = Image.new("RGBA", src.size, (255, 40, 40, 110))
    prev = Image.composite(red, prev,
                           Image.fromarray((alpha // 3).astype(np.uint8)))
    prev.convert("RGB").save(out_dir / f"{stem}_preview.png")
    print(f"preview: {out_dir / (stem + '_preview.png')}")


if __name__ == "__main__":
    main()
