#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""كارفور — «عروض رمضان: بقالة ومنزل» (٣٤ صفحة) ١٢ يناير ٢٠٢٧.
كارت = منتج، سعر قديم أحمر مشطوب + سعر البيع أصفر، بادج نسبة فوق.
--apply يضيف الجديد بس (مفيش full replacement)."""
import json, sys

DIR = 'magazines/carrefour/ramadan-offers-grocery-home-care'
WEB = 'https://www.wowdeals.me/eg/carrefour/catalogs/ramadan-offers-grocery-home-care'
START, END = '2027-01-01', '2027-01-12'
DATETEXT = 'عروض رمضان — من ١ يناير ٢٠٢٧ حتى ١٢ يناير ٢٠٢٧'
FLYER = 'عروض رمضان — بقالة ومنزل'
CAT = 'بقالة'

# (page, idx, name, namePrinted, size, sizeValue, sizeUnit, unitBasis, unitType, pack,
#  price, old, badge, box[x,y,w,h], note)
P = [
 # ص١ — الغلاف وفي آخره ٦ كروت
 (1, 1, 'كرتونة رمضان ٢٠٢٧', 'RAMADAN BOX 2027 — كرتونة رمضان ٢٠٢٧', '', None, None, None, None, 1,
  199.99, None, None, [1, 47, 31, 23],
  'الطباعة: 1 Box — المكونات: ٣ مكرونة ٣٠٠ جم · ١ أرز مصري ١ كيلو · ١ زيت خليط ٧٠٠ مللي · ١ سمنة ٣٠٠ جم · ٢ شاي ٤٠ جم · ١ سكر أبيض ١ كيلو · ١ ملح ٥٠٠ جم — بدون سعر قديم مطبوع'),
 (1, 2, 'عين جمل حلواني ٢٥٠ جم', 'Walnut Q. Pastry 250g — عين جمل حلواني', '٢٥٠ جم', 250, 'g', 'كجم', 'وزن', 1,
  129.99, 149.99, 13, [33, 47, 32, 23], 'الطباعة: Walnut Q. Pastry — 250g'),
 (1, 3, 'جوز هند مطحون فاخر ٢٥٠ جم', 'Deluxe Fine Coconut 250g — جوز هند مطحون فاخر', '٢٥٠ جم', 250, 'g', 'كجم', 'وزن', 1,
  49.99, 59.99, 16, [66, 47, 33, 23], 'الطباعة: Deluxe Fine Coconut — 250g'),
 (1, 4, 'سكر الضحى أبيض ناعم ١ كجم', 'ELDOHA SUGAR 1KG — سكر الضحى أبيض ناعم', '١ كجم', 1000, 'g', 'كجم', 'وزن', 1,
  29.99, 41.99, 28, [1, 70, 31, 21], 'الطباعة: 1 Pc — ELDOHA FINE SUGAR — 1KG'),
 (1, 5, 'زيت خليط Zaza ٧٠٠ مللي', 'Zaza Mixed Oil 700ML — ظازة زيت خليط', '٧٠٠ مللي', 700, 'ml', 'لتر', 'حجم', 1,
  52.99, None, None, [33, 70, 32, 21], 'الطباعة: 1 Pc — Zaza Mixed Oil 700ML — بادج «الأفضل سعرًا» بدون سعر قديم مطبوع'),
 (1, 6, 'أرز دراهم أو المزاج ١ كجم', 'Darahem Or El Mazag Rice 1K — دراهم أو المزاج أرز ١ ك', '١ كجم', 1000, 'g', 'كجم', 'وزن', 1,
  24.99, None, None, [66, 70, 33, 21], 'الطباعة: 1 Pc — كارت واحد فيه دراهم أو المزاج (اختيار) — بادج «الأفضل سعرًا» بدون سعر قديم مطبوع'),
 # ص٣ — ١١ صف (ياميش رمضان — مكسرات)
 (3, 1, 'بندق مقشر ٢٥٠ جم', 'HAZELNUT — بندق مقشر', '٢٥٠ جم', 250, 'g', 'كجم', 'وزن', 1,
  199.99, 224.99, 11, [1, 5, 49, 26], 'الطباعة: 250 g — Hazelnut'),
 (3, 2, 'لوز مقشر ٢٥٠ جم (٢٧/٣٠)', 'Almonds 27/30 — لوز مقشر', '٢٥٠ جم', 250, 'g', 'كجم', 'وزن', 1,
  179.99, 199.99, 10, [50, 5, 49, 26], 'الطباعة: 250 g — Almonds 27/30'),
 (3, 3, 'سوداني ٢٥٠ جم', 'Peanuts — سوداني', '٢٥٠ جم', 250, 'g', 'كجم', 'وزن', 1,
  39.99, 49.99, 20, [1, 31, 49, 21], 'الطباعة: 250 g — Peanuts'),
 (3, 4, 'كاجو محمص ٢٥٠ جم', 'Cashews Roasted — كاجو محمص', '٢٥٠ جم', 250, 'g', 'كجم', 'وزن', 1,
  219.99, 269.99, 18, [50, 31, 49, 21], 'الطباعة: 250 g — Cashews Roasted'),
 (3, 5, 'عين جمل حصبي ٢٥٠ جم', 'Walnut in Shell — عين جمل حصبي', '٢٥٠ جم', 250, 'g', 'كجم', 'وزن', 1,
  79.99, 89.99, 11, [1, 53, 49, 20], 'الطباعة: 250 g — Walnut in Shell'),
 (3, 6, 'لوز حصبي ٢٥٠ جم', 'Almonds IN SHELL — لوز حصبي', '٢٥٠ جم', 250, 'g', 'كجم', 'وزن', 1,
  74.99, 99.99, 25, [50, 53, 49, 20], 'الطباعة: 250 g — Almonds IN SHELL'),
 (3, 7, 'فول سوداني مقطع ٢٥٠ جم', 'Peanuts Segmentad 250G — فول سوداني مقطع', '٢٥٠ جم', 250, 'g', 'كجم', 'وزن', 1,
  42.50, 59.99, 29, [1, 73, 15, 21], 'الطباعة: 1 Pc — Peanuts Segmentad 250G — Abu Auf / التوفيق'),
 (3, 8, 'فول سوداني مقطع ٥٠٠ جم', 'Peanuts Segmentad 500G — فول سوداني مقطع', '٥٠٠ جم', 500, 'g', 'كجم', 'وزن', 1,
  84.99, None, None, [16, 84, 9, 5], 'الطباعة: متوفر أيضًا — Peanuts Segmentad 500G — 84.99 جنيه (بدون سعر قديم مطبوع)'),
 (3, 9, 'ابو عوف مكسرات مشكلة ٢٠٠ جم', 'Mix Nuts 200Gr — ابو عوف مكسرات مشكلة', '٢٠٠ جم', 200, 'g', 'كجم', 'وزن', 1,
  289.99, 329.90, 12, [26, 73, 25, 21], 'الطباعة: 1 Pc — Abu Auf — Mix Nuts 200Gr'),
 (3, 10, 'ابو عوف عين جمل مقشر ني ٢٠٠ جم', 'Walnut 200Gr — ابو عوف عين جمل مقشر ني', '٢٠٠ جم', 200, 'g', 'كجم', 'وزن', 1,
  219.99, 244.99, 10, [51, 73, 25, 21], 'الطباعة: 1 Pc — Abu Auf — Walnut 200Gr'),
 (3, 11, 'ابو عوف لوز مقشر ني ٢٠٠ جم', 'Almonds 200Gm — ابو عوف لوز مقشر ني', '٢٠٠ جم', 200, 'g', 'كجم', 'وزن', 1,
  234.99, 264.99, 11, [76, 73, 23, 21], 'الطباعة: 1 Pc — Abu Auf — Almonds 200Gm'),
 # ص٤ — ٧ صف (قمر الدين)
 (4, 1, 'قمر الدين سامو', 'Kamar Al Din Samo — قمر الدين سامو', '', None, None, None, None, 1,
  139.99, 159.99, 12, [1, 5, 49, 26], 'الطباعة: 1 Pack — SAMO — KAMR ALDIN EXTRA — الوزن مش مطبوع على الكارت'),
 (4, 2, 'قمر الدين حاج عرفه', 'Kamar Al Din Haj Arafa — قمر الدين حاج عرفه', '', None, None, None, None, 1,
  119.99, 139.99, 14, [50, 5, 49, 45], 'الطباعة: 1 Pack — قمر الدين حاج عرفه — الوزن مش مطبوع على الكارت'),
 (4, 3, 'قمر الدين ابو عوف ٤٠٠ جم', 'Kamar al din Abu Auf 400 gm — قمر الدين ابو عوف', '٤٠٠ جم', 400, 'g', 'كجم', 'وزن', 1,
  134.99, 159.99, 15, [1, 31, 49, 21], 'الطباعة: 1 Pack — Abu Auf — 400 gm'),
 (4, 4, 'قمر الدين سوري توليدو', 'Syrian Kamar El Din Talido — قمر الدين سوري توليدو', '', None, None, None, None, 1,
  89.99, 104.99, 14, [1, 53, 49, 21], 'الطباعة: 1 Pack — توليدو — سوري — الوزن مش مطبوع على الكارت'),
 (4, 5, 'قمر الدين الجندول ٤٠٠ جم سوري', 'SAYRAIN Kamar ElDin Al Gondola — قمر الدين الجندول ٤٠٠ جم', '٤٠٠ جم', 400, 'g', 'كجم', 'وزن', 1,
  74.99, 89.99, 16, [50, 53, 49, 21], 'الطباعة: 1 Pack — الجندول — 400 جم — سوري'),
 (4, 6, 'قمر الدين الهنا/فرح', 'Kamar Eldin Farah Hana — قمر الدين الهنا/فرح', '', None, None, None, None, 1,
  49.99, 59.99, 16, [1, 74, 49, 20], 'الطباعة: 1 Pack — كارت واحد فيه الهنا أو فرح (اختيار) — الوزن مش مطبوع'),
 (4, 7, 'قمر الدين النجمة السورية/حكاية', 'KAMARUDDIN SYRIAN STAR/HIKAYA — قمر الدين النجمة السورية/حكاية', '', None, None, None, None, 1,
  39.99, 49.99, 20, [50, 74, 49, 20], 'الطباعة: 1 Pack — كارت واحد فيه النجمة السورية أو حكاية (اختيار) — الوزن مش مطبوع'),
 # ص٥ — ٧ صف (ياميش — فواكه مجففة)
 (5, 1, 'قراصيا ٢٥٠ جم (٦٠/٥٠)', 'Prunes 50/60 — قراصيا', '٢٥٠ جم', 250, 'g', 'كجم', 'وزن', 1,
  84.99, 99.99, 15, [1, 5, 49, 45], 'الطباعة: 250 g — Prunes 50/60'),
 (5, 2, 'مشمشية ٢٥٠ جم (مقاس ٨)', 'APRICOT DRIED size 8 — مشمشية', '٢٥٠ جم', 250, 'g', 'كجم', 'وزن', 1,
  169.99, 189.99, 10, [50, 5, 49, 20], 'الطباعة: 250 g — Apricot Dried size 8'),
 (5, 3, 'مزرجي تين مجفف ٢٥٠ جم', 'MAZEEJ DRIED FIGS 250G — مزرجي تين مجفف', '٢٥٠ جم', 250, 'g', 'كجم', 'وزن', 1,
  169.99, 199.99, 15, [50, 26, 49, 26], 'الطباعة: 1 Pack — Mazeej Dried Figs 250G'),
 (5, 4, 'زبيب بناتي ٢٥٠ جم', 'Raisin Yellow (Banaty Grapes) — زبيب بناتي', '٢٥٠ جم', 250, 'g', 'كجم', 'وزن', 1,
  64.99, 79.99, 18, [1, 51, 49, 22], 'الطباعة: 250 g — Raisin Yellow (Banaty Grapes)'),
 (5, 5, 'زبيب أسود ٢٥٠ جم', 'Raisins Black — زبيب أسود', '٢٥٠ جم', 250, 'g', 'كجم', 'وزن', 1,
  44.99, 54.99, 18, [50, 51, 49, 22], 'الطباعة: 250 g — Raisins Black'),
 (5, 6, 'زبيب أبيض ٢٥٠ جم', 'White Raisin — زبيب أبيض', '٢٥٠ جم', 250, 'g', 'كجم', 'وزن', 1,
  42.99, 49.99, 14, [1, 73, 49, 22], 'الطباعة: 250 g — White Raisin'),
 (5, 7, 'زبيب أحمر ٢٥٠ جم', 'Red Raisins — زبيب أحمر', '٢٥٠ جم', 250, 'g', 'كجم', 'وزن', 1,
  44.99, 54.99, 18, [50, 73, 49, 22], 'الطباعة: 250 g — Red Raisins'),
]


def unit_price(price, sv, su):
    if not sv or not su:
        return None
    q = sv / 1000.0 if su in ('g', 'ml') else float(sv)
    return round(price / q, 2) if q else None


def row(page, idx, name, printed, size, sv, su, basis, utype, pack, price, old, badge, box, note):
    return {
        'store': 'كارفور', 'name': name, 'price': price, 'oldPrice': old,
        'startDate': START, 'endDate': END, 'dateText': DATETEXT, 'endType': 'date',
        'category': CAT, 'image': '', 'size': size, 'alsoAt': [],
        'srcPage': '%s/p%02d' % (DIR, page), 'flyerFile': '%s/p%02d.jpg' % (DIR, page),
        'srcBox': box, 'pageNo': page, 'srcWeb': WEB,
        'id': 'carrefour-ram-p%02d-%02d' % (page, idx), 'flyer': FLYER,
        'namePrinted': printed, 'printedDiscount': badge, 'printedSavings': None,
        'sizeNote': note, 'packCount': pack,
        'sizeValue': sv, 'sizeUnit': su, 'unitBasis': basis, 'unitType': utype,
        'unitPrice': unit_price(price, sv, su),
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
            print(r['id'], r['name'], r['price'], '/', r['oldPrice'], '| disc', r['discountCalc'],
                  '| badge', r['printedDiscount'], '| unit', r['unitPrice'], r['unitBasis'])
