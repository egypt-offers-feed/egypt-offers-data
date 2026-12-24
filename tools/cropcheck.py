#!/usr/bin/env python3
"""Contact sheet of proposed srcBox crops, for eye-checking before a write.

python3 tools/cropcheck.py fixes.json [--px 340] [--per-sheet 8] [--outdir /downloads/sb] [--tag t]
fixes.json: [{"id":..., "flyer":"flyers/fl608.jpg", "box":[x,y,w,h], "name":"...", "label":"..."}]
Writes <outdir>/cc-<tag>-K.png
"""
import argparse, json, os
from PIL import Image, ImageDraw, ImageFont

ap = argparse.ArgumentParser()
ap.add_argument('fixes')
ap.add_argument('--px', type=int, default=340)
ap.add_argument('--per-sheet', type=int, default=8)
ap.add_argument('--outdir', default='/downloads/sb')
ap.add_argument('--tag', default='x')
a = ap.parse_args()

fixes = json.load(open(a.fixes, encoding='utf-8'))
os.makedirs(a.outdir, exist_ok=True)
try:
    font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 15)
except Exception:
    font = ImageFont.load_default()
cache = {}
outs = []
for s in range(0, len(fixes), a.per_sheet):
    chunk = fixes[s:s + a.per_sheet]
    tiles = []
    for f in chunk:
        img = cache.get(f['flyer']) or cache.setdefault(f['flyer'], Image.open(f['flyer']).convert('RGB'))
        W, H = img.size
        x, y, w, h = f['box']
        c = img.crop((int(x / 100 * W), int(y / 100 * H),
                      int((x + w) / 100 * W), int((y + h) / 100 * H)))
        c.thumbnail((a.px, a.px), Image.LANCZOS)
        tiles.append((f, c))
    cols = 4 if a.per_sheet > 4 else a.per_sheet
    rows = (len(tiles) + cols - 1) // cols
    cw, ch = a.px, a.px + 46
    sheet = Image.new('RGB', (cols * cw, rows * ch), (255, 255, 255))
    d = ImageDraw.Draw(sheet)
    for i, (f, c) in enumerate(tiles):
        cx, cy = (i % cols) * cw, (i // cols) * ch
        sheet.paste(c, (cx + (cw - c.width) // 2, cy + 40))
        d.text((cx + 4, cy + 3), f.get('label', f.get('id',''))[:34], fill=(0, 0, 0), font=font)
        d.text((cx + 4, cy + 21), str(f.get('name', ''))[:34], fill=(120, 0, 0), font=font)
        d.rectangle([cx, cy, cx + cw - 1, cy + ch - 1], outline=(200, 200, 200))
    out = os.path.join(a.outdir, 'cc-%s-%d.png' % (a.tag, s // a.per_sheet + 1))
    sheet.save(out)
    outs.append(out)
    print(out, sheet.size, 'tiles', len(tiles))
