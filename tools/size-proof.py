#!/usr/bin/env python3
"""size-proof.py — build a visual "size proof sheet" for a flyer catalogue.

Every hand-typed size in a build script is a transcription risk. This renders
one card per tile at high zoom, with the size the DATA claims printed right
above it, so the claimed value and the printed line are read side by side.
Any mismatch is obvious at a glance; nothing has to be remembered.

Usage:
    python3 tools/size-proof.py kazyon/price-smash-offers-1/p02
    python3 tools/size-proof.py kazyon/price-smash-offers-1        # every page
    python3 tools/size-proof.py <srcPage> --out /downloads/x.png

Reads offers.json (rows) + magazines/<srcPage>.jpg. Tiles are ordered
top-left to bottom-right by the row's srcBox, two per row, card width 900 px.
Caption: <row id> | data: <sizeValue><sizeUnit>  (no numeric size -> "NO UNIT SIZE").
Latin only: unshaped Arabic in a caption can itself be misread.
"""
import json
import os
import sys

from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TILE_W = 900
PAD = 10
CAP_H = 34


def load_rows(prefix):
    rows = json.load(open(os.path.join(ROOT, 'offers.json')))
    out = []
    for r in rows:
        sp = (r.get('srcPage') or '').replace('magazines/', '', 1)
        if sp == prefix or sp.startswith(prefix + '/'):
            out.append(r)
    return out


def caption(r):
    sv, su = r.get('sizeValue'), r.get('sizeUnit')
    claim = f'{sv:g} {su}' if isinstance(sv, (int, float)) and su else 'NO UNIT SIZE'
    return f"{r['id']}  |  data: {claim}"


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    if not args:
        sys.exit(__doc__)
    prefix = args[0].rstrip('/')
    out = '/downloads/size-proof.png'
    if '--out' in sys.argv:
        out = sys.argv[sys.argv.index('--out') + 1]

    rows = load_rows(prefix)
    if not rows:
        sys.exit(f'no rows for srcPage {prefix}')

    pages = {}
    for r in rows:
        sp = (r.get('srcPage') or '').replace('magazines/', '', 1)
        pages.setdefault(sp, []).append(r)

    tiles = []
    for sp in sorted(pages):
        img = Image.open(os.path.join(ROOT, 'magazines', sp + '.jpg')).convert('RGB')
        W, H = img.size
        for r in sorted(pages[sp], key=lambda r: (round(r['srcBox'][1] / 10), r['srcBox'][0])):
            x, y, w, h = r['srcBox']
            box = (int(x / 100 * W), int(y / 100 * H),
                   int((x + w) / 100 * W), int((y + h) / 100 * H))
            c = img.crop(box)
            c = c.resize((TILE_W, int(c.height * TILE_W / c.width)), Image.LANCZOS)
            tiles.append((r, c))

    cols = 2
    nrows = (len(tiles) + cols - 1) // cols
    th = max(c.height for _, c in tiles) + CAP_H + PAD
    sheet = Image.new('RGB', (cols * (TILE_W + PAD) + PAD, nrows * th + PAD), 'white')
    d = ImageDraw.Draw(sheet)
    for i, (r, c) in enumerate(tiles):
        cx = PAD + (i % cols) * (TILE_W + PAD)
        cy = PAD + (i // cols) * th
        d.text((cx + 4, cy + 8), caption(r), fill='black')
        sheet.paste(c, (cx, cy + CAP_H))
        d.rectangle([cx, cy + CAP_H, cx + TILE_W, cy + CAP_H + c.height], outline='#999999')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    sheet.save(out)
    print(f'{len(tiles)} cards -> {out} ({sheet.width}x{sheet.height})')


if __name__ == '__main__':
    main()
