#!/usr/bin/env python3
"""تراجع عن دمج الكروت المتطابقة (قرار main ٢ يناير ٠٠:١٠) — كل كارت مطبوع = صف."""
import copy, json, sys

NEW = [
    # (base_id, new_id, price, old, srcBox, size, pack, sizeValue, sizeUnit, note)
    ('raneen-cb1-p18-01', 'raneen-cb1-p18-09', 2599.0, 3029.0, [2.22, 12.16, 29.97, 26.67],
     '', None, None, None,
     'الطباعة: ٢٣٠ درجة حرارة - ألواح مطلية بالسيراميك - شاشة LED — كارت تاني على نفس الصفحة بنفس الاسم بسعر ١٩٩٩ (قديم ٢٧٢٤) — صف منفصل'),
    ('raneen-cb1-p49-04', 'raneen-cb1-p49-12', 5499.0, 6695.0, [67.5, 18.0, 32.0, 18.8],
     '٩ قطع', 9, 9.0, 'pcs',
     'hazan — موديل كوري · حلل (32-24-20-18) سم + طاجن مقاس 36 سم + جريل مقاس 30 سم + مقلاة غويطة مقاس 30 سم - ٢ ماسك هدية - ألوان'),
    ('raneen-cb1-p53-10', 'raneen-cb1-p53-12', 169.0, 222.0, [35.0, 75.5, 31.0, 18.5],
     '٧٠×٢٠٠ سم', 1, 70.0, 'cm',
     'N1 Group — رسومات و ألوان - مقاس 70×200 سم'),
    ('raneen-cb1-p54-01', 'raneen-cb1-p54-12', 549.0, 748.0, [35.0, 14.0, 31.0, 19.5],
     '٢ قطع', 2, 2.0, 'pcs',
     'The New — ألوان - قطيفة - (كفر كنب صغيرة + كفر كنب كبيرة)'),
    ('raneen-cb1-p56-11', 'raneen-cb1-p56-12', 359.0, 495.0, [2.5, 75.5, 31.0, 19.0],
     'مقاس ١٢٠ سم', 3, 120.0, 'cm',
     'NICE HOME — 120 سم'),
    ('raneen-cb1-p57-07', 'raneen-cb1-p57-11', 799.0, 999.0, [2.5, 76.5, 31.0, 18.5],
     '٤ قطع', 4, 4.0, 'pcs',
     'Vanillia — ملاية 240×260 سم + ٢ خدادية 55×75 سم + مخدة 45×155 سم - ألوان'),
    ('raneen-cb1-p57-07', 'raneen-cb1-p57-12', 699.0, 849.0, [67.0, 57.5, 31.0, 19.0],
     '٤ قطع', 4, 4.0, 'pcs',
     'Vanillia — ملاية مقاس 240×260 سم + ٢ خدادية مقاس 55×75 سم + مخدة مقاس 45×155 سم - ألوان'),
    ('raneen-cb1-p58-02', 'raneen-cb1-p58-11', 939.0, 1099.0, [67.0, 13.5, 31.0, 20.0],
     '٤ قطع', 4, 4.0, 'pcs',
     'Vanillia — ألوان - ملاية مقاس 240×260 سم + ٢ خدادية مقاس 55×75 سم + مخدة مقاس 45×155 سم'),
    ('raneen-cb1-p58-03', 'raneen-cb1-p58-12', 649.0, 799.0, [2.5, 34.0, 31.0, 20.5],
     '٤ قطع', 4, 4.0, 'pcs',
     'Larie — رسومات و ألوان - ملاية مقاس 240×260 سم + ٢ خدادية مقاس 55×75 سم + مخدة مقاس 45×175 سم'),
    ('oscar-ny-p61-01', 'oscar-ny-p61-15', 204.95, 250.95, [38.6, 40.0, 15.0, 12.0],
     '٣٠ كبسولة', 30, None, None,
     'الطباعة: Jazeel Laundry Capsules 5 in 1 — 30 — تيوب تاني على نفس الصفحة بنفس الاسم'),
]

PATCH = {
    'raneen-cb1-p18-01': {'sizeNote': 'الطباعة: ٢٣٠ درجة حرارة - ألواح مطلية بالسيراميك - شاشة LED — كارت تاني على نفس الصفحة بنفس الاسم بسعر ٢٥٩٩ (قديم ٣٠٢٩) — صف منفصل'},
    'raneen-cb1-p49-04': {'sizeNote': 'hazan — موديل كوري · حلل (18-20-24-32) سم + جريل 30 سم + 2 ماست هدية — الكارت التاني بنفس الاسم بسعر ٥٤٩٩ (بدل الجريل: مقلاة ووك 30 سم) — صف منفصل'},
    'raneen-cb1-p53-10': {'sizeNote': 'N1 Group — رسومات و ألوان - مقاس 70×200 سم — الكارت التاني بنفس الاسم بسعر ١٦٩ — صف منفصل'},
    'raneen-cb1-p54-01': {'srcBox': [67.0, 14.0, 31.0, 19.5],
                          'sizeNote': 'The New — ألوان - قطيفة - (كفر كنب صغيرة + كفر كنب كبيرة) — الكارت التاني بنفس الوصف بسعر ٥٤٩ — صف منفصل'},
    'raneen-cb1-p54-02': {'srcBox': [2.5, 14.0, 31.0, 19.5]},
    'raneen-cb1-p56-11': {'srcBox': [67.0, 75.5, 31.0, 19.0],
                          'sizeNote': 'NICE HOME — 120 سم (ملاية أستك - كيس خدادية + كيس مخدة) — الكارت التاني بنفس الاسم بسعر ٣٥٩ — صف منفصل'},
    'raneen-cb1-p57-07': {'srcBox': [67.0, 76.5, 31.0, 18.5],
                          'sizeNote': 'Vanillia — ملاية 240×260 سم + ٢ خدادية 55×75 سم + مخدة 45×155 سم — كرتين تانيين بنفس الاسم والتكوين بسعر ٧٩٩ و٦٩٩ — صف منفصل لكل واحد'},
    'raneen-cb1-p58-02': {'sizeNote': 'Vanillia — ألوان - ملاية مقاس 240×260 سم + ٢ خدادية مقاس 55×75 سم + مخدة مقاس 45×155 سم — الكارت التاني بنفس الاسم والتكوين بسعر ٩٣٩ (قديم ١٠٩٩) — صف منفصل'},
    'raneen-cb1-p58-03': {'sizeNote': 'Larie — رسومات و ألوان - ملاية مقاس 240×260 سم + ٢ خدادية مقاس 55×75 سم + مخدة مقاس 45×175 سم — الكارت التاني بنفس الاسم والتكوين بسعر ٦٤٩ (قديم ٧٩٩) — صف منفصل'},
    'oscar-ny-p61-01': {'srcBox': [8.5, 33.0, 30.0, 16.5],
                        'sizeNote': 'الطباعة: Jazeel Laundry Capsules 5 in 1 — 30 — تيوب تاني على نفس الصفحة بنفس الاسم بسعر ٢٠٤٫٩٥ (قديم ٢٥٠٫٩٥) — صف منفصل'},
}


def main(apply):
    data = json.load(open('offers.json', encoding='utf-8'))
    by_id = {r['id']: r for r in data}
    new_rows = []
    for base_id, nid, price, old, box, size, pack, sv, su, note in NEW:
        assert nid not in by_id, nid
        r = copy.deepcopy(by_id[base_id])
        r.update({'id': nid, 'price': price, 'oldPrice': old, 'srcBox': box,
                  'size': size, 'sizeNote': note, 'packCount': pack,
                  'sizeValue': sv, 'sizeUnit': su,
                  'unitBasis': ('قطعة' if sv is not None else None),
                  'unitType': ('عدد' if sv is not None else None),
                  'unitPrice': (round(price / pack, 2) if sv is not None else None),
                  'discountCalc': round((old - price) / old * 100, 1)})
        new_rows.append(r)
    for rid, patch in PATCH.items():
        assert rid in by_id, rid
        by_id[rid].update(patch)
    if apply:
        data.extend(new_rows)
        open('offers.json', 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('added', len(new_rows), 'patched', len(PATCH), 'total', len(data))
    else:
        for r in new_rows:
            print(r['id'], r['price'], '/', r['oldPrice'], r['srcBox'], r['unitPrice'])


if __name__ == '__main__':
    main('--apply' in sys.argv)
