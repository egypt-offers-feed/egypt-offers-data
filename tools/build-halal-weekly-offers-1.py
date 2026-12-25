#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""حلال ماركت: «Weekly Offers – Up to 50% Off» — صفحة واحدة، ١٧ كارت.

المصدر: https://www.wowdeals.me/eg/halal-market/catalogs/weekly-offers-1
ميتاداتا wowdeals: ٢٥–٢٨ ديسمبر ٢٠٢٦، نُشر ٢٥ ديسمبر ٠٤:٤٠.
الغلاف (شريط أحمر مطبوع): «هذه العروض سارية خلال الفترة من ٢٥/١٢/٢٠٢٦ حتى
٢٨/١٢/٢٠٢٦ أو حتى نفاد الكمية» — مطابق للميتاداتا، فالغلاف هو المرجع ومفيش فرق.
٤ أيام سريان → فوق سقف الـ٣ أيام، فالإصدار داخل البناء.

الصفحة شبكة ٣ أعمدة × صفّين على الشمال (٦ كروت) + ٣ أعمدة × ٤ صفوف على
اليمين (١١ كارت + صورة علب جوريلا التلاتة بدون كارت سعر، فمش صف).

مفيش فرع مطبوع على الصفحة (الفوتر رقم دليفري ٠١٠٢٢٢٢٨٤٦٤ بس)، فـ branchNote
فاضي — الميتاداتا بتقول فرعين والقليوبية، والطبعة مش بتسمّيهم.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'حلال ماركت'
KEY = 'halal/weekly-offers-1'
DIR = 'magazines/halal/weekly-offers-1'
SRC_WEB = 'https://www.wowdeals.me/eg/halal-market/catalogs/weekly-offers-1'
START = '2026-12-25'
END = '2026-12-28'
DATE_TEXT = 'من ٢٥ إلى ٢٨ ديسمبر ٢٠٢٦'
AVAIL = 'حتى نفاد الكمية'

# (id, name, price, oldPrice, category, size, sizeValue, sizeUnit, unitBasis,
#  unitType, unitPrice, qtyText, packCount, printedDiscount, printedSavings, box)
ROWS = [
    # ── الشمال: صف أول ───────────────────────────────────────────────
    ('halal-wo1-p01-01', 'ناجتس التوابل الشرقية ٥٠ قطعة', 144.99, 170, 'مجمدات',
     '٥٠ قطعة', 50, 'pcs', 'قطعة', 'عدد', 2.9, '٥٠ قطعة', None, None, None,
     (0.8, 47.8, 15.9, 18.2)),
    ('halal-wo1-p01-02', 'شيكتينا برجر ١ كيلو ٢٠ قطعة بقري', 156.99, 180, 'مجمدات',
     '١ كيلو ٢٠ قطعة', 1000, 'g', 'كجم', 'وزن', 156.99, '٢٠ قطعة', 20, None, None,
     (16.9, 47.8, 16.6, 18.2)),
    ('halal-wo1-p01-03', 'اطياب دجاج مقلي بارد وحار ١٢ قطعة', 189.99, 216, 'مجمدات',
     '١٢ قطعة', 12, 'pcs', 'قطعة', 'عدد', 15.83, '١٢ قطعة', None, None, None,
     (34.0, 47.8, 15.7, 18.2)),
    # ── الشمال: صف تاني ──────────────────────────────────────────────
    ('halal-wo1-p01-04', 'جبنة ملح خفيف البطريق ١ كيلو', 152.99, 170, 'ألبان وأجبان',
     '١ كيلو', 1000, 'g', 'كجم', 'وزن', 152.99, None, None, None, None,
     (0.8, 67.3, 15.9, 19.5)),
    ('halal-wo1-p01-05', 'بداية لانشون كورند بيف سعر الكيلو', 204.99, 220, 'لحوم باردة',
     '', None, '', '', '', None, None, None, None, None,
     (16.9, 67.3, 16.6, 19.5)),
    ('halal-wo1-p01-06', 'سجق بلدي مخصوص بالوزن', 194.99, 215, 'لحوم باردة',
     '', None, '', '', '', None, None, None, None, None,
     (34.0, 67.3, 15.7, 19.5)),
    # ── اليمين: صف أول ───────────────────────────────────────────────
    ('halal-wo1-p01-07', 'غازي لاند موزاريلا طبيعي ١ كيلو', 219.99, 245, 'ألبان وأجبان',
     '١ كيلو', 1000, 'g', 'كجم', 'وزن', 219.99, None, None, None, 25.0,
     (50.5, 1.5, 16.5, 23.5)),
    ('halal-wo1-p01-08', 'جبنة ميكس سعر الكيلو', 174.99, 200, 'ألبان وأجبان',
     '', None, '', '', '', None, None, None, None, None,
     (67.7, 1.5, 16.3, 23.5)),
    ('halal-wo1-p01-09', 'مارشميلو سعر الكيلو', 174.99, 200, 'سكر وحلويات',
     '', None, '', '', '', None, None, None, None, None,
     (84.6, 1.5, 14.9, 23.5)),
    # ── اليمين: صف تاني ──────────────────────────────────────────────
    ('halal-wo1-p01-10', 'دقيق الكوثر ١ كيلو', 23.99, 26, 'مكرونة وأرز ودقيق',
     '١ كيلو', 1000, 'g', 'كجم', 'وزن', 23.99, None, None, None, None,
     (50.5, 26.6, 16.5, 23.0)),
    ('halal-wo1-p01-11', 'عدس اصفر سعر الكيلو', 50.99, 60, 'بقالة',
     '', None, '', '', '', None, None, None, None, None,
     (67.7, 26.6, 16.3, 23.0)),
    ('halal-wo1-p01-12', 'لوبيا بلدي سعر الكيلو', 57.99, 76, 'بقالة',
     '', None, '', '', '', None, None, None, None, None,
     (84.6, 26.6, 14.9, 23.0)),
    # ── اليمين: صف تالت ──────────────────────────────────────────────
    ('halal-wo1-p01-13', 'ليتون شاي ناعم ٢٠٠ جرام', 58.99, 65, 'بقالة',
     '٢٠٠ جرام', 200, 'g', 'كجم', 'وزن', 294.95, None, None, None, None,
     (50.5, 51.2, 16.5, 23.2)),
    ('halal-wo1-p01-14', 'رومانو حليب كامل الدسم ٣٠٠ جم', 104.99, 120, 'ألبان وأجبان',
     '٣٠٠ جم', 300, 'g', 'كجم', 'وزن', 349.97, None, None, None, None,
     (67.7, 51.2, 16.3, 23.2)),
    ('halal-wo1-p01-15', 'سمنة كريستال ابيض/اصفر ٨٠٠ جم', 194.99, 212, 'زيوت وسمن',
     '٨٠٠ جم', 800, 'g', 'كجم', 'وزن', 243.74, None, None, None, None,
     (84.6, 51.2, 14.9, 23.2)),
    # ── اليمين: صف رابع ──────────────────────────────────────────────
    ('halal-wo1-p01-16', 'مشروب طاقة جوريلا ٢٥٠ مل', 11.99, 25, 'مشروبات',
     '٢٥٠ مل', 250, 'ml', 'لتر', 'حجم', 47.96, None, None, None, None,
     (50.5, 76.0, 16.5, 21.2)),
    ('halal-wo1-p01-17', 'مشروب ييدا اطعم ٣٢٠ مل', 3.99, 10, 'مشروبات',
     '٣٢٠ مل', 320, 'ml', 'لتر', 'حجم', 12.47, None, None, None, None,
     (84.6, 76.0, 14.9, 21.2)),
]


def pkey(name):
    return re.sub(r'[\s\-–—.,،:()\[\]/\\*+%×]', '', name)


def build():
    out = []
    for (rid, name, price, old, cat, size, sv, su, ub, ut, up,
         qty, pc, pdisc, psave, box) in ROWS:
        out.append({
            'id': rid,
            'store': STORE,
            'name': name,
            'price': price,
            'oldPrice': old,
            'startDate': START,
            'endDate': END,
            'dateText': DATE_TEXT,
            'endType': 'date',
            'category': cat,
            'image': '',
            'size': size,
            'sizeValue': sv,
            'sizeUnit': su,
            'unitBasis': ub,
            'unitType': ut,
            'unitPrice': up,
            'alsoAt': [],
            'srcPage': '%s/p01' % DIR,
            'pageNo': 1,
            'flyerFile': '%s/p01.jpg' % DIR,
            'srcBox': list(box),
            'srcWeb': SRC_WEB,
            'qtyText': qty,
            'qtyBasis': 'name' if qty else None,
            'packCount': pc,
            'pricePerPiece': round(price / pc, 2) if pc else (up if su == 'pcs' else None),
            'productKey': pkey(name),
            'availabilityNote': AVAIL,
            'branchNote': None,
            'printedDiscount': pdisc,
            'printedSavings': psave,
            'discountCalc': round((old - price) * 100.0 / old, 1),
        })
    return out


if __name__ == '__main__':
    rows = build()
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
        p = os.path.join(HERE, 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        have = {r['id'] for r in data}
        new = [r for r in rows if r['id'] not in have]
        print('already on main:', len(rows) - len(new), 'new:', len(new))
        data.extend(new)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied %d rows -> total %d' % (len(new), len(data)))
    else:
        for r in rows:
            print('%-18s %-42s %8.2f / %-6s %-12s unit %-8s pc %-4s'
                  % (r['id'], r['name'][:42], r['price'], r['oldPrice'],
                     r['size'] or '-', r['unitPrice'], r['packCount']))
        print('rows:', len(rows))
