#!/usr/bin/env python3
"""تفصيل كروت تانية مسجّلة في sizeNote (ص٢٠ ALTA ١٢٤٩ · ص٢٢ ZANUSSI غسالة ١٥٤٩٩) + تصحيح بوكسات ص٢٠."""
import copy, json, sys

NEW = [
    ('raneen-cb1-p20-03', 'raneen-cb1-p20-09', 1249.0, 1369.0, [2.22, 39.61, 29.97, 27.06],
     'الطباعة: ٣ سرعات - ١٨٠٠ وات — الكارت التاني على نفس الصفحة بنفس الاسم بسعر ١٤٩٩ (قديم ١٦١٩) — صف منفصل'),
    ('raneen-cb1-p22-04', 'raneen-cb1-p22-13', 15499.0, 18249.0, [66.59, 38.43, 31.08, 19.61],
     'الطباعة: ٨ كيلو - ١٢٠٠ لفة — الكارت التاني على نفس الصفحة بنفس الاسم بسعر ١٤٩٩٩ (قديم ١٧٩٤٩) — صف منفصل'),
]

PATCH = {
    'raneen-cb1-p20-03': {'sizeNote': 'الطباعة: ٣ سرعات - ١٨٠٠ وات — الكارت التاني على نفس الصفحة بنفس الاسم بسعر ١٢٤٩ (قديم ١٣٦٩) — صف منفصل'},
    'raneen-cb1-p20-04': {'srcBox': [34.41, 39.61, 30.52, 27.06]},
    'raneen-cb1-p20-05': {'srcBox': [66.59, 39.61, 31.08, 27.06]},
    'raneen-cb1-p22-04': {'sizeNote': 'الطباعة: ٨ كيلو - ١٢٠٠ لفة — الكارت التاني على نفس الصفحة بنفس الاسم بسعر ١٥٤٩٩ (قديم ١٨٢٤٩) — صف منفصل'},
}


def main(apply):
    data = json.load(open('offers.json', encoding='utf-8'))
    by_id = {r['id']: r for r in data}
    new_rows = []
    for base_id, nid, price, old, box, note in NEW:
        assert nid not in by_id, nid
        r = copy.deepcopy(by_id[base_id])
        r.update({'id': nid, 'price': price, 'oldPrice': old, 'srcBox': box,
                  'sizeNote': note, 'discountCalc': round((old - price) / old * 100, 1)})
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
            print(r['id'], r['price'], '/', r['oldPrice'], r['srcBox'])


if __name__ == '__main__':
    main('--apply' in sys.argv)
