#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Rebuild el-mahlawy-stores / end-of-month-offers pages from the printed flyer.
Usage: python3 tools/build-el-mahlawy-eom.py [--apply] [--pages 3,4,7,10]
"""
import json, sys, os, re, unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = 'magazines/el-mahlawy-stores/end-of-month-offers'
STORE = 'الملاوي ستورز'
SRCWEB = 'https://www.wowdeals.me/eg/el-mahlawy-stores/catalogs/end-of-month-offers'
START, END = '2026-12-24', '2026-12-30'
DATETEXT = '٢٤ ديسمبر ٢٠٢٦ إلى ٣٠ ديسمبر ٢٠٢٦'

def norm(s):
    s = unicodedata.normalize('NFKD', s)
    s = ''.join(c for c in s if not unicodedata.combining(c))
    return re.sub(r'[^\w\u0600-\u06FF]+', '', s)

def pkey(name, size):
    return norm(name) + '|' + norm(size)

# page -> (category, [ (name, price, oldPrice, size, sizeValue, sizeUnit, unitBasis, unitType, packCount, box) ])
PAGES = {
 3: ('العناية الشخصية', [
  ('ريفولي صابون سائل تنظيف اليدين ٤٥٠ مل', 51.99, None, '٤٥٠ مل', 450.0, 'ml', 'لتر', 'حجم', None, [3,49,31,16]),
  ('ريفولي بادي سبلاش ٩٥ مل (أنواع)', 66.99, None, '٩٥ مل', 95.0, 'ml', 'لتر', 'حجم', None, [34,49,31,16]),
  ('ريفولي بادي سبلاش ٢٦٠ مل (أنواع)', 149.99, None, '٢٦٠ مل', 260.0, 'ml', 'لتر', 'حجم', None, [67,49,31,16]),
  ('ريفولي صابون سائل للاستحمام ٣ لتر (أنواع)', 216.99, None, '٣ لتر', 3000.0, 'ml', 'لتر', 'حجم', None, [2,72,31,20]),
  ('ريفولي صابون سائل للاستحمام ٢ لتر (أنواع)', 164.99, None, '٢ لتر', 2000.0, 'ml', 'لتر', 'حجم', None, [34,72,31,20]),
  ('ريفولي صابون سائل للاستحمام ١ لتر (أنواع)', 91.99, None, '١ لتر', 1000.0, 'ml', 'لتر', 'حجم', None, [67,72,31,20]),
 ]),
 4: ('منظفات', [
  ('باهي أوتوماتيك ٨ كيلو + ١ كيلو', 436.99, None, '٩ كجم', 9.0, 'kg', 'كجم', 'وزن', None, [1,50,31,17]),
  ('باهي أوتوماتيك ٤ كيلو + ٥٠٠ جم', 239.99, None, '٤٫٥ كجم', 4.5, 'kg', 'كجم', 'وزن', None, [34,50,31,17]),
  ('باهي أوتوماتيك ٢٫٥ كيلو + ٢٠٠ جم', 154.99, None, '٢٫٧ كجم', 2.7, 'kg', 'كجم', 'وزن', None, [67,50,31,17]),
  ('باهي مسحوق يدوي ٢ كيلو + ٢٠٠ جم', 139.99, None, '٢٫٢ كجم', 2.2, 'kg', 'كجم', 'وزن', None, [1,75,31,16]),
  ('باهي مسحوق يدوي ١٫٥ كيلو + ٢٠٠ جم', 106.99, None, '١٫٧ كجم', 1.7, 'kg', 'كجم', 'وزن', None, [34,75,31,16]),
  ('باهي مسحوق يدوي ١ كيلو + ١١٥ جم', 71.99, None, '١٫١١٥ كجم', 1.115, 'kg', 'كجم', 'وزن', None, [67,75,31,16]),
 ]),
 7: ('منظفات', [
  ('كلوروكس منظف ومطهر ٣ × ٧٠٠ مل بالروائح المختلفة', 134.99, None, '٣ × ٧٠٠ مل', 700.0, 'ml', 'لتر', 'حجم', 3, [1,29,46,21]),
  ('منظف للمطابخ بخاخ ٥٠٠ مل + منظف للحمام بخاخ ٥٠٠ مل', 189.99, None, '٢ × ٥٠٠ مل', 500.0, 'ml', 'لتر', 'حجم', 2, [50,29,46,21]),
  ('كلوروكس مبيض كيس التوفير ١ كجم (٢ قطعة)', 41.99, None, '٢ كجم', 2.0, 'kg', 'كجم', 'وزن', None, [1,50,46,23]),
  ('كلوروكس مبيض ٩٥٠ مل + كلوروكس ألوان ٩٥٠ مل', 81.99, None, '٢ × ٩٥٠ مل', 950.0, 'ml', 'لتر', 'حجم', 2, [50,50,46,23]),
  ('كلوروكس باودر ٤٥٠ جم + ٥ كلوروكس باودر ٣٠ جم (٦٠٠ جم)', 111.99, None, '٦٠٠ جم', 0.6, 'kg', 'كجم', 'وزن', None, [1,74,98,21]),
 ]),
 10: ('سكر وحلويات', [
  ('كيكو اكليير', 149.99, None, '', None, '', None, None, None, [1,17,31,22]),
  ('كامارا طوفي', 114.99, None, '', None, '', None, None, None, [34,17,31,22]),
  ('ميمو جيلي', 149.99, None, '', None, '', None, None, None, [67,17,31,22]),
  ('باي لاك ويفر', 199.99, None, '', None, '', None, None, None, [1,40,31,17]),
  ('كيكو كراميل', 159.99, None, '', None, '', None, None, None, [34,40,31,17]),
  ('تاوتاو سنجل تويست', 214.99, None, '', None, '', None, None, None, [67,40,31,17]),
  ('كامارا شيكولاتة', 159.99, None, '', None, '', None, None, None, [18,72,30,19]),
  ('لارش كراميل', 159.99, None, '', None, '', None, None, None, [52,72,29,19]),
 ]), 15: ('سكر وحلويات', [
  ('ميجا أنواع ١٢ × ٦', 59.99, None, '١٢ × ٦', None, '', None, None, None, [5,20,36,25]),
  ('بسكويت نواعم ٦ × ١٢', 26.99, None, '٦ × ١٢', None, '', None, None, None, [50,21,42,24]),
  ('بسكويت الشمدان كاتاكيتو ١٢ × ١٢', 239.99, None, '١٢ × ١٢', None, '', None, None, None, [3,50,46,34]),
  ('HD أنواع ١٢ × ٦', 59.99, None, '١٢ × ٦', None, '', None, None, None, [52,54,43,31]),
 ]), 16: ('سكر وحلويات', [
  ('كرونزو شيبس كرانشي بافس أنواع (٢ + ١ هدية)', 33.0, None, '', None, '', None, None, None, [1,14,98,82]),
 ]),
 17: ('بقالة', [
  ('ميمو مشروب بينا كولادا / توتي فروتي / موجيتو (٢ + ١ هدية)', 32.5, None, '', None, '', None, None, None, [1,4,98,61]),
  ('شاي الكابوس ٢٠٠ جم', 69.99, None, '٢٠٠ جم', 0.2, 'kg', 'كجم', 'وزن', None, [18,66,62,31]),
 ]), 13: ('سكر وحلويات', [
  ('سليبريشن ٥٥٠ جم', 699.99, None, '٥٥٠ جم', 0.55, 'kg', 'كجم', 'وزن', None, [4,28,30,24]),
  ('سليبريشن ١٦٧ جم', 189.99, None, '١٦٧ جم', 0.167, 'kg', 'كجم', 'وزن', None, [42,28,25,24]),
  ('سليبريشن ٣٤٠ جم', 354.99, None, '٣٤٠ جم', 0.34, 'kg', 'كجم', 'وزن', None, [70,28,20,24]),
  ('إم آند إمز شيكولاتة ١٥٠ جم', 159.99, None, '١٥٠ جم', 0.15, 'kg', 'كجم', 'وزن', None, [12,53,20,19]),
  ('إم آند إمز الفول السوداني ٨٢ جم', 99.99, None, '٨٢ جم', 0.082, 'kg', 'كجم', 'وزن', None, [43,53,19,19]),
  ('إم آند إمز شوكولاتة ٨٢ جم', 99.99, None, '٨٢ جم', 0.082, 'kg', 'كجم', 'وزن', None, [70,53,20,19]),
  ('إم آند إمز الفول السوداني ١٥٠ جم', 159.99, None, '١٥٠ جم', 0.15, 'kg', 'كجم', 'وزن', None, [68,73,23,19]),
 ]), 22: ('مكرونة وأرز ودقيق', [
  ('أرز مصري كرامة ٥ كجم', 169.99, None, '٥ كجم', 5.0, 'kg', 'كجم', 'وزن', None, [1,33,31,19]),
  ('أرز مصري كرامة ١ كجم', 34.99, None, '١ كجم', 1.0, 'kg', 'كجم', 'وزن', None, [34,33,31,19]),
  ('دقيق مصري كرامة ١ كجم', 29.99, None, '١ كجم', 1.0, 'kg', 'كجم', 'وزن', None, [67,33,31,19]),
  ('أرز التكية ٥ كجم', 139.99, None, '٥ كجم', 5.0, 'kg', 'كجم', 'وزن', None, [1,53,31,19]),
  ('أرز التكية ١ كجم', 31.99, None, '١ كجم', 1.0, 'kg', 'كجم', 'وزن', None, [34,53,31,19]),
  ('دقيق التكية حبة كاملة ١ كجم', 34.99, None, '١ كجم', 1.0, 'kg', 'كجم', 'وزن', None, [67,53,31,19]),
  ('أرز علو قد الأيد ٥ كجم', 139.99, None, '٥ كجم', 5.0, 'kg', 'كجم', 'وزن', None, [1,73,31,20]),
  ('أرز علو قد الأيد ١ كجم', 29.99, None, '١ كجم', 1.0, 'kg', 'كجم', 'وزن', None, [34,73,31,20]),
  ('أرز الجنوب ٩٠٠ جرام', 29.99, None, '٩٠٠ جم', 0.9, 'kg', 'كجم', 'وزن', None, [67,73,31,20]),
 ]),
 23: ('لحوم ودواجن وأسماك', [
  ('جمبري فاخر ٤٠٠ جرام', 359.99, None, '٤٠٠ جم', 0.4, 'kg', 'كجم', 'وزن', None, [6,31,29,17]),
  ('جمبري مميز ٤٠٠ جرام', 349.99, None, '٤٠٠ جم', 0.4, 'kg', 'كجم', 'وزن', None, [36,31,29,17]),
  ('جمبري بيبي ٥٠٠ جرام', 299.99, None, '٥٠٠ جم', 0.5, 'kg', 'كجم', 'وزن', None, [67,31,29,17]),
  ('جمبري سكاي كبير ٤٠٠ جرام', 314.99, None, '٤٠٠ جم', 0.4, 'kg', 'كجم', 'وزن', None, [6,49,29,18]),
  ('جمبري سكاي وسط ٤٠٠ جرام', 299.99, None, '٤٠٠ جم', 0.4, 'kg', 'كجم', 'وزن', None, [36,49,29,18]),
  ('جمبري سكاي صغير ٤٠٠ جرام', 249.99, None, '٤٠٠ جم', 0.4, 'kg', 'كجم', 'وزن', None, [67,49,29,18]),
  ('سبط ٤٠٠ جرام', 119.99, None, '٤٠٠ جم', 0.4, 'kg', 'كجم', 'وزن', None, [23,67,24,16]),
  ('كاليماري ٤٠٠ جرام', 119.99, None, '٤٠٠ جم', 0.4, 'kg', 'كجم', 'وزن', None, [67,67,29,16]),
 ]),
}

BASE_PER = {'لتر': 1000.0, 'كجم': 1.0}

def build(pages=None):
    rows = []
    for p in sorted(PAGES):
        if pages and p not in pages:
            continue
        cat, cards = PAGES[p]
        for i, (name, price, old, size, sv, su, ub, ut, pc, box) in enumerate(cards, 1):
            up = None
            if sv and ub:
                up = round(price / (sv * (pc or 1)) * BASE_PER[ub], 2)
            disc = None
            if old and old > price:
                disc = round((old - price) / old * 100)
            rows.append({
                'id': f'el-mahlawy-eom-p{p:02d}-{i:02d}',
                'store': STORE, 'name': name, 'price': price, 'oldPrice': old,
                'startDate': START, 'endDate': END, 'dateText': DATETEXT, 'endType': 'date',
                'category': cat, 'image': '', 'size': size,
                'sizeValue': sv, 'sizeUnit': su, 'unitBasis': ub, 'unitType': ut, 'unitPrice': up,
                'alsoAt': [], 'srcPage': f'{SLUG}/p{p:02d}', 'pageNo': p,
                'flyerFile': f'{SLUG}/p{p:02d}.jpg', 'srcBox': box, 'srcWeb': SRCWEB,
                'qtyText': '', 'qtyBasis': 'name', 'pricePerPiece': price,
                'productKey': pkey(name, size), 'availabilityNote': '', 'branchNote': '',
                'packCount': pc, 'printedDiscount': None, 'printedSavings': None,
                'discountCalc': disc,
            })
    return rows

def main():
    pages = None
    if '--pages' in sys.argv:
        pages = {int(x) for x in sys.argv[sys.argv.index('--pages') + 1].split(',')}
    rows = build(pages)
    for r in rows:
        print(f"{r['id']} {r['name'][:44]:46s} {r['price']:8.2f} old={str(r['oldPrice']):>8s} up={str(r['unitPrice']):>8s} box={r['srcBox']}")
    print('total', len(rows))
    if '--apply' in sys.argv:
        path = os.path.join(ROOT, 'offers.json')
        data = json.load(open(path, encoding='utf-8'))
        ids = {r['id'] for r in rows}
        data = [r for r in data if r['id'] not in ids] + rows
        json.dump(data, open(path, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
        print('applied ->', len(data))

if __name__ == '__main__':
    main()
