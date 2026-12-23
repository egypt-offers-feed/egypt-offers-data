#!/usr/bin/env python3
"""raneen/new-year-savings (24-31 Dec 2026), page by page.

Cards transcribed by eye from the 768x1086 pages; srcBox is percent of the page.
Page 1 is the cover and carries no rows.
"""
import json, os, sys

STORE = 'رنين'
SLUG = 'raneen/new-year-savings'
WEB = 'https://www.wowdeals.me/eg/raneen/catalogs/new-year-savings'
START, END = '2026-12-24', '2026-12-31'
DATETEXT = 'عروض يناير عندنا وأكتر — من ٢٤ إلى ٣١ ديسمبر ٢٠٢٦'
CAT = 'منزل وأجهزة'
SS = 'ستانلس ستيل 18/10'

# page -> list of (box, name, price, oldPrice, extra)
# extra keys: packCount, size, sizeNote, promoNote
PAGES = {
    2: [
        ([2, 26, 48, 13], 'زينوكس طقم حلل الترا ٨ قطع ' + SS, 6299, 8500, {'packCount': 8}),
        ([50, 29, 49, 10], 'زينوكس حلة كلاسيك ٤٠ سم ' + SS, 2899, 3900, {'size': '40 سم'}),
        ([2, 41, 31, 10], 'زينوكس حلة ضغط مانيوال ١٢ لتر', 2099, 2900, {'size': '12 لتر'}),
        ([34, 41, 65, 10], 'زينوكس حلة رويال ٢٠ قطعة ' + SS, 5449, 7300, {'packCount': 20}),
        ([2, 53, 47, 11], 'زينوكس طقم حلل رويال ١٠ قطع ' + SS, 5799, 7800, {'packCount': 10}),
        ([50, 53, 49, 11], 'زينوكس طقم حلل كلاسيك ١٣ قطعة ' + SS, 6399, 8700, {'packCount': 13}),
        ([2, 66, 47, 10], 'زينوكس طقم حلل سمارت ١٠ قطع ' + SS, 4599, 6200, {'packCount': 10}),
        ([50, 66, 49, 10], 'زينوكس طقم حلل كلاسيك ١٠ قطع ' + SS, 6499, 8800, {'packCount': 10}),
        ([2, 78, 47, 13], 'زينوكس طقم حلل كيرفي ١٠ قطع ' + SS, 6049, 8200, {'packCount': 10}),
        ([50, 78, 49, 13], 'زينوكس طقم حلل سيفارت ١٠ قطع ' + SS, 3549, 4800, {'packCount': 10}),
    ],
}


def rows_for(page):
    out = []
    for i, (box, name, price, old, extra) in enumerate(PAGES[page], 1):
        r = {
            'id': 'raneen-ny-p%02d-%02d' % (page, i),
            'store': STORE,
            'name': name,
            'price': float(price),
            'oldPrice': float(old) if old else None,
            'startDate': START,
            'endDate': END,
            'dateText': DATETEXT,
            'category': CAT,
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
        if extra.get('packCount'):
            r['packCount'] = extra['packCount']
        if extra.get('sizeNote'):
            r['sizeNote'] = extra['sizeNote']
        if extra.get('promoNote'):
            r['promoNote'] = extra['promoNote']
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
