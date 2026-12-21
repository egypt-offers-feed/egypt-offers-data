#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""raneen/bags-offers: 34 rows on 45 pages (p01 cover).

عروض الشنط — ٢٢ و ٢٣ ديسمبر ٢٠٢٦، جميع الفروع.
٤٩ صف اتقروا من الكتالوج، اتشال منهم:
  • ١٥ صف ليهم نفس المنتج بنفس السعر القديم و الجديد و المقاس في
    raneen/kids-toys-bags-offers (قرار main 21 Dec 10:10 — القاعدة: صف واحد).
  • ٣ صفوف ص٩ (نفس ترولي ص٨ بلون تاني) و صف ص٣٥ (ROVER هاند باج جلد مربعات = ص٣٤).
الباقي ٣٤ صف.
الاسم و المقاس بالنص المطبوع بالحرف، مفيش جمع أرقام و مفيش اختراع سعر أو تاريخ.
الشنط مفردة (قطعة واحدة) فمفيش سعر وحدة؛ المقاسات بالبوصة/سم بُعد مش كمية.
"""
import json, os, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = 'bags-offers'
DIR = 'magazines/raneen/' + SLUG
URL = 'https://www.wowdeals.me/eg/raneen/catalogs/bags-offers'
START, END = '2026-12-22', '2026-12-23'
DATETEXT = 'عروض الشنط — ٢٢ و ٢٣ ديسمبر ٢٠٢٦'
CAT = 'منزل وأجهزة'
FULL = [0.5, 6.0, 99.0, 92.0]
HALF_L = [0.5, 25.0, 48.5, 74.0]
HALF_R = [51.0, 25.0, 48.0, 74.0]
C1 = [0.5, 25.0, 32.0, 74.0]
C2 = [33.5, 25.0, 32.0, 74.0]
C3 = [66.5, 25.0, 32.0, 74.0]

# (page, tile, name, price, oldPrice, size, box)
ROWS = [
 (2, 0, 'شنطة كتف بيتش باج Lupo bianco', 899, 1143, 'لون روز - 3 سوستة - مقاس 38 × 65 سم', FULL),
 (4, 0, 'شنطة لاب توب Pro Bange', 799, 1048, 'مقاس 47×30 سم + مخرج USB', FULL),
 (5, 0, 'شنطة يد', 349, 443, '2 سوستة - مقاس 23×13 سم - أشكال مختلفة', FULL),
 (8, 0, 'شنطة ترولي سيليكون ART ROCK BAG', 1349, 1975, 'مقاس 28 بوصة', C1),
 (8, 1, 'شنطة ترولي سيليكون ART ROCK BAG', 1175, 1750, 'مقاس 24 بوصة', C2),
 (8, 2, 'شنطة ترولي سيليكون ART ROCK BAG', 475, 693, 'مقاس 20 بوصة', C3),
 (10, 0, 'شنطة سفر ترولي Three M', 1599, 2120, '٢٠ بوصة - ووتربروف - ٤ سوسة - ألوان مختلفة', FULL),
 (11, 0, 'شنطة لاب توب Lupo bianco', 1275, 1605, 'مقاس ١٧ بوصة - أكس دريفت', FULL),
 (12, 0, 'شنطة لاب توب Grand Bange', 999, 1243, 'مقاس ٤٧×٣٥ سم - ووتربروف - مخرج USB - ألوان مختلفة', FULL),
 (13, 0, 'شنطة لاب توب اكس جير Lupo bianco', 999, 1293, 'مقاس ١٧ بوصة', FULL),
 (14, 0, 'شنطة لاب توب مالتي بوكيت Lupo bianco', 975, 1243, 'مقاس ١٧ بوصة', FULL),
 (16, 0, 'شنطة لاب توب Mega Bange', 799, 1048, 'مقاس ٤٠×٢٩ سم', FULL),
 (17, 0, 'شنطة لاب توب Lupo bianco', 775, 958, 'مقاس ١٦ بوصة - أسينشالز', FULL),
 (19, 0, 'شنطة لاب توب Casual Meinaili', 675, 843, 'مقاس ٣٧×٢٥ سم + مخرج USB - ووتربروف - ألوان مختلفة', FULL),
 (20, 0, 'شنطة لاب توب أكسفورد BLACK Art Rock Bag', 649, 843, 'مبطنة - ١٨ بوصة - ألوان مختلفة', FULL),
 (21, 0, 'شنطة لاب توب Classic Bange', 649, 843, 'مقاس ٤٢ × ٢٨ سم - ووتربروف - ألوان مختلفة - مخرج USB', FULL),
 (22, 0, 'شنطة لاب توب Lupo bianco', 449, 568, 'ميني لوبو - مقاس ١٦ بوصة', FULL),
 (23, 0, 'شنطة لاب توب ووتربروف Cairo Way', 299, 387, 'مقاس ١٨ بوصة - لون أسود - 3 سوستة', FULL),
 (24, 0, 'شنطة مدرسية موباج Three M', 799, 958, 'مقاس ١٩ بوصة + بوك', FULL),
 (25, 0, 'شنطة مدرسية 3D', 449, 618, 'مقاس ١٤ بوصة', FULL),
 (26, 0, 'شنطة مدرسية شكل بارز', 449, 568, 'مقاس ٣١ × ٢٦ سم + بوك - أشكال و ألوان', FULL),
 (27, 0, 'شنطة مدرسية BG BANGE', 349, 493, 'مقاس ١٦ بوصة + بوك', FULL),
 (29, 0, 'شنطة مدرسية BG BANGE', 275, 327, 'مقاس ٤١×٣٣ سم - أشكال و ألوان مختلفة - ووتربروف', FULL),
 (31, 0, 'شنطة حضانة BG BANGE', 275, 387, 'مقاس ١٤ بوصة + بوك', FULL),
 (33, 0, 'شنطة حضانة Gharibo Bags', 149, 267, 'مقاس ١٣ بوصة موديلات و رسومات', FULL),
 (34, 0, 'شنطة هاند باج ROVER Lupo bianco', 799, 1008, 'جلد - مقاس ٦٠×٢٨×٤٠ سم', FULL),
 (36, 0, 'شنطة يد هامر جاجوارد Lupo bianco', 799, 1008, '٤ سوستة - مقاس ٣٢×١٣ سم', FULL),
 (37, 0, 'شنطة رحالة AW', 599, 768, 'مقاس ٥٥×٣٤ سم - أشكال و ألوان مختلفة', FULL),
 (38, 0, 'شنطة رحالة CAT مشروز Art Rock Bag', 499, 663, '٢٢ بوصة - مبطنة - أشكال و ألوان مختلفة', FULL),
 (39, 0, 'شنطة رحالة Star', 375, 493, '٢٦ بوصة - سوستة توسيع - ألوان', FULL),
 (40, 0, 'شنطة رحالة Star', 299, 387, 'مقاس ٥٢×٣٢ سم', FULL),
 (42, 0, 'شنطة كروس Kingsun BG BANGE', 499, 618, 'مقاس ٣٣ × ٢٠ سم - مخرج USB', FULL),
 (44, 0, 'شنطة تخزين', 225, 322, '١ سوستة - مقاس ٧٢×٥٨×٢٨ سم - ٢ يد', FULL),
 (45, 0, 'شنطة وسط حزام Cairo Way', 99, 137, 'ووتربروف - مقاس ١٧×٢٧ سم', FULL),
]


def build():
    out = []
    for (page, tile, name, price, old, size, box) in ROWS:
        price = float(price); old = float(old)
        rid = 'raneen-bags22-p%02d' % page + (('-%d' % (tile + 1)) if tile else '')
        out.append({
            'id': rid,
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
            'srcBox': list(box),
            'srcWeb': URL,
            'spec': size,
            'qtyText': '',
            'qtyBasis': 'name',
            'pricePerPiece': price,
            'availabilityNote': None,
            'branchNote': 'جميع الفروع',
            'discountCalc': round((old - price) * 100.0 / old, 1),
        })
    return out


def main():
    rows = build()
    if '--apply' in sys.argv:
        p = os.path.join(HERE, 'offers.json')
        offers = json.load(open(p, encoding='utf-8'))
        offers = [o for o in offers if not str(o.get('id', '')).startswith('raneen-bags22-')]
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
        print('applied rows %d total offers %d' % (len(rows), len(offers)), file=sys.stderr)
    else:
        print(json.dumps(rows, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    main()
