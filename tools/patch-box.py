#!/usr/bin/env python3
"""Set srcBox for named rows from a JSON map {id: [x,y,w,h]}, then verify.

Usage: python3 tools/patch-box.py --map boxes.json [--write]
Prints the old/new box and the crop ink% for every patched row.
"""
import argparse, json, sys
import numpy as np
from PIL import Image

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--map', required=True)
    ap.add_argument('--write', action='store_true')
    a = ap.parse_args()
    boxes = json.load(open(a.map, encoding='utf-8'))
    rows = json.load(open('offers.json', encoding='utf-8'))
    by = {r['id']: r for r in rows}
    missing = [i for i in boxes if i not in by]
    if missing:
        print('MISSING', missing); sys.exit(2)
    for rid, b in boxes.items():
        r = by[rid]
        old = r.get('srcBox')
        x, y, w, h = b
        assert 0 <= x and 0 <= y and w > 0 and h > 0 and x + w <= 100.5 and y + h <= 100.5, (rid, b)
        p = r['flyerFile'] if r['flyerFile'].startswith('magazines/') else 'magazines/' + r['flyerFile']
        im = Image.open(p).convert('RGB'); W, H = im.size
        c = im.crop((int(x/100*W), int(y/100*H), int((x+w)/100*W), int((y+h)/100*H)))
        g = np.asarray(c.convert('L'), dtype=np.uint8)
        print(f'{rid} {old} -> {b} ink={(g<235).mean()*100:.1f}% black={(g<20).mean()*100:.1f}%')
        r['srcBox'] = b
    if a.write:
        open('offers.json', 'w', encoding='utf-8').write(json.dumps(rows, ensure_ascii=False, separators=(',', ':')))
        print('written', len(rows), 'rows')
    else:
        print('dry run')

if __name__ == '__main__':
    main()
