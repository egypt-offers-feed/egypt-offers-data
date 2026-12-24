#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""بيم: «عرض ٣ أيام» — منظفات وحاجات أطفال — ٣ صفحات.

المصدر: https://www.wowdeals.me/eg/bim-egypt/catalogs/weekend-cleaning-baby-care-offers
الغلاف مطبوع: «إبتداءً من الخميس ٢٤ ديسمبر وحتى السبت ٢٦ ديسمبر» + «٣ أيام» → ٢٤–٢٦ ديسمبر ٢٠٢٦.
ص١ جينى اند ويلى حفاضات (٥ مقاسات، «مع كريم»، «منتج مستورد متوفر فقط بيم»).
ص٢ منظفات غسيل. ص٣ بطاريات + منظفات/عناية/مناديل.
شارة «وفر X جنيه» على الكروت مش مقروءة بأمان (رقم ناقص) → printedSavings فاضي، والـ% المطبوع هو المسجل.
ص٣ كارت فاكس: الوزن المطبوع غير مقروء بدرجة كافية → الاسم من غير وزن، ومفيش اختراع.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KEY = 'bim-egypt/weekend-cleaning-baby-care-offers'
DIR = 'magazines/' + KEY
PAGES = 3
START, END = '2026-12-24', '2026-12-26'
DATE_TEXT = 'من الخميس ٢٤ ديسمبر إلى السبت ٢٦ ديسمبر ٢٠٢٦'
SRC_WEB = 'https://www.wowdeals.me/eg/bim-egypt/catalogs/weekend-cleaning-baby-care-offers'

BOX = {
    1: [(4, 38, 27, 20), (26, 28, 28, 21), (50, 28, 24, 25), (73, 38, 24, 29), (30, 49, 22, 24)],
    2: [(4, 10, 40, 36), (52, 10, 42, 36), (4, 49, 20, 32), (24, 49, 22, 32), (47, 49, 22, 32), (69, 49, 30, 32)],
    3: [(4, 18, 40, 26), (50, 18, 46, 26), (4, 50, 22, 33), (26, 50, 22, 33), (48, 50, 22, 33), (70, 50, 29, 33)],
}

# p, n, name, price, old, printedDiscount, category, size, sizeValue, sizeUnit, unitType, note
R = [
    (1, 1, 'جينى اند ويلى حفاضات أطفال مقاس ١ (٢٠) نيوبورن - مع كريم', 109.95, 119.95, 8, 'حاجات الأطفال', '٢٠ قطعة', 20, 'pcs', 'عدد', 'وزن الطفل ١-٥ كجم'),
    (1, 2, 'جينى اند ويلى حفاضات أطفال مقاس ٥ (٣٢) جونيور - مع كريم', 243.95, 269.95, 10, 'حاجات الأطفال', '٣٢ قطعة', 32, 'pcs', 'عدد', 'وزن الطفل ١٢-٢٥ كجم'),
    (1, 3, 'جينى اند ويلى حفاضات أطفال مقاس ٢ (٦٠) مينى - مع كريم', 289.95, 299.95, None, 'حاجات الأطفال', '٦٠ قطعة', 60, 'pcs', 'عدد', 'وزن الطفل ٣-٦ كجم — الكارت مطبوع عليه HOT PRICE بدل شارة النسبة'),
    (1, 4, 'جينى اند ويلى حفاضات أطفال مقاس ٣ (٥٠) ميدى - مع كريم', 309.95, 339.95, 9, 'حاجات الأطفال', '٥٠ قطعة', 50, 'pcs', 'عدد', 'وزن الطفل ٥-٩ كجم'),
    (1, 5, 'جينى اند ويلى حفاضات أطفال مقاس ٤ (٤٤) ماكسى - مع كريم', 299.95, 329.95, 9, 'حاجات الأطفال', '٤٤ قطعة', 44, 'pcs', 'عدد', 'وزن الطفل ٨-١٨ كجم'),
    (2, 1, 'اريل مسحوق غسيل أوتوماتيك ٨ كجم', 499.95, 545.95, 8, 'منظفات', '٨ كجم', 8, 'kg', 'وزن', ''),
    (2, 2, 'ارت ماتيك مسحوق غسيل يدوى ٤ كجم - لافندر', 199.95, 214.95, 7, 'منظفات', '٤ كجم', 4, 'kg', 'وزن', ''),
    (2, 3, 'تايد جل للملابس الاوتوماتيك ٢٫٣٥ لتر - لافندر', 194.95, 204.50, 5, 'منظفات', '٢٫٣٥ لتر', 2.35, 'l', 'حجم', ''),
    (2, 4, 'جولدال كلور أبيض ٣٫٧٩ لتر', 69.95, 75.95, 8, 'منظفات', '٣٫٧٩ لتر', 3.79, 'l', 'حجم', ''),
    (2, 5, 'بولوت منعم ملابس ١٫٥ لتر', 135.95, 155.95, 12, 'منظفات', '١٫٥ لتر', 1.5, 'l', 'حجم', ''),
    (2, 6, 'فلفيتا جل غسيل الاوتوماتيك باللافندر - ألوان ١٫٥ لتر', 129.95, 139.95, 7, 'منظفات', '١٫٥ لتر', 1.5, 'l', 'حجم', ''),
    (3, 1, 'باور بي بطارية قلم AAA - ٤ حجر', 39.95, 54.95, 27, 'عروض متنوعة', '٤ حجر', 4, 'pcs', 'عدد', ''),
    (3, 2, 'باور بي بطارية قلم AA - ٤ حجر', 49.95, 64.95, 23, 'عروض متنوعة', '٤ حجر', 4, 'pcs', 'عدد', ''),
    (3, 3, 'ريفولى صابون سائل لليدى ٤٥٠ مل', 50.95, 62.95, 19, 'العناية الشخصية', '٤٥٠ مل', 450, 'ml', 'حجم', ''),
    (3, 4, 'فاكس صابون وجه', 68.95, 72.95, 6, 'العناية الشخصية', '', None, None, None, 'الوزن المطبوع على الكارت غير مقروء بدرجة كافية، اتشال من غير تخمين'),
    (3, 5, 'فينيش أقراص غسالات أطباق ٥٠ قرص', 498.95, 558.95, 11, 'منظفات', '٥٠ قرص', 50, 'pcs', 'عدد', ''),
    (3, 6, 'كلاسى مناديل تواليت اقتصادية ١٢ رول', 125.95, 134.95, 7, 'مناديل وورقيات', '٨ رول', None, None, None, '٤ رول هدية (١٢ رول إجمالي)'),
]


def pkey(name):
    return re.sub(r'[\s\-–—.,،:()\[\]/\\*+%×]', '', name)


def store_name():
    idx = json.load(open(os.path.join(HERE, 'magazines/index.json'), encoding='utf-8'))
    for k, v in idx.items():
        if k.startswith('bim-egypt/'):
            return v['store']
    return 'بيم'


def build():
    store, out, seen = store_name(), [], {}
    for p, n, name, pr, op, pd, cat, size, sv, su, ut, note in R:
        seen[p] = seen.get(p, 0) + 1
        assert seen[p] == n, (p, n)
        b = BOX[p][n - 1]
        if not sv:
            up = None
        elif ut == 'حجم':
            litres = sv / 1000.0 if su == 'ml' else sv
            up = round(pr / litres, 2)
        else:
            up = round(pr / sv, 2)
        out.append({
            'id': 'bim-bcb-p%02d-%02d' % (p, n),
            'store': store, 'name': name, 'price': pr, 'oldPrice': op,
            'startDate': START, 'endDate': END, 'dateText': DATE_TEXT, 'endType': 'date',
            'category': cat, 'image': '',
            'size': size, 'sizeValue': sv, 'sizeUnit': su or '', 'unitBasis': '', 'unitType': ut or '',
            'unitBasis': {'وزن': 'كجم', 'حجم': 'لتر', 'عدد': 'قطعة'}.get(ut or '', ''),
            'unitPrice': up, 'alsoAt': [],
            'srcPage': '%s/p%02d' % (DIR, p), 'pageNo': p,
            'flyerFile': '%s/p%02d.jpg' % (DIR, p),
            'srcBox': list(b), 'srcWeb': SRC_WEB,
            'qtyText': '', 'qtyBasis': 'name', 'pricePerPiece': pr,
            'productKey': pkey(name), 'availabilityNote': '', 'branchNote': '',
            'packCount': None, 'printedDiscount': pd,
            'printedSavings': None,
            'discountCalc': round((op - pr) * 100.0 / op, 1) if op else None,
            'sizeNote': note,
        })
    return out


def apply_index():
    p = os.path.join(HERE, 'magazines/index.json')
    idx = json.load(open(p, encoding='utf-8'))
    idx[KEY] = {'cover': 'p01.jpg', 'dir': DIR, 'end': END, 'pages': PAGES,
                'srcWeb': SRC_WEB, 'start': START, 'store': store_name()}
    with open(p, 'w', encoding='utf-8') as f:
        f.write(json.dumps(idx, ensure_ascii=False, indent=1, sort_keys=True)); f.write('\n')
    print('index key added, entries:', len(idx))


if __name__ == '__main__':
    rows = build()
    if (sys.argv[1] if len(sys.argv) > 1 else '') == '--apply':
        p = os.path.join(HERE, 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        have = {r['id'] for r in data}
        new = [r for r in rows if r['id'] not in have]
        print('already on main:', len(rows) - len(new), 'new:', len(new))
        data.extend(new)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied %d rows -> total %d' % (len(new), len(data)))
        apply_index()
    else:
        print('dry run: %d rows' % len(rows))
        for r in rows:
            print('%-16s p%s %-52s %8s %8s pd=%-4s up=%s' % (r['id'], r['pageNo'], r['name'][:50], r['price'], r['oldPrice'], r['printedDiscount'], r['unitPrice']))
