# -*- coding: utf-8 -*-
"""Fathalla p29/p30: price and oldPrice were read the wrong way round.

Owner's rule (16 Dec 2026): the struck price must always be higher than the
current price. On the Fathalla tags the struck number is the red band on top
and the current price is the yellow band underneath; the extractor took the
red band as the price. Verified card by card against the printed SAVING
percentage, which only works out when the red band is the old price.
"""
import json

IDS = """fathalla-04e30a30 fathalla-d06e5063 fathalla-b00bbf08 fathalla-e44afed8
fathalla-e44afed8-2 fathalla-a33debcb fathalla-a33debcb-2 fathalla-a33debcb-3
fathalla-a33debcb-4 fathalla-0d81a731 fathalla-0d81a731-2 fathalla-0d81a731-3
fathalla-0d81a731-4 fathalla-b901edf6 fathalla-4b76d99f fathalla-4b76d99f-2
fathalla-a5526831 fathalla-09027dca fathalla-0b0994f2 fathalla-50bffdc8
fathalla-cbc87b4a fathalla-e9b3a276 fathalla-768b359e fathalla-d8ede82b""".split()

def main():
    rows = json.load(open('offers.json', encoding='utf-8'))
    by = {r['id']: r for r in rows}
    fixed = 0
    for rid in IDS:
        r = by.get(rid)
        if not r:
            print('MISSING', rid)
            continue
        p, o = r.get('price'), r.get('oldPrice')
        if not (p and o) or o > p:
            continue
        r['price'], r['oldPrice'] = o, p
        sv, su = r.get('sizeValue'), r.get('sizeUnit')
        if r.get('unitPrice') is None:
            continue  # no unit price printed for this card; leave it empty
        if sv and su == 'pcs':
            r['unitPrice'] = round(r['price'] / sv, 2)
            r['unitBasis'] = 'قطعة'
        elif sv and sv > 50:
            r['unitPrice'] = round(r['price'] / (sv / 1000.0), 2)
            r['unitBasis'] = 'لتر' if su == 'ml' else 'كجم'
        fixed += 1
    with open('offers.json', 'w', encoding='utf-8') as fh:
        json.dump(rows, fh, ensure_ascii=False, separators=(',', ':'))
    print('swapped %d rows' % fixed)

if __name__ == '__main__':
    main()
