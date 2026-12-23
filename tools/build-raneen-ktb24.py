#!/usr/bin/env python3
"""raneen/kids-toys-bags (24-26 Dec 2026), page by page.

Cards transcribed by eye from the pages; srcBox is percent of the page.
Page 1 is the cover and carries no rows.
"""
import json, os, sys

STORE = 'رنين'
SLUG = 'raneen/kids-toys-bags'
WEB = 'https://www.wowdeals.me/eg/raneen/catalogs/kids-toys-bags'
START, END = '2026-12-24', '2026-12-26'
DATETEXT = 'عروض الألعاب والشنط — من ٢٤ إلى ٢٦ ديسمبر ٢٠٢٦'
CAT = 'حاجات الأطفال'

# page -> list of (box, name, price, oldPrice, extra)
# extra keys: packCount, size, sizeNote, promoNote, category
PAGES = {
    2: [
        ([51, 22, 48, 70], 'عربية زحافة أطفال صغيرة متحركة - دركسون - زمارة - 4 عجلات بلاستيك أشكال وألوان', 475, 743, {}),
        ([1, 22, 48, 70], 'عربية زحافة أطفال كبيرة متحركة - دركسون - زمارة - 4 عجلات بلاستيك أشكال وألوان', 719, 1097, {}),
    ],
    4: [
        ([67, 15, 32, 78], 'شنطة ترولي سيلكون ART ROCK BAG - مقاس 20 بوضة', 475, 693, {'size': 'مقاس ٢٠ بوضة', 'category': 'عروض متنوعة'}),
        ([34, 15, 32, 78], 'شنطة ترولي سيلكون ART ROCK BAG - مقاس 24 بوضة', 1175, 1750, {'size': 'مقاس ٢٤ بوضة', 'category': 'عروض متنوعة'}),
        ([1, 15, 32, 78], 'شنطة ترولي سيلكون ART ROCK BAG - مقاس 28 بوضة', 1349, 1975, {'size': 'مقاس ٢٨ بوضة', 'category': 'عروض متنوعة'}),
    ],
    5: [
        ([1, 12, 97, 82], 'شنطة مستلزمات بيبي ROVER - كتان - 3 سوسة - مقاس 20×35×45 سم', 375, 483, {'size': 'مقاس ٢٠×٣٥×٤٥ سم'}),
    ],
    6: [
        ([1, 36, 48, 56], 'سرير أطفال هزاز بالناموسية - بعجل - مقاس 100 سم', 1349, 1895, {'size': 'مقاس ١٠٠ سم'}),
        ([50, 36, 49, 56], 'كرسي بيبي باونسر 1×2 معدل مبطّن - (مقاس 72×38 سم) هزاز/ثابت بستاند 2 لعبة', 490, 1003, {'size': 'مقاس ٧٢×٣٨ سم'}),
    ],
    7: [
        ([1, 11, 97, 80], 'مرجيحة معدن كبيرة - كرسي خشب - حاجز أمان - أشكال وألوان', 1449, 1945, {}),
    ],
    8: [
        ([1, 14, 97, 78], 'قاعدة بوتي أطفال بيد - بلاستيك - سلم - قطعة واحدة', 399, 668, {}),
    ],
    9: [
        ([1, 15, 97, 78], 'سكوتر جامبو معدني - بفرامل قدم - مسند جانبي - أشكال ألوان مختلفة', 1549, 1919, {}),
    ],
    10: [
        ([1, 15, 49, 74], 'لعبة عربية برق ببنزين - 4 عجلات - صوت - ملكي - جنوط راندا - بلاستيك - ألوان', 619, 1093, {}),
        ([51, 15, 48, 74], 'لعبة بيتش باجي ريسينج - بلاستيك - ألوان - 4 عجلات - بدال', 999, 1770, {}),
    ],
    11: [
        ([1, 20, 97, 74], 'لعبة باتيناج صف واحد 4 عجلات - مقاسات وألوان مختلفة - قطعة واحدة', 565, 944, {}),
    ],
    12: [
        ([1, 15, 49, 74], 'زحافة / سيارة مو صلاح - دركسيون بزمارة - بلاستيك - أشكال و ألوان', 625, 968, {}),
        ([51, 15, 48, 74], 'عجلة أطفال ثلاثية trello - شاسيه بلاستيك - بدال أمامي - باسكت أمامي و خلفي', 819, 1317, {}),
    ],
    13: [
        ([1, 15, 97, 80], 'عجلة أطفال ثلاثية - شاسيه معدن - باسكت أمامي - باسكت خلفي - بدال متحرك - ألوان', 549, 915, {}),
    ],
    14: [
        ([1, 15, 49, 74], 'سامارت كار عربية متحركة - بلاستيك - 4 عجلات - بالصوت - ألوان', 449, 768, {}),
        ([51, 15, 48, 74], 'عجلة أطفال ثلاثية - صوت - بلاستيك - أشكال و ألوان', 519, 898, {}),
    ],
    15: [
        ([1, 14, 97, 80], 'موتوسيكل أطفال بلاستيك - ضفدعة - أشكال و ألوان - ثلاثية - باسكت', 399, 705, {}),
    ],
    16: [
        ([1, 15, 97, 80], 'سكوتر أطفال بشاسيه بلاستيك - 4 عجلات - مقبض يد بلاستيك - أشكال و ألوان', 195, 332, {}),
    ],
}

def rows_for(page):
    out = []
    for i, (box, name, price, old, extra) in enumerate(PAGES[page], 1):
        r = {
            'id': 'raneen-ktb24-p%02d-%02d' % (page, i),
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
