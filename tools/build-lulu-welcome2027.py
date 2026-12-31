#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""لولو — «ياهلا 2027 / Welcome 2027»: ٥ صفحات، ٣٧ صف.

ص١ غلاف: «عروض الخميس والجمعة فقط — يوم ٣١ ديسمبر حتى ١ يناير ٢٠٢٧».
ص٢–ص٥: شبكة كروت، كل كارت فيه سعر قديم مشطوب + سعر البيع + بادج «وفّر N%».
الكارت اللي فيه أكتر من سعر (ابو عوف «Also Available») اتاخد منه السعر الرئيسي بس
والسعر التاني مش صف لأنه مقاسه مش مطبوع.
بادج المراعي زبادي مطبوع ٢٢٪ والحساب ٢٥٪ (فرق ٣ نقط) → printedDiscount فاضي.
"""
import json, os, sys
from collections import OrderedDict

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = 'welcome-2027'
DIR = 'magazines/lulu/' + SLUG
KEY = 'lulu/' + SLUG
URL = 'https://www.wowdeals.me/eg/lulu/catalogs/welcome-2027'
START, END = '2026-12-31', '2027-01-01'
DATE_TEXT = 'ياهلا ٢٠٢٧ — الخميس والجمعة فقط، ٣١ ديسمبر ٢٠٢٦ حتى ١ يناير ٢٠٢٧'
STORE = 'لولو'

# شبكة ٣ أعمدة × ٣ صفوف (ص٢، ص٣، ص٥)؛ ص٤ فيها ٤ كروت في الصف التاني
def g3(col, row):
    xs = [(0.0, 33.3), (33.3, 66.7), (66.7, 100.0)]
    ys = [(13.9, 42.6), (42.6, 71.3), (71.3, 100.0)]
    x0, x1 = xs[col]; y0, y1 = ys[row]
    return [round(x0, 1), round(y0, 1), round(x1 - x0, 1), round(y1 - y0, 1)]

P4R1 = (15.4, 42.1); P4R2 = (42.1, 72.6); P4R3 = (72.6, 98.5)
def g4(col, row, ncol):
    x0 = 100.0 * col / ncol; w = 100.0 / ncol
    y0, y1 = {1: P4R1, 2: P4R2, 3: P4R3}[row]
    return [round(x0, 1), round(y0, 1), round(w, 1), round(y1 - y0, 1)]

# name, printed, price, old, badge, page, box, category, size, sizeValue, sizeUnit, unitBasis, unitType, packCount, note
ROWS = [
    ('رافيتا زيت خليط ١ لتر', 'Ravita Pure Blended Oil 1000ml', 74.95, 100.00, 25, 2, g3(0, 0), 'بقالة', '١ لتر', 1000, 'ml', 'لتر', 'حجم', None, ''),
    ('الضحى أرز مصري ٥ كجم', 'Al Doha Egyptian Rice 5kg', 159.95, 209.95, 24, 2, g3(1, 0), 'مكرونة وأرز ودقيق', '٥ كجم', 5000, 'g', 'كجم', 'وزن', None, ''),
    ('ابو عوف قهوة سادة فاتح - وسط - غامق ٢٠٠ جم', 'AbuAuf Plain/medplain/plain dark Cofe Bag200g', 169.95, 249.95, 32, 2, g3(2, 0), 'مشروبات', '٢٠٠ جم', 200, 'g', 'كجم', 'وزن', None,
     'الكارت فيه «Also Available» بسعر تاني ٣٢٥ ← ٢٣٩٫٩٥ بادج ٢٦٪ ومقاسه مش مطبوع → مش صف'),
    ('جلاكسى شيكولاتة بالحليب ٣٠ جم (٤+١ هدية)', 'Galaxy Smooth Milk Choc 30g 4+1', 139.95, 180.00, 22, 2, g3(0, 1), 'بسكويت وشيكولاتة', '٣٠ جم × ٥ قطع', None, None, None, None, 5, ''),
    ('المراعي زبادي ١٠٥ جم (٩+٣) ١٢ قطعة', 'Almarai Yogurt Plain 105g 9+3', 74.95, 100.00, None, 2, g3(1, 1), 'ألبان وأجبان', '١٠٥ جم × ١٢ قطعة', None, None, None, None, 12,
     'البادج المطبوع ٢٢٪ والحساب من السعرين ٢٥٪ → النسبة مش مطبوعة على الصف'),
    ('المراعي جبنة بيضاء ٥٠٠ جم أنواع', 'Almarai assorted Cheese 500gm', 44.95, 60.00, 25, 2, g3(2, 1), 'ألبان وأجبان', '٥٠٠ جم', 500, 'g', 'كجم', 'وزن', None, ''),
    ('ملوخي ستربس الدجاج ١ كجم بارد أو حار', 'Meloky chicken strips 1kg', 219.95, 280.00, 21, 2, g3(0, 2), 'مجمدات', '١ كجم', 1000, 'g', 'كجم', 'وزن', None, ''),
    ('شيدر ايرلندي ٢٥٠ جم', 'Irish Mild Cheddar 250 gm', 86.95, 112.50, 23, 2, g3(1, 2), 'ألبان وأجبان', '٢٥٠ جم', 250, 'g', 'كجم', 'وزن', None, ''),
    ('المروة مخلل مصري مشكل ١ كجم', 'ElMrava Egyptn Mixed Pickle 1kg', 14.95, 29.95, 50, 2, g3(2, 2), 'مخللات وزيتون', '١ كجم', 1000, 'g', 'كجم', 'وزن', None, ''),

    ('كيك وايت فورست صغيرة', 'White Forest Cake Small', 99.95, 170.00, 41, 3, g3(0, 0), 'حلويات', '', None, None, None, None, None,
     'الكارت مطبوع «Small» بس من غير وزن → المقاس فاضي'),
    ('شريحة بيتزا ١ قطعة', 'Pizza Slice 1 pc', 33.00, 49.95, 34, 3, g3(1, 0), 'مأكولات طازجة', '١ قطعة', None, None, None, None, 1, ''),
    ('ساندوتش شاورما عيش برجر قطعتين + كولا ٥٠٠ مل', 'Chicken Shawarma Burger Sandwich 2pc+cola 500 ml', 69.95, 89.95, 22, 3, g3(2, 0), 'مأكولات طازجة', '٢ قطعة + كولا ٥٠٠ ملل', None, None, None, None, 2, ''),
    ('سجق بقري بلدي ١ كجم', 'Beef Sausage 1kg', 329.95, 449.00, 27, 3, g3(0, 1), 'لحوم باردة', '١ كجم', 1000, 'g', 'كجم', 'وزن', None, ''),
    ('سمك بوري طازج ١ كجم', 'Fresh Mullet 1kg', 149.95, 179.95, 17, 3, g3(1, 1), 'أسماك', '١ كجم', 1000, 'g', 'كجم', 'وزن', None, ''),
    ('تفاح أصفر ايطالي ١ كجم', 'Apple Golden 1kg', 79.95, 95.00, 16, 3, g3(2, 1), 'خضار وفاكهة', '١ كجم', 1000, 'g', 'كجم', 'وزن', None, ''),
    ('برتقال عصير مصري ١ كجم', 'Local Orange 1kg', 10.95, 20.00, 45, 3, g3(0, 2), 'خضار وفاكهة', '١ كجم', 1000, 'g', 'كجم', 'وزن', None, ''),
    ('فراولة بالكيلو', 'Strawberry 1kg', 39.95, 49.95, 20, 3, g3(1, 2), 'خضار وفاكهة', '١ كجم', 1000, 'g', 'كجم', 'وزن', None, ''),
    ('النخيل قمر الدين ٤٠٠ جم', 'Al Nakhl Kamarudheen 400gm', 89.95, 130.00, 31, 3, g3(2, 2), 'مشروبات', '٤٠٠ جم', 400, 'g', 'كجم', 'وزن', None, ''),

    ('لوز ني رفيع ٢٥٠ جم', 'Almond Raw 27/30 250 gm', 172.95, 240.00, 28, 4, g4(0, 1, 3), 'بقالة', '٢٥٠ جم', 250, 'g', 'كجم', 'وزن', None, ''),
    ('بندق محمص ٢٥٠ جم', 'Hazelnut Roasted 250 gm', 199.95, 237.50, 16, 4, g4(1, 1, 3), 'بقالة', '٢٥٠ جم', 250, 'g', 'كجم', 'وزن', None, ''),
    ('مسحوق سوبيا ٢٥٠ جم', 'Sobya Powder 250 gm', 35.95, 49.95, 28, 4, g4(2, 1, 3), 'مشروبات', '٢٥٠ جم', 250, 'g', 'كجم', 'وزن', None, ''),
    ('مشمشية مقاس ٤ ٢٥٠ جم', 'Dried Apricot size 4 250 gm', 224.95, 287.95, 22, 4, g4(0, 2, 4), 'بقالة', '٢٥٠ جم', 250, 'g', 'كجم', 'وزن', None, ''),
    ('زبيب ذهبي ٢٥٠ جم', 'Golden Raisin 250 gm', 49.95, 75.00, 33, 4, g4(1, 2, 4), 'بقالة', '٢٥٠ جم', 250, 'g', 'كجم', 'وزن', None, ''),
    ('عين جمل بقشره ٢٥٠ جم', 'Walnut with Shell 250 gm', 77.95, 99.95, 22, 4, g4(2, 2, 4), 'بقالة', '٢٥٠ جم', 250, 'g', 'كجم', 'وزن', None, ''),
    ('شوكولاتة محشية بجبنة الفستق - جوز الهند ٢٥٠ جم', 'Choc Stuffed Kunafa Pistachio 250gm', 137.95, 186.95, 26, 4, g4(3, 2, 4), 'بسكويت وشيكولاتة', '٢٥٠ جم', 250, 'g', 'كجم', 'وزن', None, ''),
    ('فيبا سائل غسيل أطباق متنوع ٤ لتر', 'Feba dish wash liquid Assorted 4kg', 159.95, 225.00, 29, 4, g4(0, 3, 3), 'منظفات', '٤ لتر', None, None, None, None, None,
     'مطبوع بالعربي «٤ لتر» وبالإنجليزي «4kg» → من غير سعر وحدة'),
    ('هيد اند شولدر شامبو متنوع ٦٠٠ مل', 'Head&Shoulder Shampoo Assorted 600ml 1pc', 207.00, 309.00, 33, 4, g4(1, 3, 3), 'عناية شخصية', '٦٠٠ ملل', 600, 'ml', 'لتر', 'حجم', 1, ''),
    ('ديفا شاور جل متنوع ٢ لتر', 'Diva Shower Gel Assorted 2lt 1pc', 97.00, 199.00, 51, 4, g4(2, 3, 3), 'عناية شخصية', '٢ لتر', 2000, 'ml', 'لتر', 'حجم', 1, ''),

    ('تايد مسحوق غسيل جل متنوع ٢٫٣ كجم', 'Tide Liquid Detergent Power Gel Downy Assorted 2.3kg', 159.95, 200.00, 20, 5, g3(0, 0), 'منظفات', '٢٫٣ كجم', 2300, 'g', 'كجم', 'وزن', None, ''),
    ('طقم عشاء لوتس اركوبال ١٨ قطعة', 'Lotus Arcobal Dinner Set 18Pc', 389.00, 899.00, 57, 5, g3(1, 0), 'مستلزمات منزلية', '١٨ قطعة', None, None, None, None, 18, ''),
    ('بطانية قتال هافانا ٢٤٠×٢٢٠ سم', 'Al fattal blanket havana 240*220', 999.00, 1499.00, 33, 5, g3(2, 0), 'مفروشات', '٢٤٠×٢٢٠ سم', None, None, None, None, None, ''),
    ('دفاية جاكار ١٨٠×٢٢٠ سم', 'Al fattal Fleece Blanket Jakar 180x220', 299.00, 499.00, 40, 5, g3(0, 1), 'مفروشات', '١٨٠×٢٢٠ سم', None, None, None, None, None, ''),
    ('غلاية كهربائية برايم تك استانلس ستيل ١٫٥ لتر', 'PRIME TECH stainless steel electric kettle 1.5 liters - silver', 169.00, 349.00, 52, 5, g3(1, 1), 'منزل وأجهزة', '١٫٥ لتر', 1500, 'ml', 'لتر', 'حجم', None, ''),
    ('بوتاجاز زانوسي ستيل بلس ٥ شعلة استانلس ستيل', 'Zanussi Steel Plus Gas Cooker 5 Burners Stainless Steel - ZCG922A6XB', 13000.00, 17999.00, 28, 5, g3(2, 1), 'منزل وأجهزة', '', None, None, None, None, None, ''),
    ('سخان مياه كهربائي أوليمبيك هيرو ٥٠ لتر', 'Olympic Electric Water Heater Hero 50 liter Mechanical Control - 1500 Watt - 945105411', 3999.00, 5199.00, 23, 5, g3(0, 2), 'منزل وأجهزة', '٥٠ لتر', None, None, None, None, None, ''),
    ('محضر طعام ايدو ١٠٠٠ واط + مكواة بخار ٢٢٠٠ واط', 'Food Processor IDO 1000W 25 Functions White + Steam Iron IDO 2200W Green', 3299.00, 5399.00, 39, 5, g3(1, 2), 'منزل وأجهزة', '', None, None, None, None, None, ''),
    ('سامسونج شاشة ٣٢ بوصة سمارت HD LED', 'Samsung 32 Inch Smart TV HD LED', 7999.00, 10699.00, 25, 5, g3(2, 2), 'إلكترونيات', '٣٢ بوصة', None, None, None, None, None, ''),
]
NOTE_AVAIL = {('سامسونج شاشة ٣٢ بوصة سمارت HD LED'): 'حتى نفاد الكمية'}


def build():
    out, seen = [], {}
    for (name, printed, price, old, badge, page, box, cat, size,
         sval, sunit, basis, utype, pack, note) in ROWS:
        seen[page] = seen.get(page, 0) + 1
        row = OrderedDict()
        row['store'] = STORE
        row['name'] = name
        row['price'] = price
        row['oldPrice'] = old
        row['startDate'] = START
        row['endDate'] = END
        row['dateText'] = DATE_TEXT
        row['endType'] = 'date'
        row['category'] = cat
        row['image'] = ''
        row['size'] = size
        row['alsoAt'] = []
        row['srcPage'] = '%s/p%02d' % (DIR, page)
        row['flyerFile'] = '%s/p%02d.jpg' % (DIR, page)
        row['srcBox'] = list(box)
        row['pageNo'] = page
        row['srcWeb'] = URL
        row['id'] = 'lulu-w27-p%02d-%02d' % (page, seen[page])
        row['flyer'] = 'lulu-' + SLUG
        row['namePrinted'] = printed
        row['printedDiscount'] = badge
        row['packCount'] = pack
        row['sizeValue'] = sval
        row['sizeUnit'] = sunit
        row['unitBasis'] = basis
        row['unitType'] = utype
        row['unitPrice'] = (round(price / sval * (1000.0 if sunit in ('g', 'ml') else 1.0), 2)
                            if sval else None)
        row['discountCalc'] = round((old - price) * 100.0 / old, 1)
        if note:
            row['sizeNote'] = note
        if name in NOTE_AVAIL:
            row['availabilityNote'] = NOTE_AVAIL[name]
        out.append(row)
    return out


if __name__ == '__main__':
    rows = build()
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
        off_path = os.path.join(HERE, 'offers.json')
        offers = json.load(open(off_path, encoding='utf-8'))
        offers = [o for o in offers if not str(o.get('id', '')).startswith('lulu-w27-')]
        offers.extend(rows)
        with open(off_path, 'w', encoding='utf-8') as f:
            f.write(json.dumps(offers, ensure_ascii=False, separators=(',', ':')))
        print('applied rows %d, total offers %d' % (len(rows), len(offers)))
    else:
        for r in rows:
            print('%s %-46s %8.2f / %-9s %-22s unit=%-8s disc=%s' % (
                r['id'], r['name'][:44], r['price'], r['oldPrice'], r['size'],
                r['unitPrice'], r['printedDiscount']))
        print('rows', len(rows))
