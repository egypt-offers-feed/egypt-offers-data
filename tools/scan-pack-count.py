#!/usr/bin/env python3
"""Report rows where the piece count in the name disagrees with the count in the size.

Owner's pattern, 18 December 2026: the mistakes that got through were all the
count inside the pack — 5 instead of 12, 4 instead of 2, a single pack's size
written where the multipack's size belongs. The name and the size are filled
from two different reads of the same card, so when one says «٢ قطعة» and the
other says «× ٤», the row is advertising a quantity the flyer does not sell.

This scanner is report-only: it never fails a build and it never edits a row.
It lists the suspects so a human reads the card.

Each field is reduced to the quantities it can mean, and the row is clean when
the two lists share any value:
  - «N قطعة / لفة / رول / منديل / ظرف / قرص / كيس / عبوة / علبة» → N
  - «A + B» with both small → A+B, A and B (a bonus pack: «٥+١» is six)
  - a multiplication → the count and count × pack («22 جرام × 12» → 12, 264)
  - a pair with no weight/volume unit and both numbers ≥ 40 is a dimension
    («60×70», «180×240 سم») and is dropped
  - a pair of two tiny numbers is a variant name («3×1» coffee, «2×1») and is
    dropped
A row is a suspect only when both fields state a quantity and the two lists
share nothing.

Usage: python3 tools/scan-pack-count.py [offers.json] [--json]
"""
import json, re, sys

AR = '٠١٢٣٤٥٦٧٨٩'
TR = str.maketrans(AR, '0123456789')
UNIT = r'(?:ملل|مل|جم|جرامات|جرام|لترات|لتر|كجم|كيلوجرام|كيلو)'
PIECE = r'(?:قطعة|قطع|قطعه|حبة|حبات|عبوة|علبة|لفة|رول|منديل|ظرف|قرص|كيس)'
NUM = r'(?<![\d.,])(\d+(?:[.,]\d+)?)'
WORD = r'[\u0600-\u06FF]{0,12}'
PAIRRE = re.compile(NUM + r'\s*(' + WORD + r')\s*×\s*' + NUM + r'\s*(' + WORD + r')')
BONUSRE = re.compile(r'(\d+)\s*' + WORD + r'\s*\+\s*(\d+)')


def norm(s):
    s = (s or '').translate(TR)
    s = s.replace('ملل', 'مل').replace('*', '×').replace('X', '×').replace('x', '×')
    return re.sub(r'\s+', ' ', s)


def _num(x):
    v = float(x.replace(',', '.'))
    return int(v) if v.is_integer() else v


def quantities(text):
    """Every quantity this field can be saying, as a set."""
    s = norm(text)
    out = set()
    for m in re.finditer(r'(\d+)\s*' + PIECE, s):
        out.add(int(m.group(1)))
    for m in re.finditer(r'(\d+)\s*(?:pcs|pc|pack|packs|ct)\b', s.lower()):
        out.add(int(m.group(1)))
    for m in BONUSRE.finditer(s):
        a, b = int(m.group(1)), int(m.group(2))
        if a <= 60 and b <= 60:
            out.update({a + b, a, b})
    for m in PAIRRE.finditer(s):
        a, b = _num(m.group(1)), _num(m.group(3))
        words = (m.group(2) or '') + ' ' + (m.group(4) or '')
        has_wv = any(u in words for u in ('مل', 'جم', 'جرام', 'لتر', 'كجم', 'كيلو'))
        is_len = ('سم' in words) or bool(re.search(r'(?<!\S)م(?!\S)', words))
        if is_len and not has_wv:
            continue                       # a dimension in centimetres
        if not has_wv and a >= 40 and b >= 40:
            continue                       # a dimension with no unit printed
        if 'سم' in s[m.end():m.end() + 10]:
            continue                       # end of a dimension chain: 20*32 سم
        if a <= 5 and b <= 5:
            continue                       # a variant name: 3×1, 2×1
        out.add(a * b)                     # the total, whichever way it is read
        out.add(min(a, b))                 # and the pack count
    return out


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    as_json = '--json' in sys.argv
    path = args[0] if args else 'offers.json'
    rows = json.load(open(path, encoding='utf-8'))
    scanned, suspects = 0, []
    for r in rows:
        name, size = r.get('name') or '', r.get('size') or ''
        blob = norm(name) + ' ' + norm(size)
        if not re.search(r'×|\+|هدية|مجانا|مجانًا|فري|free', blob, re.I):
            continue
        scanned += 1
        nq, sq = quantities(name), quantities(size)
        if nq and sq and not (nq & sq):
            suspects.append({
                'id': r['id'], 'store': r.get('store'), 'name': name, 'size': size,
                'price': r.get('price'), 'sizeValue': r.get('sizeValue'),
                'nameQuantities': sorted(nq), 'sizeQuantities': sorted(sq),
            })
    if as_json:
        print(json.dumps({'scanned': scanned, 'suspects': suspects}, ensure_ascii=False, indent=1))
        return
    print('rows scanned (× / + / bonus wording): %d' % scanned)
    print('suspects (the two fields share no quantity): %d' % len(suspects))
    for s in suspects:
        print('  %-24s %-10s %s | size=%s | name→%s size→%s'
              % (s['id'], s['store'], s['name'][:46], s['size'],
                 s['nameQuantities'], s['sizeQuantities']))


if __name__ == '__main__':
    main()
