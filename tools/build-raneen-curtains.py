#!/usr/bin/env python3
"""raneen/curtains-home-textiles (24-26 Dec 2026), page by page.

Cards transcribed by eye from the 1080x1080 pages; srcBox is percent of the page.
Page 1 is the cover; pages 2 and 5 are spend-and-get promos with no product price.
"""
import json, os, sys

STORE = 'رنين'
SLUG = 'raneen/curtains-home-textiles'
WEB = 'https://www.wowdeals.me/eg/raneen/catalogs/curtains-home-textiles'
START, END = '2026-12-24', '2026-12-26'
DATETEXT = 'المفروشات و الستائر — من ٢٤ إلى ٢٦ ديسمبر ٢٠٢٦'
CAT = 'منزل وأجهزة'
BOX = [0.5, 13.0, 99.0, 85.0]

# page -> list of (box, name, price, oldPrice, extra)
# extra keys: size, pcs (printed piece count), sizeNote, category
PAGES = {
    3: [
        (BOX, 'طقم ملاية ٣ قطع', 149, 229, {'size': '٣ قطع - ملاية مقاس ١٧٠×٢٤٠ سم + مخدة مقاس ٤٠×١٢٠ سم + خدادية مقاس ٥٠×٧٠ سم', 'pcs': 3}),
    ],
    4: [
        (BOX, '٢ دفاية قطيفة سادة', 349, 494, {'size': '٢ قطعة - ألوان - مقاس ٢٢٠×٢٣٠ سم', 'pcs': 2}),
    ],
    6: [
        (BOX, 'طقم لحاف قطيفة ٤ قطع', 2749, 3099, {'size': '٤ قطع - لحاف مقاس ٢٤٠×٢٦٠ سم + ٢ خدادية مقاس ٥٥×٧٥ سم + كوشن مقاس ٤٥×٤٥ سم', 'pcs': 4}),
    ],
    7: [
        (BOX, 'بطانية مورانو مرايج طبقتين', 1899, 2380, {'size': 'سادة × مطبوع - وجه حظر - ألوان - مقاس ٢٢٠×٢٤٠ سم - وزن ٧ كيلو تقريباً'}),
    ],
    8: [
        (BOX, 'بطانية مطبوع طبقتين', 1899, 2129, {'size': 'ألوان و رسومات - مقاس ٢٢٠×٢٤٠ سم - وزن ٨ كيلو تقريباً'}),
    ],
    9: [
        (BOX, 'طقم بطانية ٢ قطعة أطفال', 1599, 1920, {'size': '٢ قطعة - طبقة واحدة - رسومات و ألوان - ٢ بطانية مقاس ١٨٠×٢٤٠ سم - وزن ٥٣٠٠ جرام تقريباً', 'pcs': 2}),
    ],
    10: [
        (BOX, 'طقم بطانية قطيفة ٢ قطعة', 1299, 1555, {'size': '٢ قطعة - شبابي سادة و مطبوع - مقاس ١٨٠×٢٤٠ سم - وزن ٤٠٠٠ جرام تقريباً', 'pcs': 2}),
    ],
    11: [
        (BOX, 'طقم ملاية قطن أطفال ٦ قطع', 1149, 1529, {'size': '٦ قطع - مطبوع - كرانيش - رسومات و ألوان - ٢ ملاية مقاس ٢٠٠×٢٤٠ سم + ٢ خدادية مقاس ٥٥×٧٠ سم + ٢ مخدة مقاس ٤٥×١٢٠ سم', 'pcs': 6}),
    ],
    12: [
        (BOX, 'طقم ملاية قطن مطرز ٤ قطع', 849, 1129, {'size': '٤ قطع - ملاية مقاس ٢٤٠×٢٦٠ سم + ٢ خدادية مقاس ٥٥×٧٥ سم + مخدة مقاس ٤٥×١٥٥ سم', 'pcs': 4}),
    ],
    13: [
        (BOX, 'بطانية طبقة واحدة', 799, 968, {'size': 'مقاس ٢٢٠×٢٤٠ سم - رسومات و ألوان - وزن ٣ كيلو تقريباً'}),
    ],
    14: [
        (BOX, 'طقم ملاية قطن ٦ قطع', 759, 929, {'size': '٦ قطع - ٢ ملاية مقاس ٢٠٠×٢٤٠ سم + ٢ خدادية مقاس ٥٠×٧٠ سم + ٢ مخدة مقاس ٤٥×١٢٠ سم', 'pcs': 6}),
    ],
    15: [
        (BOX, 'دفاية مورانو قطيفة سادة', 749, 893, {'size': 'ألوان - مقاس ٢٢٠×٢٤٠ سم - موديل كلود لاش'}),
    ],
    16: [
        (BOX, 'لحاف مايكروفايبر', 649, 793, {'size': 'رسومات و ألوان - لحاف مقاس ٢٠٠×٢٤٠ سم - وزن ٢٣٠٠ جرام تقريباً'}),
    ],
    17: [
        (BOX, 'طقم ملاية مورانو ٤ قطع', 619, 799, {'size': '٤ قطع - مايكروفايبر - رسومات و ألوان - ملاية مقاس ٢٤٠×٢٦٠ سم + ٢ خدادية مقاس ٥٠×٧٠ سم + مخدة مقاس ٤٥×١٨٥ سم', 'pcs': 4}),
    ],
    18: [
        (BOX, 'طقم ملاية قطن مطبوع ٤ قطع - أزرق', 649, 863, {'size': '٤ قطع - ملاية مقاس ٢٤٠×٢٤٠ سم + مخدة مقاس ٤٥×١٦٠ سم + ٢ خدادية مقاس ٥٥×٧٥ سم - رسومات و ألوان', 'pcs': 4}),
    ],
    19: [
        (BOX, 'بطانية مطبوع طبقة واحدة', 599, 679, {'size': 'حفر ليزر - ألوان و رسومات - مقاس ٢٢٠×٢٤٠ سم - وزن ٢٢٠٠ جرام تقريباً'}),
    ],
    20: [
        (BOX, 'دفاية مورانو قطيفة سادة', 549, 723, {'size': 'ألوان - مقاس ٢٢٠×٢٤٠ سم - موديل فلفليت - وزن ١٥٠٠ جرام تقريباً'}),
    ],
    21: [
        (BOX, 'لحاف فايبر قطعة واحدة', 379, 529, {'size': 'مقاس ٢٣٠×٢٠٠ سم - وزن ٢ كيلو تقريباً'}),
    ],
    22: [
        (BOX, 'طقم ملاية قطن مطبوع ٤ قطع - أخضر', 429, 629, {'size': '٤ قطع - ملاية مقاس ٢٤٠×٢٤٠ سم + مخدة مقاس ٤٥×١٦٠ سم + ٢ خدادية مقاس ٥٥×٧٥ سم - رسومات و ألوان', 'pcs': 4}),
    ],
    23: [
        (BOX, 'بطانية فرو ألوان سادة', 349, 449, {'size': 'مقاس ٢١٠×٢٤٠ سم - وزن ١٥٠٠ جرام تقريباً'}),
    ],
    24: [
        (BOX, 'طقم ملاية مطرز ٤ قطع', 359, 478, {'size': '٤ قطع - ملاية مقاس ٢٤٠×٢٣٠ سم + ٢ خدادية مقاس ٦٠×٧٥ سم + مخدة مقاس ٤٥×١٥٠ سم', 'pcs': 4}),
    ],
}


def rows_for(page):
    out = []
    for i, (box, name, price, old, extra) in enumerate(PAGES[page], 1):
        size = extra.get('size', '')
        pcs = extra.get('pcs')
        r = {
            'id': 'raneen-curt-p%02d-%02d' % (page, i),
            'store': STORE,
            'name': name,
            'price': float(price),
            'oldPrice': float(old) if old else None,
            'startDate': START,
            'endDate': END,
            'dateText': DATETEXT,
            'endType': 'date',
            'category': extra.get('category', CAT),
            'size': size,
            'sizeValue': float(pcs) if pcs else None,
            'sizeUnit': 'pcs' if pcs else None,
            'unitBasis': 'قطعة' if pcs else None,
            'unitType': 'عدد' if pcs else None,
            'unitPrice': round(price / pcs, 2) if pcs else None,
            'packCount': None,
            'srcPage': '%s/p%02d' % (SLUG, page),
            'flyerFile': 'magazines/%s/p%02d.jpg' % (SLUG, page),
            'pageNo': page,
            'srcWeb': WEB,
            'srcBox': box,
            'image': '',
            'alsoAt': [],
            'spec': size,
            'discountCalc': round((1 - price / old) * 100, 1) if old else None,
        }
        if extra.get('sizeNote'):
            r['sizeNote'] = extra['sizeNote']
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
        print('  %-20s %-58s %8.2f <- %8.2f' % (r['id'], r['name'][:58], r['price'], r['oldPrice'] or 0))
    if apply and add:
        data.extend(add)
        open(path, 'w').write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('written, rows now %d' % len(data))
    return 0


if __name__ == '__main__':
    sys.exit(main())
