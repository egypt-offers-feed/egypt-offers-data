#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""كارفور — «عيد ميلاد كارفور ٢٤ سنة: Home, Toys & Fashion» (٢٤ صفحة؟ لا: ٤٥) ١٢ يناير ٢٠٢٧.
الصفحة فيها ٤ أو ٨ كروت: شيب عدد القطع فوق شمال، سعر قديم في مستطيل أحمر وسعر البيع في
مستطيل أصفر، بادج نسبة فوق يمين، والاسم العربي + الإنجليزي يمين السعر.
--apply يضيف الجديد بس (مفيش full replacement)."""
import json, sys

DIR = 'magazines/carrefour/24th-anniversary-home-toys-fashion-offers'
WEB = 'https://www.wowdeals.me/eg/carrefour/catalogs/24th-anniversary-home-toys-fashion-offers'
START, END = '2026-12-29', '2027-01-12'
DATETEXT = 'عروض عيد ميلاد كارفور ٢٤ سنة — من ٢٩ ديسمبر ٢٠٢٦ حتى ١٢ يناير ٢٠٢٧'
FLYER = 'عيد ميلاد كارفور ٢٤ سنة — مستلزمات المنزل والألعاب والأزياء'
CAT = 'مستلزمات المنزل والمطبخ'

# (page, idx, name, namePrinted, size, pack, price, old, badge, box[x,y,w,h], note)
P = [
 # ص٣ — ٤ كروت
 (3, 1, 'طقم عشاء بورسلين ٦٢ قطعة', 'طقم عشاء بورسلين / Porcelain Dinner Set', '', 62,
  2999.0, 5999.0, 50, [1, 3, 98, 21], 'الطباعة: 62 Pcs'),
 (3, 2, 'طقم طهي جرانيت ماستر ٢٧ قطعة', 'طقم طهي جرانيت / Granite Cooking Set — master', '', 27,
  6999.0, 12999.0, 46, [1, 26, 98, 22], 'الطباعة: 27 Pcs — master Cast Cookware — كمية محدودة'),
 (3, 3, 'طقم طهي جرانيت ماستر ١١ قطعة', 'طقم طهي جرانيت / Granite Cooking Set — master', '', 11,
  3499.0, 6750.0, 48, [1, 49, 98, 22], 'الطباعة: 11 Pcs — master Cast Cookware — كمية محدودة'),
 (3, 4, 'طقم طهي جرانيت ميلانو ١٣ قطعة', 'طقم طهي جرانيت ميلانو / Milano Granite Cooking Set', '', 13,
  2499.0, 5599.0, 55, [1, 72, 98, 22], 'الطباعة: 13 Pcs — TRUEVAL milano — فقط في كارفور'),
 # ص٤ — ٧ كروت (عمودين)
 (4, 1, 'طقم طوي جرانيت توب شيف ٢٥ قطعة', 'طقم طوي جرانيت / Granite cooking — topchef', '', 25,
  15999.0, 29000.0, 44, [1, 3, 49, 21], 'الطباعة: 25 Pcs — topchef — فقط في كارفور'),
 (4, 2, 'طقم طهي جرانيت توب شيف ١٥ قطعة', 'طقم طهي جرانيت / Granite Cooking Set — topchef', '', 15,
  8999.0, 16200.0, 44, [50, 3, 49, 21], 'الطباعة: 15 Pcs — topchef'),
 (4, 3, 'طقم طهي جرانيت توب شيف ٨ قطع', 'طقم طهي جرانيت / Granite Cooking Set — topchef', '', 8,
  3999.0, 8199.0, 51, [1, 26, 49, 22], 'الطباعة: 8 Pcs — topchef'),
 (4, 4, 'طقم طهي جرانيت مربع توب شيف ١٢ قطعة', 'طقم طهي جرانيت مربع / Square Granite Cooking Set — topchef', '', 12,
  9999.0, 14999.0, 33, [50, 26, 49, 22], 'الطباعة: 12 Pcs — topchef'),
 (4, 5, 'طقم مقلاية جرانيت توب شيف ٣ قطع', 'طقم مقلاية جرانيت / Granite Fry Pan Set — topchef', '', 3,
  1749.0, 2999.0, 41, [1, 49, 49, 22], 'الطباعة: 3 Pcs — topchef'),
 (4, 6, 'طقم طهي جرانيت توب شيف ١٠ قطع', 'طقم طهي جرانيت / Granite Cooking Set — topchef', '', 10,
  5499.0, 8999.0, 38, [50, 49, 49, 22], 'الطباعة: 10 Pcs — topchef'),
 (4, 7, 'طقم طهي جرانيت توب شيف ٧ قطع', 'طقم طهي جرانيت / Granite Cooking Set — topchef', '', 7,
  2999.0, 5555.0, 46, [50, 72, 49, 22], 'الطباعة: 7 Pcs — topchef'),
 # ص٥ — ٧ كروت
 (5, 1, 'طقم طهي جرانيت ماستر ٣٣ قطعة', 'طقم طهي جرانيت / Granite Cooking Set — master', '', 33,
  10999.0, 19999.0, 45, [1, 3, 98, 21], 'الطباعة: 33 Pcs — master Cast Cookware — فقط في كارفور'),
 (5, 2, 'طقم طهي جرانيت ماستر ١١ قطعة (بني)', 'طقم طهي جرانيت / Granite Cooking Set — master', '', 11,
  4999.0, 8500.0, 41, [1, 26, 49, 22], 'الطباعة: 11 Pcs — master — طقم بلون بني (الكارت الشمال)'),
 (5, 3, 'طقم طهي جرانيت ماستر ١١ قطعة (بنفسجي)', 'طقم طهي جرانيت / Granite Cooking Set — master', '', 11,
  4999.0, 9999.0, 50, [50, 26, 49, 22], 'الطباعة: 11 Pcs — master — طقم بلون بنفسجي (الكارت اليمين)'),
 (5, 4, 'دل جرانيت ماستر', 'دل جرانيت / Granite Double Grill — master', '', 1,
  1399.0, 2999.0, 53, [1, 49, 32, 22], 'الطباعة: 1 Pc — master'),
 (5, 5, 'طقم مقلاية جرانيت ٣ قطع', 'طقم مقلاية جرانيت / Granite Fry Pan Set', '', 3,
  1699.0, 2999.0, 43, [34, 49, 32, 22], 'الطباعة: 3 Pcs'),
 (5, 6, 'طقم طهي جرانيت ماستر ١٥ قطعة', 'طقم طهي جرانيت / Granite Cooking Set — master', '', 15,
  7999.0, 11999.0, 33, [67, 49, 32, 22], 'الطباعة: 15 Pcs — master'),
 (5, 7, 'طقم طهي جرانيت ماستر ١٠ قطع', 'طقم طهي جرانيت / Granite Cooking Set — master', '', 10,
  3999.0, 7999.0, 50, [1, 72, 98, 21], 'الطباعة: 10 Pcs — master Cast Cookware — فقط في كارفور'),
 # ص٦ — ٧ كروت
 (6, 1, 'طقم طهي جرانيت ستوري ٢٢ قطعة', 'طقم طهي جرانيت / Granite Cooking Set — Story', '', 22,
  7999.0, 15555.0, 48, [1, 3, 98, 21], 'الطباعة: 22 Pcs — Story — فقط في كارفور'),
 (6, 2, 'طقم طهي جرانيت ستوري ٢٧ قطعة', 'طقم طهي جرانيت / Granite Cooking Set — Story', '', 27,
  11999.0, 17999.0, 33, [1, 26, 98, 22], 'الطباعة: 27 Pcs — Story'),
 (6, 3, 'طقم طهي جرانيت ستوري ١١ قطعة', 'طقم طهي جرانيت / Granite Cooking Set — Story', '', 11,
  4999.0, 8499.0, 41, [1, 49, 49, 22], 'الطباعة: 11 Pcs — Story'),
 (6, 4, 'طقم طهي جرانيت ستوري ٧ قطع', 'طقم طهي جرانيت / Granite Cooking Set — Story', '', 7,
  3999.0, 6999.0, 42, [50, 49, 49, 22], 'الطباعة: 7 Pcs — Story — فقط في كارفور'),
 (6, 5, 'طقم صاج مستطيل ستوري قطعتين', 'طقم صاج مستطيل / Rectangular Oven Dishes set — Story', '', 2,
  2449.0, 3750.0, 34, [1, 72, 32, 21], 'الطباعة: 2 Pcs — Story'),
 (6, 6, 'شواية جرانيت ستوري', 'شواية جرانيت / Granite Grill — Story', '', 1,
  999.0, 1499.0, 33, [34, 72, 32, 21], 'الطباعة: 1 Pc — Story'),
 (6, 7, 'طقم توزيع سيليكون ستوري ٧ قطع', 'طقم توزيع سيليكون / Silicon Kitchen tools — Story', '', 7,
  399.0, 749.0, 46, [67, 72, 32, 21], 'الطباعة: 7 Pcs — Story — فقط في كارفور'),
 # ص٧ — ٦ كروت
 (7, 1, 'طقم طهي جرانيت + خلاط مينتا ٢٣ قطعة', 'طقم طهي جرانيت + خلاط / Granite Cooking Set + BLENDER — Mienta / PYREX', '', 23,
  9999.0, 18499.0, 45, [1, 3, 98, 21], 'الطباعة: 22+1 Pcs (٢٢ قطعة طهي + خلاط) — FREE BLENDER'),
 (7, 2, 'طقم طهي جرانيت + خلاط يدوي مينتا ٢٥ قطعة', 'طقم طهي جرانيت + خلاط يدوي / Granite Cooking Set + Hand blinder — Mienta / PYREX', '', 25,
  11999.0, 21999.0, 45, [1, 26, 98, 22], 'الطباعة: 24+1 Pcs (٢٤ قطعة طهي + خلاط يدوي) — FREE HAND BLENDER'),
 (7, 3, 'طقم طهي استانلس بايركس ١٨ قطعة', 'طقم طهي استانلس / Stainless Steel Cooking Set — PYREX', '', 18,
  10999.0, 17500.0, 37, [1, 49, 49, 22], 'الطباعة: 18 Pcs — PYREX'),
 (7, 4, 'طقم طهي استانلس بايركس ١٧ قطعة', 'طقم طهي استانلس / Stainless Steel Cooking Set — PYREX', '', 17,
  9999.0, 16999.0, 41, [50, 49, 49, 22], 'الطباعة: 17 Pcs — PYREX'),
 (7, 5, 'طقم طهي جرانيت بايركس ١١ قطعة', 'طقم طهي جرانيت / Granite Cooking Set — PYREX', '', 11,
  4999.0, 8499.0, 41, [1, 72, 49, 21], 'الطباعة: 11 Pcs — PYREX'),
 (7, 6, 'طقم طهي جرانيت ريكوبلام ٩ قطع', 'طقم طهي جرانيت / Granite Cooking Set — ReCopLam', '', 9,
  7999.0, 13999.0, 42, [50, 72, 49, 21], 'الطباعة: 9 Pcs — ReCopLam — فقط في كارفور'),
 # ص٨ — ٨ كروت
 (8, 1, 'طقم طهي جرانيت كوك شوب ١٢ قطعة', 'طقم طهي جرانيت / Granite Cooking Set — COOK SHOP', '', 12,
  12999.0, 21099.0, 38, [1, 3, 49, 21], 'الطباعة: 12 Pcs — COOK SHOP'),
 (8, 2, 'طقم طهي بيوجرانت كوك شوب ١٤ قطعة', 'طقم طهي بيوجرانت / Biogranite Cooking Set — COOK SHOP', '', 14,
  12099.0, 18999.0, 36, [50, 3, 49, 21], 'الطباعة: 14 Pcs — COOK SHOP'),
 (8, 3, 'طقم طهي بيوجرانت كوك شوب ٩ قطع', 'طقم طهي بيوجرانت / Biogranite Cooking Set — COOK SHOP', '', 9,
  6699.0, 10999.0, 39, [1, 26, 49, 22], 'الطباعة: 9 Pcs — COOK SHOP'),
 (8, 4, 'طقم طهي بيوجرانت كوك شوب ٧ قطع', 'طقم طهي بيوجرانت / Biogranite Cooking Set — COOK SHOP', '', 7,
  4999.0, 7999.0, 37, [50, 26, 49, 22], 'الطباعة: 7 Pcs — COOK SHOP'),
 (8, 5, 'طقم طهي استانلس السعيد ١٠ قطع', 'طقم طهي استانلس / Stainless Steel Cooking Set — alsaeed', '', 10,
  5199.0, 8999.0, 42, [1, 49, 49, 22], 'الطباعة: 10 Pcs — alsaeed'),
 (8, 6, 'طقم طهي استانلس السعيد ٨ قطع', 'طقم طهي استانلس / Stainless Steel Cooking Set — alsaeed', '', 8,
  3899.0, 6999.0, 44, [50, 49, 49, 22], 'الطباعة: 8 Pcs — alsaeed'),
 (8, 7, 'طقم طهي استانلس السعيد ١٧ قطعة', 'طقم طهي استانلس / Stainless Steel Cooking Set — alsaeed', '', 17,
  7949.0, 12769.0, 37, [1, 72, 49, 21], 'الطباعة: 17 Pcs — alsaeed'),
 (8, 8, 'طقم طهي استانلس السعيد ١٠ قطع (أحجام أكبر)', 'طقم طهي استانلس / Stainless Steel Cooking Set — alsaeed', '', 10,
  6799.0, 10999.0, 38, [50, 72, 49, 21], 'الطباعة: 10 Pcs — alsaeed — أحجام أكبر من طقم ١٠ قطع التاني في نفس الصفحة'),

]


def row(page, idx, name, printed, size, pack, price, old, badge, box, note):
    return {
        'store': 'كارفور', 'name': name, 'price': price, 'oldPrice': old,
        'startDate': START, 'endDate': END, 'dateText': DATETEXT, 'endType': 'date',
        'category': CAT, 'image': '', 'size': size, 'alsoAt': [],
        'srcPage': '%s/p%02d' % (DIR, page), 'flyerFile': '%s/p%02d.jpg' % (DIR, page),
        'srcBox': box, 'pageNo': page, 'srcWeb': WEB,
        'id': 'carrefour-ahf-p%02d-%02d' % (page, idx), 'flyer': FLYER,
        'namePrinted': printed, 'printedDiscount': badge, 'printedSavings': None,
        'sizeNote': note, 'packCount': pack,
        'sizeValue': None, 'sizeUnit': None, 'unitBasis': None, 'unitType': None,
        'unitPrice': None,
        'discountCalc': (round((old - price) / old * 100, 1) if old else None),
    }


def rows():
    return [row(*p) for p in P]


if __name__ == '__main__':
    new = rows()
    if '--apply' in sys.argv:
        data = json.load(open('offers.json', encoding='utf-8'))
        offers = data['offers'] if isinstance(data, dict) else data
        have = {str(r.get('id', '')) for r in offers}
        fresh = [r for r in new if r['id'] not in have]
        print('skipped', len(new) - len(fresh), 'already present')
        offers.extend(fresh)
        if isinstance(data, dict):
            data['offers'] = offers
            payload = data
        else:
            payload = offers
        open('offers.json', 'w', encoding='utf-8').write(json.dumps(payload, ensure_ascii=False, separators=(',', ':')))
        print('appended', len(fresh), 'total', len(offers))
    else:
        for r in new:
            print(r['id'], r['name'], r['price'], '/', r['oldPrice'], '| disc', r['discountCalc'], '| badge', r['printedDiscount'])
