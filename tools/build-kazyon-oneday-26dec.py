#!/usr/bin/env python3
"""كازيون — عرض اليوم الواحد: بيض أحمر ٣٠ ق (٢٦ ديسمبر) + بساطه مكرونة ١ ك (٢٧ ديسمبر).

Both are single-panel pages read from the print. The eggs card prints a saving badge
(«وفرت 11.70») and an old price 149.95 over 138.25 — 11.70 matches the two prices exactly,
so printedSavings is recorded. The pasta card prints only «اوفر سعر» with no old price.
"""
import json, re, sys

OFFERS = 'offers.json'
STORE = 'كازيون'
EGG = 'magazines/kazyon/one-day-offer-red-eggs'
PASTA = 'magazines/kazyon/one-day-offer-basata-pasta'
SRC_EGG = 'https://www.wowdeals.me/eg/kazyon/catalogs/one-day-offer-red-eggs'
SRC_PASTA = 'https://www.wowdeals.me/eg/kazyon/catalogs/one-day-offer-basata-pasta'

ROWS = [
    dict(id='kazyon-odre-p01-01', name='بيض أحمر ٣٠ ق', price=138.25, old=149.95,
         size='٣٠ ق', size_value=30.0, size_unit='pcs', unit_basis='قطعة', unit_type='عدد',
         unit_price=round(138.25 / 30, 2), category='ألبان وأجبان', printed_savings=11.7,
         page=EGG, src=SRC_EGG, start='2026-12-26', end='2026-12-26',
         date_text='عرض يوم واحد — السبت ٢٦ ديسمبر ٢٠٢٦', box=[2.0, 44.0, 58.0, 42.0]),
    dict(id='kazyon-odbp-p01-01', name='بساطه مكرونة أنواع مختلفة ١ ك', price=31.5, old=None,
         size='١ كجم', size_value=1000.0, size_unit='g', unit_basis='كجم', unit_type='وزن',
         unit_price=31.5, category='مكرونة وأرز ودقيق', printed_savings=None,
         page=PASTA, src=SRC_PASTA, start='2026-12-27', end='2026-12-27',
         date_text='عرض يوم واحد — الأحد ٢٧ ديسمبر ٢٠٢٦', box=[2.0, 44.0, 58.0, 42.0]),
]

def build():
    out = []
    for r in ROWS:
        out.append({
            'id': r['id'], 'store': STORE, 'name': r['name'], 'price': r['price'],
            'oldPrice': r['old'], 'startDate': r['start'], 'endDate': r['end'],
            'dateText': r['date_text'], 'endType': 'date', 'category': r['category'],
            'image': '', 'size': r['size'], 'alsoAt': [], 'unitPrice': r['unit_price'],
            'unitBasis': r['unit_basis'], 'sizeValue': r['size_value'], 'sizeUnit': r['size_unit'],
            'srcPage': f"{r['page']}/p01", 'srcBox': r['box'], 'pageNo': 1, 'srcWeb': r['src'],
            'flyerFile': f"{r['page']}/p01.jpg", 'printedDiscount': None,
            'printedSavings': r['printed_savings'],
        })
    return out

if __name__ == '__main__':
    rows = build()
    offers = json.load(open(OFFERS, encoding='utf-8'))
    have = {r['id'] for r in offers}
    new = [r for r in rows if r['id'] not in have]
    norm = lambda s: re.sub(r'[\s\-–—.,،:()\[\]/\\*+%×]', '', s or '')
    for r in new:
        r['productKey'] = norm(r['name']) + '|' + norm(r['size'])
    if '--apply' not in sys.argv:
        for r in new:
            print(r['id'], r['name'], r['price'], '/', r['oldPrice'], '|', r['size'], '|', r['srcBox'])
        print('new rows:', len(new), '| total would be', len(offers) + len(new))
    else:
        offers.extend(new)
        open(OFFERS, 'w', encoding='utf-8').write(json.dumps(offers, ensure_ascii=False, separators=(',', ':')))
        print('added', len(new), 'rows; total', len(offers))
