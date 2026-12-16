#!/usr/bin/env python3
"""Convert srcBox rows stored as x0,y0,x1,y1 into the documented x,y,w,h percent.

Usage:
  python3 tools/srcbox-fix.py --store "العثيم" [--write] [--sheet /downloads/sb/othaim.png]

Reads/writes offers.json in the repo root. Classification per box:
  A  valid as x,y,w,h, and not valid as x0,y0,x1,y1  -> leave
  B  runs off the page as x,y,w,h (x+w>100 or y+h>100) -> convert
  AB valid both ways -> convert only on grid pages: height > 1.6x the page's
     median A height and the y1-y0 reading is within 0.7-1.3x that median
  N  neither -> leave, report
Every converted row is checked by crop: ink% (pixels < 235 grey) and black%
(pixels < 20). Rows with black > 20% or ink < 20% are flagged as suspicious.
"""
import argparse, json, random, statistics, sys, collections
import numpy as np
from PIL import Image, ImageDraw

P = 'offers.json'

def kind(b):
    x, y, w, h = b
    A = (w >= 5 and h >= 5 and x + w <= 100.5 and y + h <= 100.5)
    B = (w > x and h > y and w <= 100.5 and h <= 100.5 and (w - x) >= 5 and (h - y) >= 5)
    return 'A' if A and not B else 'B' if B and not A else 'AB' if A and B else 'N'

def crop_of(x):
    im = Image.open(x['flyerFile'])
    W, H = im.size
    bx, by, bw, bh = x['srcBox']
    px = (int(bx / 100 * W), int(by / 100 * H), int((bx + bw) / 100 * W), int((by + bh) / 100 * H))
    return im.crop(px).convert('RGB')

def metrics(x):
    g = np.asarray(crop_of(x).convert('L'), dtype=np.uint8)
    return float((g < 235).mean() * 100), float((g < 20).mean() * 100)


def build_grids(rows):
    """Column and row edges of each page, taken from boxes that are unambiguously
    single cells (the x0,y0,x1,y1 ones), so ambiguous boxes can be resolved
    against the page's real grid."""
    grids = {}
    for p, rs in rows.items():
        xe, ye = set(), set()
        for y in rs:
            b = y['srcBox']
            if kind(b) == 'B' or (kind(b) == 'N' and b[2] > b[0] and b[3] > b[1]):
                xe.update([round(b[0], 1), round(b[2], 1)])
                ye.update([round(b[1], 1), round(b[3], 1)])
        grids[p] = (sorted(xe), sorted(ye))
    return grids


def near(v, edges, tol=1.2):
    return any(abs(v - e) <= tol for e in edges)


def score(grid, xedges, yedges):
    xe, ye = grid
    return sum(near(v, xe) for v in xedges) + sum(near(v, ye) for v in yedges)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--store', required=True)
    ap.add_argument('--write', action='store_true')
    ap.add_argument('--sheet', default='')
    ap.add_argument('--sample', type=int, default=8)
    a = ap.parse_args()

    d = json.load(open(P, encoding='utf-8'))
    rows = [x for x in d if x['store'] == a.store and x.get('srcBox')]
    byp = collections.defaultdict(list)
    for x in rows:
        byp[x['flyerFile']].append(x)
    grids = build_grids(byp)
    counts = collections.Counter(kind(x['srcBox']) for x in rows)
    conv, skip_ab, bad = [], [], []
    for x in rows:
        k = kind(x['srcBox'])
        if k == 'B':
            x0, y0, x1, y1 = x['srcBox']
            x['srcBox'] = [round(x0, 2), round(y0, 2), round(x1 - x0, 2), round(y1 - y0, 2)]
            conv.append(x)
        elif k == 'AB':
            grid = grids[x['flyerFile']]
            x0, y0, v3, v4 = x['srcBox']
            sa = score(grid, [x0, x0 + v3], [y0, y0 + v4])
            sb = score(grid, [x0, v3], [y0, v4])
            if sb > sa:
                x['srcBox'] = [round(x0, 2), round(y0, 2), round(v3 - x0, 2), round(v4 - y0, 2)]
                conv.append(x)
            else:
                skip_ab.append(x)
        elif k == 'N':
            x0, y0, x1, y1 = x['srcBox']
            narrow = (x1 > x0 and y1 > y0 and x1 <= 100.5 and y1 <= 100.5
                      and (y1 - y0) >= 3 and (x1 - x0) >= 1.5)
            if narrow:
                x['srcBox'] = [round(x0, 2), round(y0, 2), round(x1 - x0, 2), round(y1 - y0, 2)]
                conv.append(x)
            else:
                bad.append(x)

    susp = []
    for x in conv:
        ink, blk = metrics(x)
        if blk > 20 or ink < 20:
            susp.append((x, ink, blk))

    print(f'store={a.store} rows={len(rows)} kinds={dict(counts)}')
    print(f'converted={len(conv)} left_ambiguous={len(skip_ab)} unreadable={len(bad)}')
    if conv:
        inks = [metrics(x)[0] for x in conv]
        print(f'converted ink: min={min(inks):.1f} median={statistics.median(inks):.1f} | suspicious={len(susp)}')
    for x in bad:
        print('  UNREADABLE', x['id'], x['srcBox'], x['flyerFile'].split('/')[-1])
    for x, ink, blk in susp:
        print(f'  SUSPECT {x["id"]} ink={ink:.1f} black={blk:.1f} {x["flyerFile"].split("/")[-1]} {x["srcBox"]}')

    if a.sheet and (conv or skip_ab):
        random.seed(16)
        pages = sorted({x['flyerFile'] for x in conv})
        pick = []
        for p in random.sample(pages, min(len(pages), a.sample)):
            pick.append(random.choice([x for x in conv if x['flyerFile'] == p]))
        for x, ink, blk in susp[:3]:
            if x['id'] not in {y['id'] for y in pick}:
                pick.append(x)
        left = [x for x in skip_ab if x['id'] not in {y['id'] for y in pick}]
        if left:
            pick += random.sample(left, min(len(left), 5))
        pick = pick[:16]
        tw, th = 210, 240
        rows_n = (len(pick) + 3) // 4
        sheet = Image.new('RGB', (4 * tw + 10, rows_n * (th + 26) + 10), 'white')
        dr = ImageDraw.Draw(sheet)
        left_ids = {x['id'] for x in skip_ab}
        for i, x in enumerate(pick):
            r, c = divmod(i, 4)
            im = crop_of(x)
            im.thumbnail((tw - 10, th - 10))
            sheet.paste(im, (10 + c * tw, 24 + r * (th + 26)))
            tag = 'LEFT' if x['id'] in left_ids else 'FIX'
            dr.text((10 + c * tw, 6 + r * (th + 26)),
                    f'{tag} {x["id"][-8:]} {x["flyerFile"].split("/")[-1]} {x["name"][:12]}', fill='black')
        sheet.save(a.sheet)
        print('sheet', a.sheet, 'crops', len(pick))

    if a.write:
        open(P, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, separators=(',', ':')))
        print('written')
    else:
        print('dry run (no write)')

if __name__ == '__main__':
    main()
