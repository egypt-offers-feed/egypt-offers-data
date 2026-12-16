#!/usr/bin/env python3
"""Render grouped contact sheets for over-large srcBox rows (see oversize.py)."""
import argparse, collections, json, os
from PIL import Image, ImageDraw

ap = argparse.ArgumentParser()
ap.add_argument('--batch', type=int, default=1)
ap.add_argument('--size', type=int, default=50)
ap.add_argument('--per-sheet', type=int, default=10)
ap.add_argument('--px', type=int, default=380)
ap.add_argument('--outdir', default='/downloads/sb')
a = ap.parse_args()

fl = json.load(open('/tmp/over244.json', encoding='utf-8'))
part = fl[(a.batch - 1) * a.size: a.batch * a.size]
groups = collections.OrderedDict()
for r in part:
    groups.setdefault((r['flyer'], tuple(r['box'])), []).append(r)
groups = list(groups.values())
print('rows', len(part), 'groups', len(groups))
cache = {}
os.makedirs(a.outdir, exist_ok=True)
for i in range(0, len(groups), a.per_sheet):
    chunk = groups[i:i + a.per_sheet]
    crops = []
    for g in chunk:
        r = g[0]
        img = cache.setdefault(r['flyer'], Image.open(r['flyer']))
        W, H = img.size
        b = r['box']
        c = img.crop((int(b[0] / 100 * W), int(b[1] / 100 * H),
                      int((b[0] + b[2]) / 100 * W), int((b[1] + b[3]) / 100 * H))).convert('RGB')
        c.thumbnail((a.px, a.px))
        crops.append((g, c))
    cw = a.px + 12
    nrow = (len(crops) + 1) // 2
    rowh = [max(crops[k][1].height for k in (2 * rr, 2 * rr + 1) if k < len(crops)) + 26 for rr in range(nrow)]
    sheet = Image.new('RGB', (2 * cw + 4, sum(rowh) + 8), 'white')
    dr = ImageDraw.Draw(sheet)
    y = 4
    for rr in range(nrow):
        for col in (0, 1):
            n = 2 * rr + col
            if n >= len(crops):
                continue
            g, c = crops[n]
            r = g[0]
            ids = ','.join(x['id'] for x in g)
            x = 4 + col * cw
            dr.text((x + 2, y + 3), f"#{i + n + 1} {ids} | {r['store']} {r['page'].split('/')[-1]} x{r['ratio']}", fill='black')
            sheet.paste(c, (x + 2, y + 20))
            print(f"#{i + n + 1}", ids, r['store'], r['page'].split('/')[-1], r['box'], 'x'+str(r['ratio']), '|', ' / '.join(x['name'][:28] for x in g))
        y += rowh[rr]
    p = f'{a.outdir}/ovg2-b{a.batch}-{i // a.per_sheet + 1}.png'
    sheet.save(p)
    print('sheet', p, sheet.size)
