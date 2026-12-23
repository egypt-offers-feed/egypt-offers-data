#!/usr/bin/env python3
"""كارفور — مهرجان الأسماك ٢٣–٢٦ ديسمبر ٢٠٢٦ (١٤ صفحة).
المصدر: https://www.wowdeals.me/eg/carrefour/catalogs/fish-festival
"""
import json, sys

ED = 'fish-festival'
SRC = f'carrefour/{ED}'
WEB = 'https://www.wowdeals.me/eg/carrefour/catalogs/fish-festival'
DATE_TEXT = 'مهرجان الأسماك ساري من ٢٣ ديسمبر ٢٠٢٦ حتى ٢٦ ديسمبر ٢٠٢٦ أو حتى نفاد الكمية'
START, END = '2026-12-23', '2026-12-26'

FISH = 'لحوم ودواجن وأسماك'
FROZEN = 'مجمدات'

# (page, box, name, price, oldPrice, category, size, sizeValue, sizeUnit, unitPrice)
PAGES = {
    2: [
        ([1, 7, 98, 88], 'ستيك كابوريا مجمد ٢٥٠ جم', 49.99, None, FROZEN, '٢٥٠ جم', 250, 'g', 199.96),
    ],
    3: [
        ([1, 7, 98, 88], 'فيليه سالمون مجمد ٢ قطعة', 469.99, None, FROZEN, '٢ قطعة', None, None, None),
    ],
    4: [
        ([1, 7, 98, 88], 'عبوة سري فود مخليّة', 234.99, None, FISH, '', None, None, None),
    ],
    5: [
        ([1, 7, 98, 88], 'جمبري صغير ٥٠-٦٠ قطعة/كجم', 234.99, None, FISH, '٥٠٠ جم', 500, 'g', 469.98),
    ],
    6: [
        ([1, 7, 98, 88], 'رنجة سوبر جامبو', 184.99, None, FISH, '١ كجم', 1000, 'g', 184.99),
    ],
    7: [
        ([1, 7, 98, 88], 'بلطي وسط', 79.99, None, FISH, '١ كجم', 1000, 'g', 79.99),
    ],
    8: [
        ([1, 7, 98, 88], 'جمبري جامبو ٢٠-٣٠ قطعة/كجم', 349.99, None, FROZEN, '٥٠٠ جم', 500, 'g', 699.98),
    ],
    9: [
        ([1, 7, 98, 88], 'جمبري جامبو ١٠-٢٠ قطعة/كجم', 449.99, None, FISH, '٥٠٠ جم', 500, 'g', 899.98),
    ],
    10: [
        ([1, 7, 98, 88], 'ستيك سالمون', 399.99, None, FROZEN, '٥٠٠ جم', 500, 'g', 799.98),
    ],
    11: [
        ([1, 7, 98, 88], 'بوري كبير', 219.99, None, FISH, '١ كجم', 1000, 'g', 219.99),
    ],
    12: [
        ([1, 7, 98, 88], 'لوت وسط', 319.99, None, FISH, '١ كجم', 1000, 'g', 319.99),
    ],
    13: [
        ([1, 7, 98, 88], 'فيليه بلطي', 289.99, None, FISH, '١ كجم', 1000, 'g', 289.99),
    ],
    14: [
        ([1, 7, 98, 88], 'فيليه سمك أبيض مجمد ١ كجم', 174.99, None, FROZEN, '١ كجم', 1000, 'g', 174.99),
    ],
}


def build():
    rows = []
    for page in sorted(PAGES):
        for n, (box, name, price, old, cat, size, sv, su, up) in enumerate(PAGES[page], 1):
            rows.append({
                'id': f'carrefour-fishfest-p{page:02d}-{n:02d}', 'store': 'كارفور', 'name': name,
                'price': price, 'oldPrice': old, 'startDate': START, 'endDate': END,
                'dateText': DATE_TEXT, 'category': cat, 'size': size, 'image': '', 'alsoAt': [],
                'srcPage': f'{SRC}/p{page:02d}', 'srcBox': box,
                'flyerFile': f'magazines/{SRC}/p{page:02d}.jpg', 'pageNo': page, 'srcWeb': WEB,
                'sizeValue': sv, 'sizeUnit': su, 'unitPrice': up,
                'unitBasis': ('كجم' if up else None), 'unitType': ('وزن' if up else None),
            })
    return rows


def main():
    args = sys.argv[1:]
    new = build()
    offers = json.load(open('offers.json', encoding='utf-8'))
    have = {r['id'] for r in offers}
    todo = [r for r in new if r['id'] not in have]
    if '--apply' not in args:
        print(f'{len(new)} rows built, {len(todo)} new')
        for r in todo:
            print(' ', r['id'], r['name'][:60], r['price'])
        return
    offers.extend(todo)
    with open('offers.json', 'w', encoding='utf-8') as f:
        f.write(json.dumps(offers, ensure_ascii=False, separators=(',', ':')))
    print(f'written, rows now {len(offers)}')


if __name__ == '__main__':
    main()
