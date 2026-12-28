# -*- coding: utf-8 -*-
"""أولاد رجب: midweek-offers (٢٨ → ٢٩ ديسمبر ٢٠٢٦) — ١٠ كروت في ٦ صفحات.

الكتالوج صفحتين لكل كارت كبير (٢ كارت في الصفحة أو كارت واحد).
الحجم المطبوع فيه نقط مكان الأرقام («٢٥.. جم»، «٨.. جم»، «١١.. جم»، «٤.. جم»)،
والحجم اتقرا من صورة العبوة نفسها (MAZAGY 400g، Organics 800g) أو من نفس الصنف
بنفس السعر في كتالوج أولاد رجب الجديد (happy-new-year) اللي اتراجع قبل كده.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'أولاد رجب'
SLUG = 'awlad-ragab/midweek-offers'
DIR = 'magazines/' + SLUG
START, END = '2026-12-28', '2026-12-29'
SRC_WEB = 'https://www.wowdeals.me/eg/awlad-ragab/catalogs/midweek-offers'
DATETEXT = 'من ٢٨ ديسمبر ٢٠٢٦ إلى ٢٩ ديسمبر ٢٠٢٦'

DAIRY = 'ألبان وأجبان'; COLD = 'لحوم باردة'; MEAT = 'لحوم ودواجن وأسماك'; FISH = 'أسماك'
FROZ = 'مجمدات'; OIL = 'زيوت وسمن'; PICK = 'مخللات وزيتون'

# (page, row, col, name, price, size, sizeValue, sizeUnit, category, pack, note)
CARDS = [
 (1, 1, 1, 'مفروم بقري فريش ١ كيلو', 399.99, '١ كيلو', 1, 'kg', MEAT, None, None),
 (1, 1, 2, 'كباب حلة مستورد ١ كيلو', 309.99, '١ كيلو', 1, 'kg', MEAT, None, None),
 (2, 1, 1, 'سمك سردين مستورد ١ كيلو', 84.95, '١ كيلو', 1, 'kg', FISH, None, None),
 (3, 1, 1, 'مذاقي بامية زيرو كيس ٤٠٠ جم', 34.99, '٤٠٠ جم', 400, 'g', FROZ, None, None),
 (3, 1, 2, 'كونفدينس / يونيف فراخ مجمد ١١٠٠ جم', 184.99, '١١٠٠ جم', 1100, 'g', FROZ, None, None),
 (4, 1, 1, 'الطحان جبنة رومي ٢٥٠ جم', 98.99, '٢٥٠ جم', 250, 'g', DAIRY, None, None),
 (4, 1, 2, 'بسطرمه بلدي بدون ثوم ٢٥٠ جم', 149.99, '٢٥٠ جم', 250, 'g', COLD, None, None),
 (5, 1, 1, 'فيفا زيتون اسود / اخضر شرائح ٢٥٠ جم', 39.99, '٢٥٠ جم', 250, 'g', PICK, None, None),
 (6, 1, 1, 'جهينة حليب كامل / نصف / خالي الدسم ١ لتر', 49.95, '١ لتر', 1, 'l', DAIRY, None, None),
 (6, 1, 2, 'اورجانكس سمن جاموسي برطمان', 321.99, None, None, None, OIL, None, 'الوزن غير مقروء على البرطمان'),
]

# إطار الصورة الذهبي اتقرا من الصفحة نفسها (كشف اللون) واتمد تحت لغاية تاج السعر.
BOXES = {
 1: {1: [2.2, 24.3, 38.1, 64.0], 2: [52.0, 24.3, 43.5, 64.0]},
 2: {1: [19.6, 23.1, 59.8, 65.0]},
 3: {1: [2.2, 24.3, 38.1, 64.0], 2: [52.0, 24.3, 43.5, 64.0]},
 4: {1: [2.2, 24.3, 38.1, 64.0], 2: [52.0, 24.3, 43.5, 64.0]},
 5: {1: [19.6, 23.1, 59.8, 65.0]},
 6: {1: [2.2, 24.3, 38.1, 64.0], 2: [52.0, 24.3, 43.5, 64.0]},
}

NONFOOD = ('العناية الشخصية', 'منظفات', 'مناديل وورقيات')


def unit_bits(su, sv, price, cat=None):
    if not su or not sv:
        return None, None, None
    if cat in NONFOOD and su in ('g', 'ml') and sv <= 50:
        return None, None, None
    if su == 'g':
        return 'كجم', 'وزن', round(price / (sv / 1000.0), 2)
    if su == 'kg':
        return 'كجم', 'وزن', round(price / sv, 2)
    if su == 'ml':
        return 'لتر', 'حجم', round(price / (sv / 1000.0), 2)
    if su == 'l':
        return 'لتر', 'حجم', round(price / sv, 2)
    if su == 'pcs':
        return 'قطعة', 'عدد', round(price / sv, 2)
    return None, None, None


def pkey(name):
    return re.sub(r'[\s\-–—.,،:()\[\]/\\*+%"]', '', name) + '|'


def rows():
    out = []
    for page, r, c, name, price, size, sv, su, cat, pack, note in CARDS:
        basis, utype, uprice = unit_bits(su, sv, price, cat)
        p = 'p%02d' % page
        box = BOXES[page][c]
        row = {
            'id': 'awlad-ragab-mw-%s-%d%d' % (p, r, c),
            'store': STORE, 'name': name,
            'price': price,
            'startDate': START, 'endDate': END, 'dateText': DATETEXT,
            'endType': 'date', 'category': cat, 'image': '',
            'size': size, 'sizeValue': float(sv) if sv else None, 'sizeUnit': su,
            'unitBasis': basis, 'unitType': utype, 'unitPrice': uprice,
            'packCount': pack, 'alsoAt': [],
            'srcPage': '%s/%s' % (DIR, p), 'pageNo': page,
            'flyerFile': '%s/%s.jpg' % (DIR, p), 'srcBox': box,
            'srcWeb': SRC_WEB,
            'printedDiscount': None, 'printedSavings': None,
            'discountCalc': None,
            'productKey': pkey(name),
        }
        if note:
            row['sizeNote'] = note
        out.append(row)
    return out


if __name__ == '__main__':
    rs = rows()
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
        p = os.path.join(HERE, 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        have = {r['id'] for r in data}
        add = [r for r in rs if r['id'] not in have]
        data.extend(add)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied %d rows -> total %d' % (len(add), len(data)))
    else:
        print('dry run: %d rows' % len(rs))
        for r in rs:
            print(r['id'], r['name'], '|', r['price'], '|', r['size'], r['sizeValue'],
                  r['sizeUnit'], '| unit', r['unitPrice'], '|', r['category'], '|', r['srcBox'])
