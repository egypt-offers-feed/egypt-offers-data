#!/usr/bin/env python3
"""raneen/kids-toys-needs (24-28 Dec 2026), page by page.

Cards transcribed by eye from the 768x1086 pages; srcBox is percent of the page.
Page 1 is the cover and carries no rows.
"""
import json, os, sys

STORE = 'رنين'
SLUG = 'raneen/kids-toys-needs'
WEB = 'https://www.wowdeals.me/eg/raneen/catalogs/kids-toys-needs'
START, END = '2026-12-24', '2026-12-28'
DATETEXT = 'مستلزمات وألعاب الأطفال — من ٢٤ إلى ٢٨ ديسمبر ٢٠٢٦'
CAT = 'حاجات الأطفال'

# page -> list of (box, name, price, oldPrice, extra)
# extra keys: packCount, size, sizeNote, promoNote, category
PAGES = {
    2: [
        ([1, 18, 97, 78], 'TREX Rider سيارة شحن أطفال بالبطارية مع ريموت USB وضوء وهزاز', 2690, 3399, {}),
    ],
    3: [
        ([1, 18, 97, 76], 'سكوتر حلزوني معدني 3 عجلات بمساعدين أشكال وألوان', 849, 1198, {}),
    ],
    4: [
        ([1, 18, 97, 78], 'مسدس فقاعات صوت وضوء بالبطارية بلاستيك - زجاجة بابل', 185, 297, {}),
    ],
    5: [
        ([1, 18, 97, 80], 'لعبة ترتيب بوب إت جلد لتنمية المهارات صوت وضوء', 139, 221, {}),
    ],
    6: [
        ([1, 18, 97, 80], 'مشاية أطفال مودرن 3×1 مستويات 4 عجلات بشاشة صوت وألوان', 1590, 3069, {}),
    ],
    7: [
        ([1, 18, 97, 80], 'قاعدة بوتي أطفال بالسلم قاعدة حمام بلاستيك 2 يد مزدوج أشكال وألوان', 339, 568, {}),
    ],
    8: [
        ([1, 18, 97, 80], 'موتوسيكل شحن 6 فولت كهرباء MOTO RIDER M666-1 بلاستيك بيور ألوان', 4749, 6290, {}),
    ],
    9: [
        ([1, 18, 97, 80], 'عجلة معدن مقاس 16 سم ست أمان كرسي خلف مبطن', 3399, 3999, {}),
    ],
    10: [
        ([1, 18, 97, 80], 'عجلة بناتي معدن مقاس 20 كرسي خلفي وسبت أمامي فرامل أمامي وخلفي', 3400, 4520, {}),
    ],
    11: [
        ([1, 18, 97, 80], 'سيارة شحن Star Rider صوت وضوء بلوتوث بلاستيك ألوان بطارية', 2249, 3260, {}),
    ],
    12: [
        ([1, 18, 97, 80], 'سكوتر بلاستيك المبوجيني 3 عجلات صوت وضوء عجل عريض رابر', 1349, 1635, {}),
    ],
    13: [
        ([1, 18, 97, 80], 'عجلة تريو تانيك بلاستيك صوت وضوء', 1099, 1519, {}),
    ],
    14: [
        ([1, 18, 97, 80], 'زحافة Star Rider صوت بلاستيك ألوان', 999, 1452, {}),
    ],
    15: [
        ([1, 18, 97, 80], 'عجلة Balance بلاستيك موسيقية', 775, 1167, {}),
    ],
    16: [
        ([1, 18, 97, 80], 'لعبة عربية زحافة faster موسيقى بلاستيك بيور أشكال وألوان', 675, 1018, {}),
    ],
    17: [
        ([1, 18, 97, 80], 'لعبة عربية زحافة Buggy موسيقى مضيئة بلاستيك بيور أشكال وألوان', 449, 593, {}),
    ],
    18: [
        ([1, 18, 97, 80], 'لعبة زحليقة كبيرة 4 درجات بلاستيك أشكال وألوان', 719, 1107, {}),
    ],
    19: [
        ([1, 18, 97, 80], 'لعبة مرجيحة بلاستيك أشكال وألوان', 329, 543, {}),
    ],
    20: [
        ([1, 18, 97, 80], 'كرسي أطفال كبير بظهر بدون مسند بلاستيك بيور ألوان مختلفة', 299, 493, {}),
    ],
    21: [
        ([1, 18, 97, 80], 'لعبة 2 شخصية أونجرز بروجيكتور', 290, 397, {}),
    ],
    22: [
        ([1, 18, 97, 80], 'لعبة حصان هزاز لوكس كبير بلاستيك ألوان', 269, 443, {}),
    ],
}

def rows_for(page):
    out = []
    for i, (box, name, price, old, extra) in enumerate(PAGES[page], 1):
        r = {
            'id': 'raneen-ktn-p%02d-%02d' % (page, i),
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
