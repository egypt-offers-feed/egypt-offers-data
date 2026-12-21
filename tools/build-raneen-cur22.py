#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""raneen/curtains-home-furnishings: 33 new rows on 45 pages (p01 cover).

عروض المفروشات و الستائر — ٢٢ و ٢٣ ديسمبر ٢٠٢٦، جميع الفروع.
ص١ غلاف، ص٢ بانر قسيمة (اشتري بـ٥٠٠٠ و احصل على ١٢٥٠)، ص٥ بانر خصم ٢٥٪ على الستائر — مش صفوف.
الاسم و المقاس بالنص المطبوع بالحرف، مفيش جمع أرقام و مفيش اختراع سعر أو تاريخ.

التقاطع مع كتالوجات رنين المنشورة (قاعدة main 21 Dec 10:10):
  • ٨ صفوف في الكتالوج ده هي نفس منتجات كتالوج المفروشات ٢٠ ديسمبر (raneen-htc20) بنفس السعر
    و المقاس، و تاريخه كان ٢٠–٢١ ديسمبر. تاريخ النهاردة أطول (لحد ٢٣) → **اتحدّث الصف الموجود
    بالتواريخ الجديدة** بدل ما يتضاف صف تاني. الصفوف: p04, p12, p17, p23, p26, p28, p33, p42.
  • «ستارة كتان سادة» (htc20-p42): السعر المشطوب على كتالوج النهاردة ٧٥٨ مش ٧٣٨ → اتحدّث
    السعر المشطوب مع التواريخ.
  • «بطانية مورانو طبقة واحدة» (raneen-28272-p02-08) تاريخه أصلاً ١٧–٢٣ ديسمبر (أطول) → متلمسش،
    و صف الكتالوج ده (ص١١) اتشال.
الباقي ٣٣ صف جديد.

الأطقم (٣/٤/٦ قطع) ليها sizeValue بعدد القطع و سعر الوحدة للقطعة.
أطقم الفوط ص٣ و ص٣٦ و ص٣٧ و ص٣٤ (مقاس بالمقاسات ٥٠×٩٠ / ٥٠×١٠٠ / ٨٠×٤٠+٢×٤٠×٤٠) من غير سعر وحدة:
الحراس بيقرأوا «٥٠×٩٠» على إنه باك، و هو مقاس، فسايبها من غير sizeValue.
الوزن المطبوع (جرام/كيلو) وزن المنتج مش أساس بيع، فمفيش سعر وحدة عليه.
"""
import json, os, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = 'curtains-home-furnishings'
DIR = 'magazines/raneen/' + SLUG
URL = 'https://www.wowdeals.me/eg/raneen/catalogs/curtains-home-furnishings'
START, END = '2026-12-22', '2026-12-23'
DATETEXT = 'عروض المفروشات و الستائر — ٢٢ و ٢٣ ديسمبر ٢٠٢٦'
CAT = 'منزل وأجهزة'
BOX = [0.5, 6.0, 99.0, 92.0]

# (page, name, price, oldPrice, size, pieces)
ROWS = [(3, 'طقم فوط 3 قطع', 129, 177, 'ألوان - مقاس 50×90 سم', None),
 (4, 'دفاية قطيفة سادة', 179, 247, 'ألوان - مقاس 210×220 سم', None),
 (6, 'بطانية مورانو مبراج 2 طبقة', 1899, 2380, 'سادة × مطبوع - وجه حفر - ألوان - مقاس 220 × 240 سم - وزن 6800 جرام', None),
 (7, 'طقم لحاف فرو سادة حفر 3 قطع', 1699, 2199, 'لحاف 240×240 سم + 2 خدادية 60×80 سم', 3),
 (8, 'طقم بطانية قطعتين', 1699, 2029, 'شبابي / أطفالي - طبقة واحدة - رسومات و ألوان - مقاس 180×240 سم - بوزن 5300 جرام تقريبًا', 2),
 (9, 'بطانية سادة زجزاج طبقتين MORANO', 1499, 1729, 'ألوان - مقاس 220×240 سم - وزن 5000 جرام', None),
 (10, 'طقم بطانية قطيفة قطعتين MORANO', 1299, 1555, 'شبابي سادة و مطبوع - مقاس 180×240 سم - وزن 4000 جرام تقريبًا', 2),
 (12, 'دفاية مورانو قطيفة سادة', 759, 893, 'ألوان - مقاس 220×240 سم - موديل كلود لاش', None),
 (14, 'بطانية طبقة واحدة', 799, 968, 'مقاس 220×240 سم - رسومات و ألوان - وزن 3 كيلو تقريبًا', None),
 (15, 'طقم ملاية قطن مطبوع 4 قطع', 659, 818, 'رسومات و ألوان ملاية مقاس 240×240 سم + مخدة مقاس 45×160 سم + 2 خدادية مقاس 55×75 سم', 4),
 (16, 'لحاف مورانو مايكروفايبر', 649, 793, 'موديل madrid - مقاس 200×240 سم - رسومات و ألوان', None),
 (18, 'دفاية مورانو قطيفة سادة', 519, 723, 'ألوان - مقاس 220 × 240 سم - موديل فيليفيت - وزن 1500 جرام تقريبًا - قطعة واحدة', None),
 (19, 'طقم ملاية قطن مطبوع 4 قطع', 429, 629, 'رسومات و ألوان ملاية مقاس 240×240 سم + مخدة مقاس 45×160 سم + 2 خدادية مقاس 55×75 سم', 4),
 (21, 'طقم ملاية مطرز 4 قطع', 369, 478, 'ألوان - ملاية مقاس 240 × 230 سم + 2 خدادية مقاس 60 × 75 + مخدة مقاس 45 × 150 سم', 4),
 (22, 'بطانية فرو ألوان سادة SARATOGA', 349, 449, 'مقاس 210×240 سم - بوزن 1500 جرام تقريبًا', None),
 (23, 'كوفريتة قطن بيكا مطبوع', 349, 479, 'رسومات و ألوان - مقاس 210×240 سم - قطعة واحدة', None),
 (24, 'طقم مفارش سوفت 3 قطع', 329, 503, 'مفارش مقاس 220×230 سم + 2 خدادية مقاس 55×70 سم', 3),
 (25, 'خدادية طبية ALMARMOUN', 289, 367, 'مقاس 50 × 70 سم - وزن 1000 جرام تقريبًا', None),
 (27, 'دفاية قطيفة سادة', 259, 349, 'ألوان - مقاس 220×240 سم - وزن 1050 جرام تقريبًا - قطعة واحدة', None),
 (28, 'دفاية قطيفة سادة', 209, 277, 'ألوان - مقاس 210×210 سم', None),
 (31, 'خدادية فايبر كابتونيه aldora', 169, 222, 'مقاس 50 × 70 سم - وزن 1500 جرام تقريبًا', None),
 (33, 'طقم غطاء أتريه 4 قطع', 799, 1003, 'قطيفة - 2 غطاء كنبة + 2 غطاء كرسي', 4),
 (34, 'طقم مفرش 3 قطع M GROUP', 339, 458, 'تل مطرز كتان - ( مفرش 80×40 + 2 مفرش 40×40 سم)', None),
 (35, 'مشاية شانيلا', 109, 152, 'مقاس 70 × 200 سم - رسومات و ألوان', None),
 (36, 'طقم فوط قطن جاكار 4 قطع', 799, 1048, 'ألوان - مقاس 50×100 سم', None),
 (37, 'طقم فوط قطن 3 قطع', 329, 443, 'ألوان - مقاس 50×100 سم', None),
 (38, 'بشكير قطن', 119, 167, 'سادة - مقاس 70 × 140 سم - ألوان', None),
 (39, 'فوطة قطن', 119, 149, 'سادة كنار جاكار - مقاس 50 × 90 سم', None),
 (40, 'ستارة تريجر سادة', 399, 688, 'حلقات - ألوان - مقاس 1.30×2.5 متر', None),
 (42, 'ستارة شانيليا مربعات', 299, 538, 'سادة - مقاس 135×250 سم', None),
 (43, 'ستارة كتان سادة 5 كنار', 299, 618, 'حلقات - مقاس 135×250 سم', None),
 (44, 'ستارة حمام سادة', 269, 498, 'ألوان - حلقات - 200×200 سم', None),
 (45, 'ستارة شانيليا', 319, 588, 'مقاس 135 × 250 سم', None)]

# (id, newOldPrice or None) — صفوف موجودة بتتحدّث بالتواريخ الجديدة لأن تاريخها أقصر
UPDATES = [('raneen-htc20-p04', None), ('raneen-htc20-p12', None), ('raneen-htc20-p17', None), ('raneen-htc20-p23', None), ('raneen-htc20-p26', None), ('raneen-htc20-p28', None), ('raneen-htc20-p33', None), ('raneen-htc20-p42', 758.0)]


def build():
    out = []
    for (page, name, price, old, size, pcs) in ROWS:
        price = float(price); old = float(old)
        row = {
            'id': 'raneen-cur22-p%02d' % page,
            'store': 'رنين',
            'name': name,
            'price': price,
            'oldPrice': old,
            'startDate': START,
            'endDate': END,
            'dateText': DATETEXT,
            'endType': 'date',
            'category': CAT,
            'image': '',
            'size': size,
            'sizeValue': None,
            'sizeUnit': None,
            'unitBasis': '',
            'unitType': '',
            'unitPrice': None,
            'packCount': None,
            'alsoAt': [],
            'srcPage': 'raneen/%s/p%02d' % (SLUG, page),
            'pageNo': page,
            'flyerFile': '%s/p%02d.jpg' % (DIR, page),
            'srcBox': list(BOX),
            'srcWeb': URL,
            'spec': size,
            'qtyText': '',
            'qtyBasis': 'name',
            'pricePerPiece': price,
            'availabilityNote': None,
            'branchNote': 'جميع الفروع',
            'discountCalc': round((old - price) * 100.0 / old, 1),
        }
        if pcs:
            row['sizeValue'] = float(pcs)
            row['sizeUnit'] = 'pcs'
            row['unitBasis'] = 'قطعة'
            row['unitType'] = 'عدد'
            row['unitPrice'] = round(price / pcs, 2)
            row['pricePerPiece'] = row['unitPrice']
        out.append(row)
    return out


def main():
    rows = build()
    if '--apply' in sys.argv:
        p = os.path.join(HERE, 'offers.json')
        offers = json.load(open(p, encoding='utf-8'))
        offers = [o for o in offers if not str(o.get('id', '')).startswith('raneen-cur22-')]
        byid = {o['id']: o for o in offers}
        for rid, newold in UPDATES:
            r = byid.get(rid)
            if r is None:
                raise SystemExit('missing update target ' + rid)
            r['startDate'] = START
            r['endDate'] = END
            r['dateText'] = DATETEXT
            if newold:
                r['oldPrice'] = float(newold)
                r['discountCalc'] = round((float(newold) - r['price']) * 100.0 / float(newold), 1)
        offers.extend(rows)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(offers, ensure_ascii=False, separators=(',', ':')))
        ip = os.path.join(HERE, 'magazines', 'index.json')
        raw = open(ip, encoding='utf-8').read()
        key = 'raneen/' + SLUG
        if key not in raw:
            entry = (' "%s": {\n'
                     '  "dir": "%s",\n  "pages": 45,\n  "cover": "p01.jpg",\n'
                     '  "start": "2026-12-22",\n  "end": "2026-12-23",\n'
                     '  "srcWeb": "%s",\n  "store": "رنين"\n },\n') % (key, DIR, URL)
            i = raw.rstrip().rfind('}')
            new = raw[:i].rstrip() + ',\n' + entry.rstrip().rstrip(',') + '\n}\n'
            json.loads(new)
            open(ip, 'w', encoding='utf-8').write(new)
        print('applied rows %d updates %d total offers %d' % (len(rows), len(UPDATES), len(offers)), file=sys.stderr)
    else:
        print(json.dumps(rows, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    main()
