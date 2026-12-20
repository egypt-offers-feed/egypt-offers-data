#!/usr/bin/env python3
"""raneen/year-end-offers-sheikh-zayed: 41 rows, one printed product per page (p04-p45).

Every page of this edition carries a single product: the page is the card, so the
box runs from just under the header band (logo top-right, «عرض خاص بفرع الشيخ زايد»
top-left) down to the bottom edge, and holds the product, the Arabic caption with
its size line, the brand logo and the price badge with the struck old price.

p22 is the same tile as p21 (same product, same 1,399 / struck 1,790), so it has no
row of its own: 42 priced pages yield 41 rows.

Every tile prints «عرض خاص بفرع الشيخ زايد» - this edition is branch-specific.

Read off the tiles at full resolution; no price, date or size was computed.
"""
import json, os

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = 'year-end-offers-sheikh-zayed'
DIR = 'magazines/raneen/' + SLUG
URL = 'https://www.wowdeals.me/eg/raneen/catalogs/year-end-offers-sheikh-zayed-20-december'
START, END = '2026-12-20', '2026-12-23'
DATE_TEXT = 'العروض سارية من ٢٠ إلى ٢٣ ديسمبر ٢٠٢٦'
BOX = [0.5, 13.0, 99.0, 85.0]

ROWS = [
    {'page': 4, 'name': 'طقم جرانيت مضلع كوري ١٤ قطعة', 'price': 14999.0, 'old': 19150.0, 'size': '١٤ قطعة', 'sv': 14.0, 'su': 'pcs', 'basis': 'قطعة', 'utype': 'عدد', 'cat': 'منزل وأجهزة', 'brand': 'NEOFLAM'},
    {'page': 5, 'name': 'طقم جرانيت مشكل ١٤ قطعة', 'price': 11649.0, 'old': 12480.0, 'size': '١٤ قطعة', 'sv': 14.0, 'su': 'pcs', 'basis': 'قطعة', 'utype': 'عدد', 'cat': 'منزل وأجهزة', 'brand': 'COOKIN'},
    {'page': 6, 'name': 'طقم جرانيت ١١ قطعة', 'price': 1599.0, 'old': 1955.0, 'size': '١١ قطعة', 'sv': 11.0, 'su': 'pcs', 'basis': 'قطعة', 'utype': 'عدد', 'cat': 'منزل وأجهزة', 'brand': 'GRANDI'},
    {'page': 7, 'name': 'طقم مشكل جرانيت ٨ قطع', 'price': 1499.0, 'old': 1820.0, 'size': '٨ قطع', 'sv': 8.0, 'su': 'pcs', 'basis': 'قطعة', 'utype': 'عدد', 'cat': 'منزل وأجهزة', 'brand': 'NOUVAL'},
    {'page': 8, 'name': 'طقم صينية فرن جرانيت ٢ قطعة', 'price': 1699.0, 'old': 1950.0, 'size': '٢ قطعة', 'sv': 2.0, 'su': 'pcs', 'basis': 'قطعة', 'utype': 'عدد', 'cat': 'منزل وأجهزة', 'brand': 'master'},
    {'page': 9, 'name': 'حلة تحمير تيفلون', 'price': 299.0, 'old': 488.0, 'size': '٣ لتر - ألوان - غطاء زجاج مع شبكة تحمير', 'sv': 3000.0, 'su': 'ml', 'basis': 'لتر', 'utype': 'حجم', 'cat': 'منزل وأجهزة', 'brand': 'BimoKöK'},
    {'page': 10, 'name': 'دبل جريل جرانيت بيد بكاليت', 'price': 999.0, 'old': 1288.0, 'size': 'مقاس ٣٦ سم - ألوان', 'sv': None, 'su': '', 'basis': '', 'utype': '', 'cat': 'منزل وأجهزة', 'brand': 'ALFA'},
    {'page': 11, 'name': 'مقلاه كريب جرانيت', 'price': 699.0, 'old': 868.0, 'size': 'بكاليت - مقاس ٢٦ سم', 'sv': None, 'su': '', 'basis': '', 'utype': '', 'cat': 'منزل وأجهزة', 'brand': 'master'},
    {'page': 12, 'name': 'طقم أدوات مائدة ستانلس ٨٦ قطعة', 'price': 1999.0, 'old': 2735.0, 'size': '٨٦ قطعة - شنطة خشب', 'sv': 86.0, 'su': 'pcs', 'basis': 'قطعة', 'utype': 'عدد', 'cat': 'منزل وأجهزة', 'brand': 'dream'},
    {'page': 13, 'name': 'طقم أدوات تقطيع ٦ قطع', 'price': 649.0, 'old': 923.0, 'size': '٦ قطع - ستانلس - مقاسات', 'sv': 6.0, 'su': 'pcs', 'basis': 'قطعة', 'utype': 'عدد', 'cat': 'منزل وأجهزة', 'brand': 'SMEG'},
    {'page': 14, 'name': 'طقم صواني ميلامين ٨ قطع', 'price': 299.0, 'old': 478.0, 'size': '٨ قطع - ألوان', 'sv': 8.0, 'su': 'pcs', 'basis': 'قطعة', 'utype': 'عدد', 'cat': 'منزل وأجهزة', 'brand': ''},
    {'page': 15, 'name': 'طقم عشاء بورسلين ٢٤ قطعة', 'price': 1999.0, 'old': 2735.0, 'size': '٢٤ قطعة - لوتس - كوب', 'sv': 24.0, 'su': 'pcs', 'basis': 'قطعة', 'utype': 'عدد', 'cat': 'منزل وأجهزة', 'brand': 'LOTUS'},
    {'page': 16, 'name': 'طقم عصير زجاج تركي ازور ٧ قطع', 'price': 399.0, 'old': 600.0, 'size': '٧ قطع - ٦ كوب ٣٢٠ مللي + دورق ١٤٠٠ مللي', 'sv': 7.0, 'su': 'pcs', 'basis': 'قطعة', 'utype': 'عدد', 'cat': 'منزل وأجهزة', 'brand': 'Paşabahçe'},
    {'page': 17, 'name': 'طبق اركوبال مسطح', 'price': 60.0, 'old': 90.0, 'size': 'مستدير لومينارك فرنساوي مقاس ٢٥ سم - أسود', 'sv': None, 'su': '', 'basis': '', 'utype': '', 'cat': 'منزل وأجهزة', 'brand': 'Luminarc'},
    {'page': 18, 'name': 'بطانية مورانو ميراج ٢ طبقة', 'price': 1799.0, 'old': 2380.0, 'size': 'سادة × مطبوع طبقتين وجه حفر - ألوان - مقاس ٢٢٠×٢٤٠ سم - وزن ٦٨٠٠ جرام تقريبًا', 'sv': 6800.0, 'su': 'g', 'basis': 'كيلو جرام', 'utype': 'وزن', 'cat': 'منزل وأجهزة', 'brand': 'MORANO'},
    {'page': 19, 'name': 'بطانية مورانو كلود ٢ طبقة', 'price': 1799.0, 'old': 2320.0, 'size': 'حفر و رسومات - ألوان - مقاس ٢٢٠ × ٢٤٠ سم - وزن ٧ كيلو تقريبًا', 'sv': 7000.0, 'su': 'g', 'basis': 'كيلو جرام', 'utype': 'وزن', 'cat': 'منزل وأجهزة', 'brand': 'MORANO'},
    {'page': 20, 'name': 'طقم لحاف قطن سادة ٣ قطع', 'price': 1599.0, 'old': 2020.0, 'size': '٣ قطع - ألوان ( لحاف ٢٤٠×٢٤٠ سم + ٢ خدادية ٥٠×٧٠ سم )', 'sv': 3.0, 'su': 'pcs', 'basis': 'قطعة', 'utype': 'عدد', 'cat': 'منزل وأجهزة', 'brand': 'ALMARMOUN'},
    {'page': 21, 'name': 'بطانية مورانو طبقة واحدة', 'price': 1399.0, 'old': 1790.0, 'size': 'ألوان - ٢٢٠ × ٢٤٠ سم - ٤ كيلو تقريبًا', 'sv': 4000.0, 'su': 'g', 'basis': 'كيلو جرام', 'utype': 'وزن', 'cat': 'منزل وأجهزة', 'brand': 'MORANO'},
    {'page': 23, 'name': 'دفاية مورانو قطيفة سادة', 'price': 699.0, 'old': 893.0, 'size': 'ألوان - مقاس ٢٢٠×٢٤٠ سم - موديل كلود لاش', 'sv': None, 'su': '', 'basis': '', 'utype': '', 'cat': 'منزل وأجهزة', 'brand': 'MORANO'},
    {'page': 24, 'name': 'طقم كوفرتة بالملالية ٤ قطع', 'price': 629.0, 'old': 1208.0, 'size': '٤ قطع - كوفرتة بيكاسادة مقاس ٢٢٠×٢٤٠ سم + ملاية مايكروفايبر مقاس ٢٤٠×٢٦٠ سم + ٢ خدادية مقاس ٥٠×٧٠ سم', 'sv': 4.0, 'su': 'pcs', 'basis': 'قطعة', 'utype': 'عدد', 'cat': 'منزل وأجهزة', 'brand': ''},
    {'page': 25, 'name': 'طقم ملاية مايكروفايبر ٤ قطع', 'price': 599.0, 'old': 829.0, 'size': '٤ قطع - مطبوع - رسومات و ألوان ( ملاية مقاس ٢٤٠×٢٦٠ سم + ٢ خدادية مقاس ٥٠×٧٠ سم + مخدة مقاس ٤٥×١٨٥ سم )', 'sv': 4.0, 'su': 'pcs', 'basis': 'قطعة', 'utype': 'عدد', 'cat': 'منزل وأجهزة', 'brand': 'MORANO'},
    {'page': 26, 'name': 'طقم ملاية قطن مطبوع ٤ قطع', 'price': 399.0, 'old': 629.0, 'size': '٤ قطع - رسومات و ألوان - ملاية مقاس ٢٤٠×٢٤٠ سم + مخدة مقاس ٤٥×١٦٠ سم + ٢ خدادية مقاس ٥٥×٧٥ سم', 'sv': 4.0, 'su': 'pcs', 'basis': 'قطعة', 'utype': 'عدد', 'cat': 'منزل وأجهزة', 'brand': ''},
    {'page': 27, 'name': 'طقم مفروش سوفت شانيليا ٣ قطع', 'price': 299.0, 'old': 503.0, 'size': '٣ قطع - مفروش مقاس ٢١٠×٢٢٥ سم + ٢ خدادية مقاس ٥٥×٧٠ سم', 'sv': 3.0, 'su': 'pcs', 'basis': 'قطعة', 'utype': 'عدد', 'cat': 'منزل وأجهزة', 'brand': ''},
    {'page': 28, 'name': 'طقم ملاية مايكروفايبر ٤ قطع', 'price': 229.0, 'old': 349.0, 'size': '٤ قطع - رسومات و ألوان - ملاية مقاس ٢٢٠×٢٤٠ سم + مخدة مقاس ٤٥×١٦٠ سم + ٢ خدادية مقاس ٦٠×٨٠ سم', 'sv': 4.0, 'su': 'pcs', 'basis': 'قطعة', 'utype': 'عدد', 'cat': 'منزل وأجهزة', 'brand': 'WHITE GOLD'},
    {'page': 29, 'name': 'دفاية قطيفة سادة', 'price': 149.0, 'old': 247.0, 'size': 'ألوان - مقاس ٢٢٠×٢٣٠ سم', 'sv': None, 'su': '', 'basis': '', 'utype': '', 'cat': 'منزل وأجهزة', 'brand': ''},
    {'page': 30, 'name': 'طقم ملاية أطفال ٣ قطع', 'price': 139.0, 'old': 229.0, 'size': '٣ قطع - ملاية ١٧٠×٢٤٠ سم + مخدة ٤٠×١٢٠ سم + خدادية ٥٠×٧٠ سم', 'sv': 3.0, 'su': 'pcs', 'basis': 'قطعة', 'utype': 'عدد', 'cat': 'منزل وأجهزة', 'brand': ''},
    {'page': 31, 'name': 'طقم فوط قطن ٤ قطع', 'price': 799.0, 'old': 1253.0, 'size': '٤ قطع - ألوان - ٥٠ سم × ٩٠ سم', 'sv': 4.0, 'su': 'pcs', 'basis': 'قطعة', 'utype': 'عدد', 'cat': 'منزل وأجهزة', 'brand': ''},
    {'page': 32, 'name': 'تكييف أرتيقاي ١.٧٥ حصان', 'price': 20999.0, 'old': 26599.0, 'size': '١.٧٥ حصان - إنفرتر - بارد - بضمان الوكيل - تركيب مجاني وضمان سنتين وتوصيل مجاني وكابل ولي هدية', 'sv': None, 'su': '', 'basis': '', 'utype': '', 'cat': 'منزل وأجهزة', 'brand': 'unionaire'},
    {'page': 33, 'name': 'تكييف ١.٥ حصان', 'price': 20499.0, 'old': 21899.0, 'size': '١.٥ حصان - بارد - بضمان الوكيل - تركيب مجاني وضمان ٥ سنوات - توصيل بأقل تكلفة ١٤٩ جنيه - كابل ولي هدية', 'sv': None, 'su': '', 'basis': '', 'utype': '', 'cat': 'منزل وأجهزة', 'brand': 'FRESH'},
    {'page': 34, 'name': 'شاشه ٥٠ بوصة', 'price': 19899.0, 'old': 21449.0, 'size': '٥٠ بوصة - QLED - Smart - Google - Built In Receiver - HDMI - ضمان سنتين', 'sv': None, 'su': '', 'basis': '', 'utype': '', 'cat': 'منزل وأجهزة', 'brand': 'Haier'},
    {'page': 35, 'name': 'شاشة ٥٥ بوصة', 'price': 19899.0, 'old': 20849.0, 'size': '٥٥ بوصة - 4K SMART - Frameless - Built in Receiver - HDMI - ضمان سنتين', 'sv': None, 'su': '', 'basis': '', 'utype': '', 'cat': 'منزل وأجهزة', 'brand': 'TOSHIBA'},
    {'page': 36, 'name': 'شاشة ٤٣ بوصة', 'price': 16799.0, 'old': 17449.0, 'size': '٤٣ بوصة - Smart - Reciever UHD - 4K - HDMI - Built in Receiver - ضمان سنتين', 'sv': None, 'su': '', 'basis': '', 'utype': '', 'cat': 'منزل وأجهزة', 'brand': 'LG'},
    {'page': 37, 'name': 'ثلاجة ٢ باب', 'price': 18999.0, 'old': 19849.0, 'size': '٣٥٠ لتر - نوفروست - ضمان ٥ سنوات', 'sv': 350000.0, 'su': 'ml', 'basis': 'لتر', 'utype': 'حجم', 'cat': 'منزل وأجهزة', 'brand': 'beko'},
    {'page': 38, 'name': 'بوتاجاز ٥ شعله', 'price': 17499.0, 'old': 18049.0, 'size': '٥ شعلة - مقاس ٩٠×٦٠ سم - ضمان ٥ سنوات', 'sv': None, 'su': '', 'basis': '', 'utype': '', 'cat': 'منزل وأجهزة', 'brand': 'Midea'},
    {'page': 39, 'name': 'غسالة ملابس أوتوماتيك', 'price': 15499.0, 'old': 17219.0, 'size': '٨ كجم - إنفرتر - ١٢٠٠ لفة - ضمان ٥ سنوات', 'sv': 8000.0, 'su': 'g', 'basis': 'كيلو جرام', 'utype': 'وزن', 'cat': 'منزل وأجهزة', 'brand': 'FRESH'},
    {'page': 40, 'name': 'محضر طعام ٣٤ وظيفة', 'price': 7249.0, 'old': 8735.0, 'size': '١٠٠٠ وات - أسود - (وعاء كبة ٣ لتر + دورق خلاط ٢ لتر) - دبل فورس - ضمان سنتين', 'sv': None, 'su': '', 'basis': '', 'utype': '', 'cat': 'منزل وأجهزة', 'brand': 'Moulinex'},
    {'page': 41, 'name': 'قلاية بدون زيت', 'price': 5199.0, 'old': 6420.0, 'size': '٥ لتر - ١٥٠٠-١٥٥٠ وات - ضمان سنة', 'sv': 5000.0, 'su': 'ml', 'basis': 'لتر', 'utype': 'حجم', 'cat': 'منزل وأجهزة', 'brand': 'Tefal'},
    {'page': 42, 'name': 'كبة كهربائية', 'price': 949.0, 'old': 1285.0, 'size': '٧٠٠ وات - ١.٥ لتر', 'sv': 1500.0, 'su': 'ml', 'basis': 'لتر', 'utype': 'حجم', 'cat': 'منزل وأجهزة', 'brand': 'MEDIATECH'},
    {'page': 43, 'name': 'مكواة بخار سيراميك', 'price': 1749.0, 'old': 1899.0, 'size': '١٧٠٠ - ٢٠٠٠ وات - ضمان سنة', 'sv': None, 'su': '', 'basis': '', 'utype': '', 'cat': 'منزل وأجهزة', 'brand': 'BRAUN'},
    {'page': 44, 'name': 'Samsung Galaxy A18', 'price': 20499.0, 'old': 23949.0, 'size': '8GB/256GB - ضمان سنة', 'sv': None, 'su': '', 'basis': '', 'utype': '', 'cat': 'إلكترونيات', 'brand': 'SAMSUNG'},
    {'page': 45, 'name': 'Oraimo Earbuds', 'price': 699.0, 'old': 843.0, 'size': 'OTW-324S - ضمان سنة', 'sv': None, 'su': '', 'basis': '', 'utype': '', 'cat': 'إلكترونيات', 'brand': 'oraimo'},
]


def build():
    out = []
    for r in ROWS:
        out.append({
            'id': 'raneen-yesz-p%02d' % r['page'],
            'store': 'رنين',
            'name': r['name'],
            'price': r['price'],
            'oldPrice': r['old'],
            'startDate': START,
            'endDate': END,
            'dateText': DATE_TEXT,
            'endType': 'date',
            'category': r['cat'],
            'size': r['size'],
            'sizeValue': r['sv'],
            'sizeUnit': r['su'] or None,
            'unitBasis': r['basis'] or None,
            'unitType': r['utype'] or None,
            'unitPrice': (round(r['price'] / r['sv'] * (1000 if r['su'] in ('g','ml') else 1), 2) if r['sv'] else None),
            'packCount': None,
            'srcPage': 'raneen/%s/p%02d' % (SLUG, r['page']),
            'flyerFile': '%s/p%02d.jpg' % (DIR, r['page']),
            'pageNo': r['page'],
            'srcBox': list(BOX),
            'srcWeb': URL,
            'image': '',
            'alsoAt': [],
            'spec': r['size'],
            'discountCalc': round((r['old'] - r['price']) * 100.0 / r['old'], 1),
        })
    return out


if __name__ == '__main__':
    rows = build()
    print(json.dumps(rows, ensure_ascii=False, indent=1))
    print('rows', len(rows), file=__import__('sys').stderr)
