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
