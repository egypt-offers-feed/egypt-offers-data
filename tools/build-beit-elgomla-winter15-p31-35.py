#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""بيت الجملة: winter-offers-15-december — صفحات ٣١-٣٥.
ص٣١ صفحة براند (فيروستي) بدون أسعار → ٠ صف. ص٣٢ ورقيات · ص٣٣ ورقيات · ص٣٤ منظفات · ص٣٥ منظفات.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'بيت الجملة'
SLUG = 'beit-elgomla/winter-offers-15-december'
DIR = 'magazines/' + SLUG
START, END = '2026-12-15', '2026-12-26'
SRC_WEB = 'https://www.wowdeals.me/eg/beit-elgomla/catalogs/winter-offers-15-december'
BRANCH = 'جميع الفروع'
DATETEXT = 'عرض الشتاء — من ١٥ إلى ٢٦ ديسمبر ٢٠٢٦'

PAPER = 'مناديل وورقيات'
CLEAN = 'منظفات'

R1, R2, R3 = 21.8, 44.6, 66.0
X1, X2 = 5.7, 52.0
W1, W2, H = 42.5, 42.3, 21.0

def card(page, idx, name, size, price, old, cat, unit, box, pack=None, note=None):
    return (page, idx, name, size, price, old, cat, unit, box, pack, note)

CARDS = [
    # ---- ص٣٢ ورقيات
    card(32, 1, 'فاين سوبر توال مناديل مطبخ', '٦ رول', 65.95, 90.0, PAPER, (6.0, 'pcs', 'قطعة', 'عدد'), [X1, R1, W1, H]),
    card(32, 2, 'فاين بيبي حفاضات اطفال', '٩٥ ق', 415.95, 500.0, PAPER, (95.0, 'pcs', 'قطعة', 'عدد'), [X2 + 0.3, R1 - 1.2, 10.5, 5.6]),
    card(32, 3, 'فاين بيبي حفاضات اطفال وسط م٣ - كبير م٤', '٥٨ ق', 359.95, 440.0, PAPER, (58.0, 'pcs', 'قطعة', 'عدد'), [X2 + 11.5, R1, W2 - 11.5, H]),
    card(32, 4, 'مواسم كلاسيك مناديل سحب لارج', '٥٠٠ × ٣ ق', 64.95, 85.0, PAPER, (500.0, 'pcs', 'قطعة', 'عدد'), [X1, R2, W1, H], 3),
    card(32, 5, 'مواسم كلاسيك مناديل تواليت مضغوط', '٦ بكره', 59.95, 74.0, PAPER, (6.0, 'pcs', 'قطعة', 'عدد'), [X2, R2, W2, H]),
    card(32, 6, 'وايت بكر تواليت ماجيك', '٦ رول', 66.95, 84.0, PAPER, (6.0, 'pcs', 'قطعة', 'عدد'), [X1, R3, W1, H]),
    card(32, 7, 'وايت فليكسي مناديل ميديم', '٦ ق', 72.95, 99.0, PAPER, (6.0, 'pcs', 'قطعة', 'عدد'), [X2 + W2 - 10.5, R3 - 1.2, 10.0, 5.4]),
    card(32, 8, 'وايت فليكسي مناديل لارج', '٦ ق', 139.95, 190.0, PAPER, (6.0, 'pcs', 'قطعة', 'عدد'), [X2, R3, W2 - 11.5, H]),
    # ---- ص٣٣ ورقيات
    card(33, 1, 'اولويز فوط حريم ماكسى ناعمه', 'طويل جدا ٢٦ فوطة - طويل ٢٨ فوطة', 82.95, 94.0, PAPER, None, [X1, R1, W1, H]),
    card(33, 2, 'اولويز نعومة الريش / بروتكت بلس الوفيرا', 'طويل ٤٤ فوطة - طويل جدا ٤٠ فوطة', 125.95, 159.0, PAPER, None, [X2, R1, W2, H]),
    card(33, 3, 'فاين ديل مناديل مطبخ', '٦ رول', 64.95, 75.0, PAPER, (6.0, 'pcs', 'قطعة', 'عدد'), [X1, R2, W1, H]),
    card(33, 4, 'بامبرز بريميوم كير', 'م٣ (٨٤ جم) - م٤ (٨٠ جم) - م٥ (٨٦ جم)', 499.95, 640.0, PAPER, None, [X2, R2, W2, H]),
    card(33, 5, 'فاين مناديل فلافي', '٦ ق', 154.95, 192.0, PAPER, (6.0, 'pcs', 'قطعة', 'عدد'), [X1 + 10.5, R3, W1 - 10.5, H]),
    card(33, 6, 'فاين مناديل فلافي', '٣ ق', 79.95, 92.0, PAPER, (3.0, 'pcs', 'قطعة', 'عدد'), [X1 + 0.3, R3 - 1.2, 9.5, 5.4]),
    card(33, 7, 'فاين سحب برستيج ٣ طبقه', '٦ قطع', 164.95, 192.0, PAPER, (6.0, 'pcs', 'قطعة', 'عدد'), [X2, R3, W2 - 10.8, H]),
    card(33, 8, 'فاين سحب برستيج ٣ طبقه', '٣ قطع', 84.95, 96.0, PAPER, (3.0, 'pcs', 'قطعة', 'عدد'), [X2 + W2 - 9.8, R3 - 1.2, 9.5, 5.4]),
    # ---- ص٣٤ منظفات
    card(34, 1, 'ديتول صابون انواع', '١٧٠ جم × ٤ ق', 199.95, 214.0, CLEAN, (170.0, 'g', 'كجم', 'وزن'), [X1 + 10.5, R1, W1 - 10.5, H], 4),
    card(34, 2, 'ديتول صابون انواع', '١١٠ جم × ٤ ق', 144.95, 148.0, CLEAN, (110.0, 'g', 'كجم', 'وزن'), [X1 + 0.3, R1 - 1.2, 9.5, 5.4], 4),
    card(34, 3, 'كلوركس الوان ٩٥٠ مل + كلوركس ابيض ٩٥٠ مل', '٩٥٠ مل × ٢', 85.95, 100.0, CLEAN, (950.0, 'ml', 'لتر', 'حجم'), [X2, R1, W2, H], 2),
    card(34, 4, 'برسيل جيل اوتوماتيك انواع', '٢٫٦ لتر', 214.95, 249.0, CLEAN, (2600.0, 'ml', 'لتر', 'حجم'), [X1, R2, W1, H]),
    card(34, 5, 'بريل سائل اطباق ليمون اخضر', '١ لتر', 192.95, 218.0, CLEAN, (1000.0, 'ml', 'لتر', 'حجم'), [X2, R2, W2, H]),
    card(34, 6, 'برسيل مسحوق اوتوماتيك انواع', '٥ ك', 312.95, 469.0, CLEAN, (5000.0, 'g', 'كجم', 'وزن'), [X1, R3, W1, H]),
    card(34, 7, 'برسيل جيل اوتوماتيك انواع + جيل بلاك', '٢٫٩ لتر + ٨٨٠ مل', 379.95, 424.0, CLEAN, (3780.0, 'ml', 'لتر', 'حجم'), [X2, R3, W2, H]),
    # ---- ص٣٥ منظفات
    card(35, 1, 'اريال جيل انواع', '٢٫٣٥ لتر - ٢٫٥ لتر', 225.95, 295.0, CLEAN, None, [X1 + 12.5, R1, W1 - 25.0, H]),
    card(35, 2, 'اريال جيل انواع', '٣ لتر', 284.95, 349.0, CLEAN, (3000.0, 'ml', 'لتر', 'حجم'), [X1 + 0.3, R1 - 1.2, 12.0, 6.0]),
    card(35, 3, 'اريال جيل انواع', '٥٫٥ لتر', 335.95, 395.0, CLEAN, (5500.0, 'ml', 'لتر', 'حجم'), [X1 + W1 - 12.5, R1 - 1.2, 12.0, 6.0]),
    card(35, 4, 'تايد مسحوق اوتوماتيك انواع', '٤٫٥ ك', 309.95, 349.0, CLEAN, (4500.0, 'g', 'كجم', 'وزن'), [X2, R1, W2, H]),
    card(35, 5, 'كوين اكياس طعام', '٦٠ × ٣٢', 41.95, 49.0, CLEAN, None, [X1, R2, W1, H]),
    card(35, 6, 'اريال مسحوق اوتوماتيك انواع', '٨ ك', 479.95, 640.0, CLEAN, (8000.0, 'g', 'كجم', 'وزن'), [X2, R2, W2 - 10.8, H]),
    card(35, 7, 'اريال مسحوق اوتوماتيك انواع', '٤٫٥ ك', 339.95, 410.0, CLEAN, (4500.0, 'g', 'كجم', 'وزن'), [X2 + W2 - 9.8, R2 - 1.2, 9.5, 5.4]),
    card(35, 8, 'فانيش مزيل بقع سائل الوان', '٩٠٠ مل × ٢ ق', 599.95, 725.0, CLEAN, (900.0, 'ml', 'لتر', 'حجم'), [X1, R3, W1, H], 2),
    card(35, 9, 'ديتول ماك منخفض اربيـات انواع', '٦٥٠ مل', 109.95, 110.0, CLEAN, (650.0, 'ml', 'لتر', 'حجم'), [X2, R3, W2, H]),
]


def pkey(name, size):
    k = re.sub(r'[\s\-–—.,،:()\[\]/\\*+%]', '', name)
    return k + '|' + re.sub(r'[\s]', '', size or '')


def build():
    out = []
    for page, idx, name, size, price, old, cat, unit, box, pack, note in CARDS:
        if unit and unit[1] in ('g', 'ml'):
            up = round(float(price) * 1000.0 / (unit[0] * (pack or 1)), 2)
        elif unit:
            up = round(float(price) / (unit[0] * (pack or 1)), 2)
        else:
            up = None
        row = {
            'id': 'beitelgomla-w15-p%02d-%02d' % (page, idx),
            'store': STORE,
            'name': name,
            'price': float(price),
            'oldPrice': float(old) if old else None,
            'startDate': START,
            'endDate': END,
            'dateText': DATETEXT,
            'endType': 'date',
            'category': cat,
            'image': '',
            'size': size,
            'sizeValue': unit[0] if unit else None,
            'sizeUnit': unit[1] if unit else '',
            'unitBasis': unit[2] if unit else '',
            'unitType': unit[3] if unit else '',
            'unitPrice': up,
            'packCount': pack,
            'alsoAt': [],
            'srcPage': '%s/p%02d' % (SLUG, page),
            'pageNo': page,
            'flyerFile': '%s/p%02d.jpg' % (DIR, page),
            'srcBox': box,
            'srcWeb': SRC_WEB,
            'printedDiscount': None,
            'printedSavings': None,
            'discountCalc': round((old - price) * 100.0 / old, 1) if old else None,
            'availabilityNote': None,
            'branchNote': BRANCH,
            'productKey': pkey(name, size),
        }
        if note:
            row['sizeNote'] = note
        out.append(row)
    return out


if __name__ == '__main__':
    rows = build()
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
        p = os.path.join(HERE, 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        have = {r['id'] for r in data}
        clash = [r['id'] for r in rows if r['id'] in have]
        if clash:
            print('CLASH', clash)
            sys.exit(1)
        data.extend(rows)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied %d rows -> total %d' % (len(rows), len(data)))
    else:
        print('dry run: %d rows' % len(rows))
        for r in rows:
            print(r['id'], r['name'], '|', r['size'], '|', r['price'], r['oldPrice'], '|up', r['unitPrice'], '|pc', r['packCount'])
