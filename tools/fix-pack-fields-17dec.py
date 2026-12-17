#!/usr/bin/env python3
"""حقول العبوة (packSize/packCount/totalQty/…) اللي مش متسقة — من اللي الاسم/الصفحة بيقوله.
main ١٧ ديسمبر ٢:٢٥ م: صلّحها؛ سعر الوحدة نفسه كان صح في كل الحالات دي.
"""
import json

FIX = {
    # «ايزيس مياه 600 مل كرتونة» — 20 × 600 مل
    'zahran-1b77c302': {'packSize': 600},
    # «المراعي هوت دوج 1 كجم 20 قطعة» — عبوة واحدة 1 كجم جواها 20 قطعة (مش 20 عبوة)
    'zahran-3a10d45c': {'packCount': 1, 'totalQty': 1000},
    # «هاريبيك 700 مل × 3»
    'zahran-5c4cad3a': {'packSize': 700},
    # «ايلانو مياه ١٢ × ١ لتر كرتونة»
    'zahran-5faea286': {'packSize': 1000, 'totalQty': 12000, 'qtyText': '١٢ × ١ لتر',
                        'pricePer100ml': 0.92, 'pricePerPiece': 9.17},
    # «ماك ديتول 1.3 لتر × 2»
    'zahran-8c089e49': {'packSize': 1300, 'totalQty': 2600, 'qtyText': '1.3 لتر × 2',
                        'pricePer100ml': 19.23},
    # سبينس fl284: كارت واحد فيه ٣ أنواع بسعر واحد — ٤٥ جم للـ«سولا» بس
    'spinneys-3a4feae7-2': {'packSize': 100, 'packUnit': 'pcs', 'packCount': 1,
                            'totalQty': 100, 'totalUnit': 'pcs'},
    'spinneys-3a4feae7-3': {'packSize': 28, 'packUnit': 'pcs', 'packCount': 1,
                            'totalQty': 28, 'totalUnit': 'pcs'},
}

if __name__ == '__main__':
    data = json.load(open('offers.json', encoding='utf-8'))
    by_id = {r['id']: r for r in data}
    missing = [i for i in FIX if i not in by_id]
    if missing:
        raise SystemExit('missing ids: ' + ', '.join(missing))
    changed = []
    for i, fields in FIX.items():
        r = by_id[i]
        for k, v in fields.items():
            if r.get(k) != v:
                changed.append((i, k, r.get(k), v))
                r[k] = v
    open('offers.json', 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
    print('rows', len(data), 'fields changed', len(changed))
    for c in changed: print(' ', c)
