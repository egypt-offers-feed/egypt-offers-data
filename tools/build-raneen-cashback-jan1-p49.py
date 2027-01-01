#!/usr/bin/env python3
"""رنين كاش باك يناير — ص٤٩ (hazan / ALFA / dream / GEMYA) — ١ إلى ٦ يناير ٢٠٢٧."""
import json, sys

DIR = 'magazines/raneen/january-savings-cashback'
WEB = 'https://www.wowdeals.me/eg/raneen/catalogs/january-savings-cashback'
START, END = '2027-01-01', '2027-01-06'
DATETEXT = 'عروض يناير — الأدوات المنزلية — من ١ حتى ٦ يناير ٢٠٢٧ — في جميع فروع رنين'
FLYER = 'عروض يناير — أدوات منزلية'
CAT = 'منزل وأجهزة'

# (box, name, size, sizeValue, sizeUnit, packCount, price, old, note)
P49 = [
    ([67.5, 18.0, 32.0, 18.8], 'طقم جرانيت مستدير ٩ قطع', '٩ قطع', 9, 'pcs', 9, 5499.0, 6695.0,
     'hazan — موديل كوري · حلل مقاس (18-20-24-32) سم · + مقلاة ووك 30 سم · 2 ماست هدية · ألوان'),
    ([33.5, 18.0, 32.0, 18.8], 'طقم جرانيت مستدير ١١ قطعة', '١١ قطعة', 11, 'pcs', 11, 6999.0, 8425.0,
     'hazan — موديل كوري · 4 حلل (18-20-24-32) سم · + طاجن 36 سم · + جريل 30 سم · + مقلاة غويطة 30 سم · 2 ماست هدية · ألوان'),
    ([0.5, 18.0, 31.0, 18.8], 'طقم جرانيت ١٣ قطعة', '١٣ قطعة', 13, 'pcs', 13, 7499.0, 10040.0,
     'hazan — حلة 36 سم + طاجن 32+24+20+18 سم + جريل 30 سم + مقلاة غويطة 30 سم + مقلاة 26 سم + مقلاة كريب 26 سم'),
    ([67.5, 37.0, 32.0, 19.6], 'طقم أدوات مائدة ٨٦ قطعة ستانلس شنطة خشب أشكال', '٨٦ قطعة', 86, 'pcs', 86, 3999.0, 4555.0,
     'hazan — ستانلس في شنطة خشب — أشكال'),
    ([33.5, 37.0, 32.0, 19.6], 'طقم جرانيت مستدير ٩ قطع', '٩ قطع', 9, 'pcs', 9, 5399.0, 6560.0,
     'hazan — موديل كوري · حلل (18-20-24-32) سم + جريل 30 سم + 2 ماست هدية (كارت تاني بنفس الوصف وتصميم مختلف)'),
    ([0.5, 37.0, 31.0, 19.6], 'طقم جرانيت ١٠ قطع', '١٠ قطع', 10, 'pcs', 10, 5999.0, 7425.0,
     'hazan — موديل كوري · 4 حلل (18-20-24-32) سم + جريل 30 سم + مقلاة 26 سم + 2 ماست هدية'),
    ([67.5, 56.6, 32.0, 18.4], 'طقم عشاء أركوبال ٤٢ قطعة برادا أشكال مختلفة', '٤٢ قطعة', 42, 'pcs', 42, 899.0, 1163.0,
     'dream — برادا - أشكال مختلفة'),
    ([33.5, 56.6, 32.0, 18.4], 'دبل جريل جرانيت يد بكاليت', '٣٦ سم', 36, 'cm', 1, 999.0, 1288.0,
     'ALFA — مقاس 36 - ألوان'),
    ([0.5, 56.6, 31.0, 18.4], 'طقم جرانيت مشكل ١١ قطعة', '١١ قطعة', 11, 'pcs', 11, 3499.0, 4165.0,
     'ALFA — داي كاست · 4 حلل (18-20-24-28) + مقلاة ووك 28 + 2 قطعة توزيع سيليكون - ألوان'),
    ([67.5, 75.4, 32.0, 19.4], 'طقم أدوات تقطيع سيراميك ٦ قطع ٥ أدوات تقطيع + ستاند أيروبيك هدية', '٦ قطع', 6, 'pcs', 6, 1199.0, 1418.0,
     'dream — 5 أدوات تقطيع + ستاند أيروبيك هدية'),
    ([33.5, 75.4, 32.0, 19.4], 'طقم أدوات مائدة ٨٦ قطعة ستانلس مدهب/فضي', '٨٦ قطعة', 86, 'pcs', 86, 999.0, 1378.0,
     'dream — ستانلس - مدهب / فضي'),
    ([0.5, 75.4, 31.0, 19.4], 'طقم أركوبيركس ٥٨ قطعة', '٥٨ قطعة', 58, 'pcs', 58, 5499.0, 6360.0,
     'GEMYA — 6 طبق 10.5 سم + 6 بولة 8 سم + 6 طبق 7.5 سم + 6 بولة 5.25 سم + 6 فنجان شاي بالطبق + 6 فنجان قهوة بالطبق + بولة شورية كبيرة بالغطاء + طبق 14 سم + طبق 12 سم + بولة 9 سم'),
]


def rows():
    out = []
    for i, (box, name, size, sv, su, pack, price, old, note) in enumerate(P49, 1):
        out.append({
            'store': 'رنين', 'name': name, 'price': price, 'oldPrice': old,
            'startDate': START, 'endDate': END, 'dateText': DATETEXT, 'endType': 'date',
            'category': CAT, 'image': '', 'size': size, 'alsoAt': [],
            'srcPage': DIR + '/p49', 'flyerFile': DIR + '/p49.jpg',
            'srcBox': box, 'pageNo': 49, 'srcWeb': WEB,
            'id': 'raneen-cb1-p49-%02d' % i, 'flyer': FLYER,
            'namePrinted': '', 'printedDiscount': None, 'printedSavings': None,
            'sizeNote': note, 'packCount': pack,
            'sizeValue': float(sv), 'sizeUnit': su,
            'unitBasis': 'قطعة', 'unitType': 'عدد',
            'unitPrice': round(price / (pack if su == 'pcs' else 1), 2),
            'discountCalc': round((old - price) / old * 100, 1),
        })
    return out


if __name__ == '__main__':
    new = rows()
    if '--apply' in sys.argv:
        data = json.load(open('offers.json', encoding='utf-8'))
        have = {r['id'] for r in data}
        for r in new:
            assert r['id'] not in have, r['id']
        data.extend(new)
        open('offers.json', 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied', len(new), 'total', len(data))
    else:
        for r in new:
            print(r['id'], r['name'][:55], r['price'], '/', r['oldPrice'], '| unit', r['unitPrice'])
