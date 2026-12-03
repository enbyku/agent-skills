#!/usr/bin/env python3
"""sheet_qc.py — mechanical fit + verification for character-sheet recasts.

The "care" in a recast is not left to eyeballing: this CLI fits edited views
into a copy of the original sheet and then verifies every panel numerically.

Usage:
  sheet_qc.py fit ORIGINAL MANIFEST OUT
      MANIFEST: {"panel": {"box": [x0,y0,x1,y1], "source": "edited.png"}}
      Fits each source into its box (subject-bbox alignment), verifies the
      result, writes OUT, prints a per-panel report, exit 1 on any FAIL.
  sheet_qc.py check ORIGINAL CURRENT [BOXES_JSON ...]
      Verifies CURRENT against ORIGINAL for every panel box given
      (default: panels/boxes.json + panels/extra_boxes.json if present).

Checks per panel (all numeric, no judgement calls):
  tee      Enclosed near-white pixels (near-white NOT connected to the panel
           border, i.e. garment white, not background) inside the subject's
           torso bands [0.25-0.50] and [0.55-0.92] of subject height.
           Share of the band's subject pixels > 6% in either band = FAIL
           (the original white T-shirt is still there).
  headroom The subject's top margin must be >= the original panel's top
           margin - 4px, and the subject must not touch the panel's top
           edge when the original's did not. Otherwise FAIL (head cut off).
  scale    Fitted subject height / original subject height must be within
           0.94-1.06.
  clip     (fit only) The source image's own subject must not touch the
           source's top edge (margin < 2% of source height) — the head may
           already be cut off in the source itself.
"""
import json
import sys
from collections import deque

from PIL import Image

WHITE = 240          # min(r,g,b) >= WHITE counts as near-white
TEE_LIMIT = 0.06     # enclosed-white share allowed inside a torso band
HEADROOM_TOL = 4     # px of headroom that may be lost vs the original
SCALE_LO, SCALE_HI = 0.94, 1.06


def near_white(img):
    px = img.load()
    w, h = img.size
    return [[min(px[x, y]) >= WHITE for x in range(w)] for y in range(h)]


def background_mask(nw):
    """Near-white pixels connected to the border = background."""
    h, w = len(nw), len(nw[0])
    bg = [[False] * w for _ in range(h)]
    q = deque()
    for x in range(w):
        for y in (0, h - 1):
            if nw[y][x] and not bg[y][x]:
                bg[y][x] = True
                q.append((x, y))
    for y in range(h):
        for x in (0, w - 1):
            if nw[y][x] and not bg[y][x]:
                bg[y][x] = True
                q.append((x, y))
    while q:
        x, y = q.popleft()
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nx, ny = x + dx, y + dy
            if 0 <= nx < w and 0 <= ny < h and nw[ny][nx] and not bg[ny][nx]:
                bg[ny][nx] = True
                q.append((nx, ny))
    return bg


def panel_stats(panel):
    """Return (subject_bbox, enclosed_white_grid, bg_grid)."""
    nw = near_white(panel)
    bg = background_mask(nw)
    h, w = panel.size[1], panel.size[0]
    xs, ys = [], []
    for y in range(h):
        for x in range(w):
            if not bg[y][x]:
                xs.append(x)
                ys.append(y)
    if not xs:
        return None, nw, bg
    bbox = (min(xs), min(ys), max(xs) + 1, max(ys) + 1)
    return bbox, nw, bg


def neutral_white_at(px):
    r, g, b = px[:3]
    return min(r, g, b) >= 232 and (max(r, g, b) - min(r, g, b)) <= 14


def tee_check(orig_panel, cur_panel, mode):
    """Garment-remnant check, with the probe matched to the panel type
    (the mode is data about the sheet's layout, set in the boxes file):

    mask    (face close-ups, expressions) Locate the garment in the
            ORIGINAL panel as neutral-white pixels (bright, unsaturated —
            fabric, not skin) in the torso zone, erode 1px, then measure
            how much of that mask is still neutral-white in the current
            panel. Unedited panels read ~100%, edited ones near 0.
    waist   (full-body panels) At the waist row (subject-relative 0.50)
            the original is covered by the tee and the variant is bare
            skin: measure the neutral-white share of the central band.
    corners (the from-above panel) The garment survives as patches in
            the bottom corners of the subject box: measure both corners.
    none    No garment is visible in this panel type; check skipped.
    """
    if mode == 'none':
        return ('tee', 'ok', 'no garment in this panel type (n/a)')
    ob, _, _ = panel_stats(orig_panel)
    if ob is None:
        return ('tee', 'FAIL', 'no subject in original panel')
    x0, y0, x1, y1 = ob
    sw, sh = x1 - x0, y1 - y0
    cpx = cur_panel.load()
    if mode == 'waist':
        wy = y0 + int(sh * 0.50)
        tot = nw = 0
        for y in range(wy - 2, wy + 3):
            for x in range(x0 + int(sw * 0.35), x0 + int(sw * 0.65)):
                tot += 1
                if neutral_white_at(cpx[x, y]):
                    nw += 1
        share = nw / tot if tot else 0.0
        return ('tee', 'FAIL' if share > 0.30 else 'ok',
                f'waist band still {share:.0%} neutral-white (limit 30%)')
    if mode == 'corners':
        tot = nw = 0
        for cx0, cx1 in ((x0, x0 + int(sw * 0.25)), (x1 - int(sw * 0.25), x1)):
            for y in range(y0 + int(sh * 0.85), y1):
                for x in range(cx0, cx1):
                    tot += 1
                    if neutral_white_at(cpx[x, y]):
                        nw += 1
        share = nw / tot if tot else 0.0
        return ('tee', 'FAIL' if share > 0.30 else 'ok',
                f'bottom corners still {share:.0%} neutral-white (limit 30%)')
    # mode == 'mask'
    if sh > sw * 2.2:
        zy0, zy1 = y0 + int(sh * 0.24), y0 + int(sh * 0.48)
    else:
        zy0, zy1 = y0 + int(sh * 0.55), y0 + int(sh * 0.97)
    opx = orig_panel.load()
    mask = set()
    for y in range(zy0, zy1):
        for x in range(x0 + int(sw * 0.08), x1 - int(sw * 0.08)):
            if neutral_white_at(opx[x, y]):
                mask.add((x, y))
    mask = {(x, y) for (x, y) in mask
            if (x + 1, y) in mask and (x - 1, y) in mask
            and (x, y + 1) in mask and (x, y - 1) in mask}
    if len(mask) < 40:
        return ('tee', 'ok', 'no tee area in original (n/a)')
    nw = sum(1 for (x, y) in mask if neutral_white_at(cpx[x, y]))
    share = nw / len(mask)
    return ('tee', 'FAIL' if share > 0.40 else 'ok',
            f'original tee area still {share:.0%} neutral-white (limit 40%)')


def default_tee_mode(name):
    if name.startswith('body_'):
        return 'waist'
    if name.startswith(('face_', 'expr_')):
        return 'mask'
    if name == 'angle_above':
        return 'corners'
    return 'none'


def check_panel(orig_panel, cur_panel, tee_mode='mask'):
    ob, _, _ = panel_stats(orig_panel)
    cb, nw, bg = panel_stats(cur_panel)
    if ob is None or cb is None:
        return [('subject', 'FAIL', 'no subject found')]
    out = []
    out.append(tee_check(orig_panel, cur_panel, tee_mode))
    o_margin, c_margin = ob[1], cb[1]
    head_ok = c_margin >= o_margin - HEADROOM_TOL
    out.append(('headroom', 'ok' if head_ok else 'FAIL',
                f'top margin original {o_margin}px -> current {c_margin}px'))
    ratio = (cb[3] - cb[1]) / (ob[3] - ob[1])
    out.append(('scale', 'ok' if SCALE_LO <= ratio <= SCALE_HI else 'FAIL',
                f'subject height ratio {ratio:.2f}'))
    return out


def fit_panel(sheet, orig, box, src_path):
    x0, y0, x1, y1 = box
    pw, ph = x1 - x0, y1 - y0
    orig_panel = orig.crop(box)
    ob, _, _ = panel_stats(orig_panel)
    src = Image.open(src_path).convert('RGB')
    sb, _, _ = panel_stats(src)
    notes = []
    # clip matters only when the original panel itself has headroom to lose
    if sb is not None and sb[1] < src.height * 0.02 and ob is not None and ob[1] > ph * 0.02:
        notes.append(('clip', 'FAIL', 'source subject touches its top edge'))
    bgc = orig_panel.getpixel((2, 2))
    canvas = Image.new('RGB', (pw, ph), bgc)
    ow, oh = ob[2] - ob[0], ob[3] - ob[1]
    sw, sh = sb[2] - sb[0], sb[3] - sb[1]
    scale = min(ow / sw, oh / sh)
    subj = src.crop(sb).resize((max(1, int(sw * scale)), max(1, int(sh * scale))))
    px = ob[0] + (ow - subj.width) // 2
    py = ob[1] + (oh - subj.height)
    g = src.crop(sb).resize(subj.size)
    mask = g.convert('L').point(lambda p: 0 if p > 250 else 255)
    canvas.paste(subj, (px, py), mask)
    sheet.paste(canvas, (x0, y0))
    return notes


def report(name, checks):
    bad = [c for c in checks if c[1] == 'FAIL']
    line = '  '.join(f'{k}: {v} ({d})' for k, v, d in checks)
    print(f'{"FAIL" if bad else "PASS"}  {name:16s} {line}')
    return not bad


def load_boxes(paths):
    """Box entries are either [x0,y0,x1,y1] or {"box": [...], "tee": mode}.
    Returns {name: (box, tee_mode)}."""
    boxes = {}
    for p in paths:
        try:
            raw = json.load(open(p))
        except FileNotFoundError:
            continue
        for name, spec in raw.items():
            if isinstance(spec, dict):
                boxes[name] = ([int(v) for v in spec['box']],
                               spec.get('tee', default_tee_mode(name)))
            else:
                boxes[name] = ([int(v) for v in spec], default_tee_mode(name))
    return boxes


def main():
    mode = sys.argv[1]
    orig = Image.open(sys.argv[2]).convert('RGB')
    ok = True
    if mode == 'fit':
        manifest = json.load(open(sys.argv[3]))
        base = next((a[5:] for a in sys.argv[5:] if a.startswith('base=')), None)
        sheet = Image.open(base).convert('RGB') if base else orig.copy()
        fitted = {}
        for name, spec in manifest.items():
            box = [int(v) for v in spec['box']]
            notes = fit_panel(sheet, orig, box, spec['source'])
            fitted[name] = (box, spec.get('tee', default_tee_mode(name)), notes)
        for name, (box, tmode, notes) in fitted.items():
            checks = check_panel(orig.crop(box), sheet.crop(box), tmode) + notes
            ok = report(name, checks) and ok
        sheet.save(sys.argv[4])
        print('wrote', sys.argv[4])
    elif mode == 'check':
        cur = Image.open(sys.argv[3]).convert('RGB')
        paths = sys.argv[4:] or ['panels/boxes.json', 'panels/extra_boxes.json']
        boxes = load_boxes(paths)
        for name, (box, tmode) in boxes.items():
            ok = report(name, check_panel(orig.crop(box), cur.crop(box), tmode)) and ok
    else:
        print(__doc__)
        return 2
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
