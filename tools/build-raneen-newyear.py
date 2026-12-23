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
CAT_BED = 'مفروشات'
CAT_ELEC = 'إلكترونيات'
CAT_HOME = 'منزل وأجهزة'
CATEGORIES = {3: CAT_BED, 4: CAT_ELEC, 5: CAT_ELEC, 6: CAT_HOME}
SS = 'ستانلس ستيل 18/10'

# page -> list of (box, name, price, oldPrice, extra)
# extra keys: packCount, size, sizeNote, promoNote
PAGES = {
    2: [
        ([2, 26, 48, 13], 'زينوكس طقم حلل الترا ٨ قطع ' + SS, 6299, 8500, {'packCount': 8}),
        ([50, 29, 49, 10], 'زينوكس حلة كلاسيك ٤٠ سم ' + SS, 2899, 3900, {'size': '40 سم'}),
        ([2, 41, 33, 10], 'زينوكس حلة ضغط مانيوال ١٢ لتر', 2099, 2900, {'size': '12 لتر'}),
        ([34, 41, 65, 10], 'زينوكس حلة رويال ٢٠ قطعة ' + SS, 5449, 7300, {'packCount': 20}),
        ([2, 53, 47, 11], 'زينوكس طقم حلل رويال ١٠ قطع ' + SS, 5799, 7800, {'packCount': 10}),
        ([50, 53, 49, 11], 'زينوكس طقم حلل كلاسيك ١٣ قطعة ' + SS, 6399, 8700, {'packCount': 13}),
        ([2, 66, 47, 10], 'زينوكس طقم حلل سمارت ١٠ قطع ' + SS, 4599, 6200, {'packCount': 10}),
        ([50, 66, 49, 10], 'زينوكس طقم حلل كلاسيك ١٠ قطع ' + SS, 6499, 8800, {'packCount': 10}),
        ([2, 78, 47, 13], 'زينوكس طقم حلل كيرفي ١٠ قطع ' + SS, 6049, 8200, {'packCount': 10}),
        ([50, 78, 49, 13], 'زينوكس طقم حلل سيفارت ١٠ قطع ' + SS, 3549, 4800, {'packCount': 10}),
    ],
    3: [
        ([1, 16.5, 32, 15.5], 'طقم ملاية قطن مطرز ٤ قطع Vanilia بنفسجي — ملاية ٢٦٠×٢٤٠ سم + ٢ خدادية ٥٥×٧٥ سم + مخدة ١٥٥×٤٥ سم', 939, 1099, {'packCount': 4}),
        ([34, 16.5, 32, 15.5], 'طقم ملاية قطن مطرز ٤ قطع Vanilia روز — ملاية ٢٦٠×٢٤٠ سم + ٢ خدادية ٥٥×٧٥ سم + مخدة ١٥٥×٤٥ سم', 949, 1129, {'packCount': 4}),
        ([67, 16.5, 32, 15.5], 'طقم ملاية أستك مطبوع ٤ قطع Barie — ملاية ٢٠٠×١٨٠ سم + ٢ خدادية ٥٥×٧٥ سم + مخدة ١٧٥×٤٥ سم', 599, 729, {'packCount': 4}),
        ([1, 33, 32, 21], 'طقم ملاية قطن مطبوع ٤ قطع Barie أزهار — ملاية ٢٦٠×٢٤٠ سم + ٢ خدادية ٥٥×٧٥ سم + مخدة ١٧٥×٤٥ سم', 649, 799, {'packCount': 4}),
        ([34, 33, 32, 21], 'طقم ملاية قطن مطبوع ٤ قطع Barie نقشة رمادية — ملاية ٢٦٠×٢٤٠ سم + ٢ خدادية ٥٥×٧٥ سم + مخدة ١٧٥×٤٥ سم', 799, 949, {'packCount': 4}),
        ([67, 33, 32, 21], 'طقم ملاية قطن مطبوع جرانيش ٤ قطع Barie روز — ملاية ٢٦٠×٢٤٠ سم + ٢ خدادية ٥٥×٧٥ سم + مخدة ١٧٥×٤٥ سم', 919, 1099, {'packCount': 4}),
        ([1, 56, 32, 18], 'طقم كوفرتة قطن سادة ٣ قطع Tabwak — كوفرتة ٢٤٠×٢٤٠ سم + ٢ خدادية ٥٥×٧٥ سم', 999, 1229, {'packCount': 3}),
        ([34, 56, 32, 18], 'طقم لحاف مايكروفايبر ٣ قطع Lele — لحاف ٢٣٠×٢٤٠ سم + ٢ خدادية ٥٥×٧٥ سم', 949, 1203, {'packCount': 3}),
        ([67, 56, 32, 18], 'طقم لحاف مايكروفايبر ٣ قطع MORANO — لحاف ٢٣٠×٢٥٠ سم + ٢ خدادية ٥٠×٧٠ سم', 1579, 1795, {'packCount': 3}),
        ([1, 73.5, 32, 21], 'طقم لحاف فرو سادة حفر ٣ قطع WHITE GOLD — لحاف ٢٤٠×٢٤٠ سم + ٢ خدادية ٦٠×٨٠ سم', 1799, 2199, {'packCount': 3}),
        ([34, 73.5, 32, 21], 'طقم لحاف قطيفة سادة حفر ٤ قطع — لحاف ٢٤٠×٢٥٠ سم + ٢ خدادية ٥٥×٧٥ سم + كوشن ٤٥×٤٥ سم', 2599, 3129, {'packCount': 4}),
        ([67, 73.5, 32, 21], 'طقم لحاف قطيفة سادة حفر ٤ قطع — لحاف ٢٦٠×٢٤٠ سم + ٢ خدادية ٥٥×٧٥ سم + كوشن ٤٥×٤٥ سم', 2799, 3099, {'packCount': 4}),
    ],
    4: [
        ([1, 16.5, 32, 22], 'LG شاشة 65 بوصة 4K UHD AI Smart — سماعات وريسيفر وريموت ماجيك', 28999, 29299, {'size': '65 بوصة', 'promoNote': 'ضمان سنتين'}),
        ([34, 16.5, 32, 22], 'LG شاشة 55 بوصة 4K UHD AI Smart — سماعات وريسيفر وريموت ماجيك', 23999, 24249, {'size': '55 بوصة', 'promoNote': 'ضمان سنتين'}),
        ([67, 16.5, 32, 22], 'LG شاشة 43 بوصة 4K UHD AI Smart — سماعات وريسيفر وريموت ماجيك', 16899, 17449, {'size': '43 بوصة', 'promoNote': 'ضمان سنتين'}),
        ([1, 39.5, 32, 26], 'TOSHIBA شاشة 55 بوصة 4K Smart فريم ليس — ريسيفر', 19999, 20849, {'size': '55 بوصة', 'promoNote': 'ضمان سنتين'}),
        ([34, 39.5, 32, 26], 'SAMSUNG شاشة 43 بوصة FHD Smart — ريسيفر', 15499, 16749, {'size': '43 بوصة', 'promoNote': 'ضمان سنتين'}),
        ([67, 39.5, 32, 26], 'SAMSUNG شاشة 32 بوصة HD Smart — ريسيفر', 9199, 10379, {'size': '32 بوصة', 'promoNote': 'ضمان سنتين'}),
        ([1, 66.5, 32, 26.5], 'Xiaomi MI شاشة 55 بوصة QLED Google TV', 20888, 23049, {'size': '55 بوصة', 'promoNote': 'ضمان سنتين'}),
        ([34, 66.5, 32, 26.5], 'Xiaomi MI شاشة 43 بوصة FHD Smart', 11888, 12329, {'size': '43 بوصة', 'promoNote': 'ضمان سنتين'}),
        ([67, 66.5, 32, 26.5], 'TAC شاشة 50 بوصة UHD Smart — ريسيفر', 14888, 15149, {'size': '50 بوصة', 'promoNote': 'ضمان سنتين'}),
    ],
    5: [
        ([1, 16.5, 32, 22], 'FRESH شاشة 55 بوصة Smart UHD فريم ليس', 20499, 21649, {'size': '55 بوصة', 'promoNote': 'ضمان سنتين'}),
        ([34, 16.5, 32, 22], 'FRESH شاشة 50 بوصة Smart UHD Google', 16888, 17649, {'size': '50 بوصة', 'promoNote': 'ضمان سنتين'}),
        ([67, 16.5, 32, 22], 'FRESH شاشة 43 بوصة Smart FHD', 12999, 13479, {'size': '43 بوصة', 'promoNote': 'ضمان سنتين'}),
        ([1, 39.5, 32, 26], 'HYUNDAI شاشة 55 بوصة Smart UHD فريم ليس ماجيك ريموت', 18449, 19549, {'size': '55 بوصة', 'promoNote': 'ضمان سنتين'}),
        ([34, 39.5, 32, 26], 'HYUNDAI شاشة 50 بوصة Smart UHD فريم ليس ماجيك ريموت', 15949, 16849, {'size': '50 بوصة', 'promoNote': 'ضمان سنتين'}),
        ([67, 39.5, 32, 26], 'ATA شاشة 40 بوصة Smart FHD فريم ليس', 8888, 10229, {'size': '40 بوصة', 'promoNote': 'ضمان سنتين'}),
        ([1, 66.5, 32, 26.5], 'SARY شاشة 32 بوصة HD فريم ليس', 5199, 5724, {'size': '32 بوصة', 'promoNote': 'ضمان سنتين'}),
        ([34, 66.5, 32, 26.5], 'Synix شاشة 32 بوصة HD ريسيفر فريم ليس', 4888, 5074, {'size': '32 بوصة', 'promoNote': 'ضمان سنتين'}),
        ([67, 66.5, 32, 26.5], 'SKYline شاشة 32 بوصة HD', 4499, 4919, {'size': '32 بوصة', 'promoNote': 'ضمان سنتين'}),
    ],
    6: [
        ([1, 14.8, 12, 7.7], 'unionaire تلاجة 2 باب 280 لتر', 10999, None, {'size': '280 لتر', 'promoNote': 'ضمان 10 سنوات'}),
        ([1, 22.5, 32, 11], 'unionaire تلاجة 2 باب 350 لتر ديفروست ديجيتال زجاج أسود', 13799, 14629, {'size': '350 لتر', 'promoNote': 'ضمان 10 سنوات'}),
        ([34, 14.8, 12, 7.7], 'beko تلاجة 2 باب 400 لتر', 16999, None, {'size': '400 لتر', 'promoNote': 'ضمان 10 سنوات'}),
        ([34, 22.5, 32, 11], 'beko تلاجة 2 باب 438 لتر ديفروست', 18799, 19599, {'size': '438 لتر', 'promoNote': 'ضمان 10 سنوات'}),
        ([67, 14.5, 32, 19], 'unionaire تلاجة 2 باب أمريكول كومبي 370 لتر مفيض داخلي شاشة أوتاوت ميكانيكال', 19189, 20299, {'size': '370 لتر', 'promoNote': 'ضمان 10 سنوات'}),
        ([1, 34.5, 32, 20], 'تلاجة 2 باب نوفروست سوانت 370 لتر مفيض جانبي', 23399, 23789, {'size': '370 لتر', 'promoNote': 'ضمان 10 سنوات'}),
        ([34, 34.5, 32, 20], 'White Whale تلاجة 2 باب نوفروست 430 لتر ستانلس ستيل', 21499, 22095, {'size': '430 لتر', 'promoNote': 'ضمان 10 سنوات'}),
        ([67, 34.5, 32, 20], 'FRESH تلاجة 2 باب نوفروست ميكانيكال أسود مطا 329 لتر', 19599, 20149, {'size': '329 لتر', 'promoNote': 'ضمان 10 سنوات'}),
        ([1, 55, 32, 20], 'ZANUSSI تلاجة 2 باب نوفروست 463 لتر تحكم ديجيتال إنفرتر', 27599, 27890, {'size': '463 لتر', 'promoNote': 'ضمان 10 سنوات'}),
        ([34, 55, 32, 20], 'FRESH تلاجة 2 باب 471 لتر ديجيتال', 27999, 29299, {'size': '471 لتر', 'promoNote': 'ضمان 10 سنوات'}),
        ([67, 55, 32, 20], 'unionaire تلاجة 2 باب نوفروست 505 لتر إنفرار شاشة ديجيتال تاتش بلوتوث باب زجاج ماكس كول أسود', 29599, 30129, {'size': '505 لتر', 'promoNote': 'ضمان 10 سنوات'}),
        ([1, 75.5, 32, 20], 'FRESH ديب فريزر أفقي دي فروست سيلفر اكسترا ماتريكس', 10899, 11229, {'promoNote': 'ضمان 5 سنوات'}),
        ([34, 75.5, 32, 20], 'unionaire ديب فريزر رأسي 6 درج نوفروست', 18799, 19389, {'promoNote': 'ضمان 10 سنوات'}),
        ([67, 75.5, 32, 20], 'unionaire ديب فريزر رأسي 5 درج ديجيتال تاتش أسود إنفرار', 18499, 19249, {'promoNote': 'ضمان 10 سنوات'}),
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
            'category': CATEGORIES.get(page, CAT),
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
