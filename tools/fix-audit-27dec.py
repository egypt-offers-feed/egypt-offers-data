#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""تصحيحات فحص بعين العميل (٢٧ ديسمبر ٢٠٢٦) — مبنيّة على الفلاير نفسه.

١) hyper-eagle-5a81b-p11-11 «لاتيريا نسكافيه ٢+١ علبة ١٨ ظرف»:
   الكارت مطبوع «علبة ١٨ ظرف» (ص١١، ٣٤٫٩٩ / ٤٠). packCount كان ٣ مأخوذ من
   تعبير «٢+١» → بقى ١٨، وسعر الظرف ٣٤٫٩٩/١٨ = ١٫٩٤.
٢) carrefour-ye23-p11-01 «في سفن كولا ... ٣٠٠ مل»:
   الكارت عليه «1 Pc» — القطعة علبة واحدة ٣٠٠ مل بـ١٣٫٩٩، مش ١٢ × ٣٠٠ مل.
   المقاس بقى ٣٠٠ مل، والسعر للتر ٤٦٫٦٣، ومفيش packCount.
٣) metro-564eae1c «خل أبيض هارفيست ١ لتر»: كان مصنّف «مشروبات» → «بقالة».
٤) zahran-hny-p34-13 «بابيا فوط مطبخ ٥+١»: المقاس ٦ رول (٥+١)، سعر القطعة
   ٤٩٠/٦ = ٨١٫٦٧ (كان ٩٨ = /٥). السعر ٤٩٠ مطبوع على الفلاير زي ما هو.
٥) fathalla-1e18055f «بابيا فوط مطبخ ١+٥ مجاناً»: المقاس ٦ رول (٥+١)،
   سعر القطعة ١١٠/٦ = ١٨٫٣٣.
"""
import json, os

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(HERE, 'offers.json')

PATCH = {
    'hyper-eagle-5a81b-p11-11': {'packCount': 18, 'unitPrice': 1.94, 'unitType': 'عدد'},
    'carrefour-ye23-p11-01': {'size': '٣٠٠ مل', 'sizeValue': 300, 'sizeUnit': 'ml',
                              'unitBasis': 'لتر', 'unitPrice': 46.63, 'packCount': None},
    'metro-564eae1c': {'category': 'بقالة'},
    'zahran-hny-p34-13': {'size': '٦ رول (٥+١)', 'unitPrice': 81.67, 'unitType': 'عدد'},
    'fathalla-1e18055f': {'size': '٦ رول (٥+١)', 'unitPrice': 18.33, 'unitType': 'عدد'},
}

offers = json.load(open(P, encoding='utf-8'))
seen = set()
for r in offers:
    patch = PATCH.get(r['id'])
    if not patch:
        continue
    r.update(patch)
    seen.add(r['id'])
missing = set(PATCH) - seen
if missing:
    raise SystemExit('missing rows: %s' % sorted(missing))
open(P, 'w', encoding='utf-8').write(json.dumps(offers, ensure_ascii=False, separators=(',', ':')))
print('patched', len(seen), 'rows; total', len(offers))
