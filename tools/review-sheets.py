#!/usr/bin/env python3
"""يبني شيتات مراجعة ٢×٢ (٤ صفحات في كل شيت) من صور كتالوج."""
import sys, os
from PIL import Image
d, prefix = sys.argv[1], sys.argv[2]
n = int(sys.argv[3]) if len(sys.argv) > 3 else 0
files = sorted(f for f in os.listdir(d) if f.lower().endswith('.jpg'))
if n: files = files[:n]
CELL = 536
per = 4
for i in range(0, len(files), per):
    chunk = files[i:i + per]
    sheet = Image.new('RGB', (CELL * 2, CELL * 2), 'white')
    for j, f in enumerate(chunk):
        im = Image.open(os.path.join(d, f)).convert('RGB')
        im.thumbnail((CELL, CELL))
        x = (j % 2) * CELL + (CELL - im.width) // 2
        y = (j // 2) * CELL + (CELL - im.height) // 2
        sheet.paste(im, (x, y))
    out = '/downloads/%s-s%d.png' % (prefix, i // per + 1)
    sheet.save(out)
    print(out, chunk[0], '->', chunk[-1])
