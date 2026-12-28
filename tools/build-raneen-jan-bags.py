#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""رنين — January Bags Offers (٤٥ صفحة، حتى ٣٠ ديسمبر ٢٠٢٦)."""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = 'raneen/january-bags-offers'
DIR = 'magazines/raneen/january-bags-offers'
SRC = 'https://www.wowdeals.me/eg/raneen/catalogs/january-bags-offers'
STORE = 'رنين'
START = '2026-12-29'
END = '2026-12-30'
DATE_TEXT = 'عروض يناير على الشنط — حتى ٣٠ ديسمبر ٢٠٢٦ (رنين)'
CAT = 'عروض متنوعة'

PROMO = {1: 'غلاف: اختار شنطتك بأوفر سعر — كاش باك وتقسيط تريل زيرو 0000'}

SINGLE = [1.0, 10.0, 98.0, 85.0]
COLS = [[1.0, 52.0, 32.0, 43.0], [34.0, 52.0, 32.0, 43.0], [66.0, 52.0, 33.0, 43.0]]

# (page, suffix, name, size, price, old, packCount, srcBox)
CARDS = [
    (2,  '', 'شنطة سفر ترولي سيلكون 3 قطع ART ROCK BAG', 'مقاسات ٢٠ و ٢٤ و ٢٨ بوصة - ٤ عجل باور + قفل رقمي', 2999.0, 4418.0, 3, SINGLE),
    (3,  '', 'شنطة مدرسية موباج', 'مقاس ١٩ بوصة + بوك', 799.0, 958.0, None, SINGLE),
    (4,  '', 'شنطة كروس Mini Black', 'مقاس ٣٠ × ١٩ سم - مخرج USB', 449.0, 618.0, None, SINGLE),
    (5,  '', 'شنطة ظهر مايكروفايبر', 'مقاس ١٦ بوصة - ١-٢ سوستة - أشكال و ألوان مختلفة', 275.0, 372.0, None, SINGLE),
    (6,  '', 'شنطة ترولي سيلكون ALBATROS', 'مقاسات ١٩ - ٢٣ - ٢٧ بوصة - ٤ عجل باور - ١ سوستة توسيع - قفل رقمي', 4575.0, 5378.0, None, SINGLE),
    (7,  'a', 'شنطة ترولي سيلكون ALBATROS', 'مقاس ١٩ بوصة', 899.0, 1243.0, None, COLS[0]),
    (7,  'b', 'شنطة ترولي سيلكون ALBATROS', 'مقاس ٢٣ بوصة', 1575.0, 1750.0, None, COLS[1]),
    (7,  'c', 'شنطة ترولي سيلكون ALBATROS', 'مقاس ٢٧ بوصة', 2099.0, 2385.0, None, COLS[2]),
    (8,  'a', 'شنطة ترولي سيلكون ART ROCK BAG', 'مقاس ٢١ بوصة', 699.0, 1058.0, None, COLS[0]),
    (8,  'b', 'شنطة ترولي سيلكون ART ROCK BAG', 'مقاس ٢٥ بوصة', 1550.0, 2320.0, None, COLS[1]),
    (8,  'c', 'شنطة ترولي سيلكون ART ROCK BAG', 'مقاس ٢٩ بوصة', 1750.0, 2420.0, None, COLS[2]),
    (9,  'a', 'شنطة ترولي سيلكون ART ROCK BAG', 'مقاس ٢٠ بوصة', 475.0, 693.0, None, COLS[0]),
    (9,  'b', 'شنطة ترولي سيلكون ART ROCK BAG', 'مقاس ٢٤ بوصة', 1175.0, 1750.0, None, COLS[1]),
    (9,  'c', 'شنطة ترولي سيلكون ART ROCK BAG', 'مقاس ٢٨ بوصة', 1349.0, 1975.0, None, COLS[2]),
    (10, '', 'شنطة سفر ترولي Three 1m', 'مقاس ٢٠ بوصة - ووتربروف - ٤ سوست - ألوان مختلفة', 1599.0, 2120.0, None, SINGLE),
    (11, '', 'شنطة مدرسية 3D', 'مقاس ١٦ بوصة', 449.0, 618.0, None, SINGLE),
    (12, '', 'شنطة مدرسية 3D', 'مقاس ١٤ بوصة', 449.0, 618.0, None, SINGLE),
    (13, '', 'شنطة مدرسية', 'مقاس ٣١ × ٢٦ سم + بوك - أشكال و ألوان', 399.0, 498.0, None, SINGLE),
    (14, '', 'شنطة مدرسية', 'مقاس ١٦ بوصة + بوك', 349.0, 493.0, None, SINGLE),
    (15, '', 'شنطة حضانة', 'مقاس ١٤ بوصة + بوك', 275.0, 387.0, None, SINGLE),
    (16, '', 'شنطة حضانة كاتيونيه', 'مقاس ٢٠×٣٠ سم - أشكال و ألوان مختلفة', 225.0, 292.0, None, SINGLE),
    (17, '', 'شنطة حضانة', 'مقاس ١٢ بوصة', 225.0, 292.0, None, SINGLE),
    (18, '', 'شنطة كتف بيش LUPO BIANCO', 'بوليسر - ٣ سوستة - مقاس ٣٨×٦٥ سم', 899.0, 1143.0, None, SINGLE),
    (19, '', 'شنطة هاند باج كيتي باج LUPO BIANCO', 'جلد نوبل - ٥ سوستة - مقاس ٥٦×٢١×٢٥ سم', 1049.0, 1328.0, None, SINGLE),
    (20, '', 'شنطة هاندباج ROVER 1×2', 'كتان - مقاس ٦٠×٣٠×٣٠ سم - ٥-٦ سوستة - قطعة واحدة', 499.0, 668.0, 1, SINGLE),
    (21, '', 'شنطة هاندباج ROVER 1×2', 'كتان - ٦ سوستة - مقاس ٦٠×٣٠×٣٠ سم - قطعة واحدة', 499.0, 668.0, 1, SINGLE),
    (22, '', 'شنطة لاب توب ترافيل LUPO BIANCO', 'بوليسر - ٦ سوستة - مقاس ١٩ بوصة', 1049.0, 1338.0, None, SINGLE),
    (23, '', 'شنطة لاب توب Grand Bange', 'ووتربروف - مقاس ٤٧×٣٥ سم - مخرج USB - ألوان مختلفة', 999.0, 1243.0, None, SINGLE),
    (24, '', 'شنطة لاب توب أكس جير LUPO BIANCO', 'مقاس ١٧ بوصة', 999.0, 1293.0, None, SINGLE),
    (25, '', 'شنطة لاب توب مالتي بوكيت LUPO BIANCO', 'كتان - ٥ سوستة - مقاس ١٧ بوصة', 849.0, 1243.0, None, SINGLE),
    (26, '', 'شنطة لاب توب Mega Bange', 'مقاس ٤٠×٢٩ سم', 799.0, 1048.0, None, SINGLE),
    (27, '', 'شنطة لاب توب اكس ال LUPO BIANCO', 'كتان - ٤ سوستة - مقاس ١٧ بوصة', 749.0, 1143.0, None, SINGLE),
    (28, '', 'شنطة لاب توب سبيس LUPO BIANCO', 'بوليسر - ٥ سوستة - مقاس ٢٠ بوصة', 749.0, 1178.0, None, SINGLE),
    (29, '', 'شنطة لاب توب Casual Meinaili', 'مقاس ٣٧×٢٥ سم + مخرج USB - ووتربروف - ألوان مختلفة', 675.0, 843.0, None, SINGLE),
    (30, '', 'شنطة لاب توب ادفينشر LUPO BIANCO', 'بوليسر - ٢ سوستة - مقاس ١٧ بوصة', 675.0, 1048.0, None, SINGLE),
    (31, '', 'شنطة لاب توب Slim Bange', 'مقاس ٤٣×٣٠ سم + مخرج USB', 675.0, 843.0, None, SINGLE),
    (32, '', 'شنطة لاب توب اسينشالز LUPO BIANCO', 'بوليسر - ٣ سوستة - مقاس ١٦ بوصة', 599.0, 988.0, None, SINGLE),
    (33, '', 'شنطة لاب توب LUPO BIANCO', 'مقاس ١٦ بوصة - ميني لوبو', 449.0, 568.0, None, SINGLE),
    (34, '', 'حافظة لاب توب ال باد LUPO BIANCO', 'كتان - ٢ سوستة - مقاس ٣٥×٢٥ سم', 399.0, 528.0, None, SINGLE),
    (35, '', 'شنطة رحالة QA', 'مقاس ٥٥×٣٤ سم - أشكال و ألوان مختلفة', 599.0, 768.0, None, SINGLE),
    (36, '', 'شنطة رحالة Star', 'مقاس ٢٢ بوصة - ٤ سوستة - أشكال و ألوان مختلفة', 425.0, 568.0, None, SINGLE),
    (37, '', 'شنطة رحالة Star', 'مقاس ٢٦ بوصة - سوستة توسيع - ألوان', 375.0, 493.0, None, SINGLE),
    (38, '', 'شنطة Extra Bange', 'ووتربروف - مقاس ٤٧ × ٣٠ سم - مخرج USB - ألوان مختلفة', 825.0, 1013.0, None, SINGLE),
    (39, '', 'شنطة وسط ديزل LUPO BIANCO', 'جلد مشحم - ٣ سوستة - مقاس ٣٠×١٧ سم', 675.0, 1068.0, None, SINGLE),
    (40, '', 'شنطة كروس Kingsun', 'مقاس ٣٣ × ٢٠ سم - مخرج USB', 499.0, 618.0, None, SINGLE),
    (41, '', 'شنطة يد دريفت LUPO BIANCO', 'جلد محبب - ٣ سوستة - مقاس ٢٢×١١ سم', 449.0, 743.0, None, SINGLE),
    (42, '', 'شنطة يد', '٢ سوستة - مقاس ٢٣×١٣ سم - أشكال مختلفة', 349.0, 443.0, None, SINGLE),
    (43, '', 'شنطة مستلزمات بيبي LUPO BIANCO', 'كتان - مقاس ٣٥×٢٠×٤٥ سم', 375.0, 483.0, None, SINGLE),
    (44, '', 'شنطة تخزين', '١ سوستة - مقاس ٥٨×٧٢ سم - ٢ يد', 225.0, 322.0, None, SINGLE),
    (45, '', 'شنطة تخزين', 'مقاس ٧٠×٦٤×٣٣ سم - ألوان مختلفة', 125.0, 157.0, None, SINGLE),
]


def pkey(name, size):
    k = re.sub(r'[\s\-–—.,،:()\[\]/\\*+%]', '', name)
    return k + '|' + re.sub(r'[\s]', '', size or '')


def build():
    out = []
    for page, suf, name, size, price, old, pack, box in CARDS:
        row = {
            'id': 'raneen-jbags-p%02d%s' % (page, suf),
            'store': STORE,
            'name': name,
            'price': price,
            'oldPrice': old,
            'startDate': START,
            'endDate': END,
            'dateText': DATE_TEXT,
            'endType': 'date',
            'category': CAT,
            'size': size,
            'sizeValue': None,
            'sizeUnit': None,
            'unitBasis': None,
            'unitType': None,
            'unitPrice': None,
            'packCount': pack,
            'srcPage': '%s/p%02d' % (SLUG, page),
            'flyerFile': '%s/p%02d.jpg' % (DIR, page),
            'pageNo': page,
            'srcBox': box,
            'srcWeb': SRC,
            'image': '',
            'alsoAt': [],
            'spec': size,
            'discountCalc': round((old - price) * 100.0 / old, 1) if old else None,
            'productKey': pkey(name, size),
        }
        out.append(row)
    return out


if __name__ == '__main__':
    rows = build()
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
        p = os.path.join(HERE, 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        data = [r for r in data if not str(r.get('id', '')).startswith('raneen-jbags-')]
        data.extend(rows)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        idx_path = os.path.join(HERE, 'magazines/index.json')
        idx = json.load(open(idx_path, encoding='utf-8'), object_pairs_hook=dict)
        idx[SLUG] = {'dir': DIR, 'pages': 45, 'start': START, 'end': END, 'srcWeb': SRC, 'store': STORE,
                     'title': 'عروض يناير على الشنط — حتى ٣٠ ديسمبر ٢٠٢٦'}
        with open(idx_path, 'w', encoding='utf-8') as f:
            f.write(json.dumps(idx, ensure_ascii=False, indent=2))
        print('applied %d rows -> total %d' % (len(rows), len(data)))
    else:
        print('rows %d' % len(rows))
