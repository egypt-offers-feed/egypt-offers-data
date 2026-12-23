#!/usr/bin/env python3
"""hyper-one/christmas-new-year-feast (24 Dec 2026 - 7 Jan 2027).

A one-page flyer published on wowdeals (the source lists a single page 01.jpg):
one bundle card. Cards transcribed by eye; srcBox is percent of the page.
"""
import json, os, sys

STORE = 'هايبر وان'
SLUG = 'hyper-one/christmas-new-year-feast'
WEB = 'https://www.wowdeals.me/eg/hyper-one/catalogs/christmas-new-year-feast'
START, END = '2026-12-24', '2027-01-07'
DATETEXT = 'في الفترة من 24/12 إلى 1/7'
CAT = 'لحوم ودواجن وأسماك'

PAGES = {
    1: [
        ([25, 28, 57, 53], 'ديك رومي 10 كجم + 2 كجم أرز بالخلطة والمكسرات', 3600, 4000,
         {'size': '10 كجم', 'sizeNote': '+ 2 كجم أرز بالخلطة والمكسرات'}),
    ],
}


def rows_for(page):
    out = []
    for i, (box, name, price, old, extra) in enumerate(PAGES[page], 1):
        r = {
            'id': 'hyper1-cny-p%02d-%02d' % (page, i),
            'store': STORE,
            'name': name,
            'price': float(price),
            'oldPrice': float(old) if old else None,
            'startDate': START,
            'endDate': END,
            'dateText': DATETEXT,
            'category': extra.get('category', CAT),
            'image': '',
            'size': extra.get('size', ''),
            'alsoAt': [],
            'srcPage': '%s/p%02d' % (SLUG, page),
            'flyerFile': 'magazines/%s/p%02d.jpg' % (SLUG, page),
            'pageNo': page,
            'srcWeb': WEB,
            'srcBox': box,
            'discountCalc': round((1 - price / old) * 100, 1) if old else None,
        }
        for k in ('sizeValue', 'sizeUnit', 'packCount', 'sizeNote', 'promoNote'):
            if extra.get(k) is not None:
                r[k] = extra[k]
        out.append(r)
    return out


def main():
    apply = '--apply' in sys.argv
    pages = [int(a) for a in sys.argv[1:] if a.isdigit()] or sorted(PAGES)
    path = 'offers.json'
    data = json.load(open(path)) if os.path.exists(path) else []
    have = {r['id'] for r in data}
    add = [r for p in pages for r in rows_for(p) if r['id'] not in have]
    print('pages %s: %d rows to append (%d already present)' % (pages, len(add), sum(len(PAGES[p]) for p in pages) - len(add)))
    for r in add:
        print('  %-18s %-62s %8.2f <- %8.2f' % (r['id'], r['name'][:62], r['price'], r['oldPrice'] or 0))
    if apply and add:
        data.extend(add)
        open(path, 'w').write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('written, rows now %d' % len(data))
    return 0


if __name__ == '__main__':
    sys.exit(main())
