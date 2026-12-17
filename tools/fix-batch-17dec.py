#!/usr/bin/env python3
"""تصحيحات main ١٧ ديسمبر ١:٢٦ م — كل تصحيح متأكد من صفحته (اتشاف بالعين قبل التعديل).
كل تعديل مكتوب صريح، والسكربت آمن يتكرر (idempotent).
"""
import json

FIX = {
    # العثيم grand-opening 10 ديسمبر ص2 — المطبوع: «جبنة ريكفور جوربيت مستورد» 200 جم
    'othaim-6b7ea0db92': {'name': 'جبنة ريكفور جوربيت مستورد'},
    # الراية hello-winter ص7 — بادج «٥ كجم» 128.00 (وبادج ١ كجم 25.95)
    'alrayah-w16-p07-41': {'name': 'العراف ارز ٥ كجم', 'size': '٥ كجم', 'sizeValue': 5000.0, 'unitPrice': 25.6},
    # الراية hello-winter ص7 — بادج «٥ كجم» 175.00 (وبادج ١ كجم 35.95)
    'alrayah-w16-p07-54': {'name': 'الساعة ارز ٥ كجم', 'size': '٥ كجم', 'sizeValue': 5000.0, 'unitPrice': 35.0},
    # العثيم fl626 — المطبوع: «سباركل شامبو ٦٠٠ مل» 81.95
    'othaim-60ec2944': {'size': '600 مل', 'sizeValue': 600.0, 'unitPrice': 136.58},
    # العثيم fl490 — البراند المطبوع: «لبنيتا» (Lábanita) حليب الطر كامل الدسم 1 لتر
    'othaim-445832ce9a': {'name': 'لبنيتا حليب الطر كامل الدسم 1 لتر',
                          'productKey': 'حليب دسم طر كامل لبنيتا|1l'},
    # زهران fl201 — «حلوة زيت قلي ٢.٢٥ لتر» 195 / 220
    'zahran-767c53e9': {'name': 'حلوه زيت قلي 2.25 لتر', 'size': '2.25لتر', 'qtyText': '2.25لتر',
                        'packSize': 2250, 'totalQty': 2250, 'sizeValue': 2250,
                        'pricePer100ml': 8.67, 'unitPrice': 86.67,
                        'productKey': 'حلوه زيت قلي|2.25l'},
    # زهران fl201 — «هدية زيت خليط ٤.٥ لتر» 410 / 422
    'zahran-1503e952': {'name': 'هدية زيت خليط 4.5 لتر', 'size': '4.5لتر', 'qtyText': '4.5لتر',
                        'packSize': 4500, 'totalQty': 4500, 'sizeValue': 4500,
                        'pricePer100ml': 9.11, 'unitPrice': 91.11,
                        'productKey': 'خليط زيت هديه|4.5l'},
    # العثيم fl616 — المطبوع «ماجي حواوشي/برجر ٣٠ جم» ومفيش عدد أكياس (main 1:31 م)
    'othaim-a3b6d101': {'name': 'ماجي حواوشي/برجر ٣٠ جم', 'size': '30 جم',
                        'sizeValue': 30.0, 'unitPrice': 415.0},
    # زهران fl201 — الخانة «الورا خل ابيض ١ لتر» 18/21 (خل مش زيت خليط)
    'zahran-a4047640': {'name': 'الورا خل ابيض 1 لتر', 'productKey': 'ابيض خل ورا|1l'},
    # العثيم fl625 — المطبوع «كلوريل الوان ١ كجم + كلوريل عادي ٧٥٠ جم» (لا «كلور» ولا «مل» ولا «هدية»)
    'othaim-f334e23d': {'name': 'كلوريل الوان ١ كجم + كلوريل عادي ٧٥٠ جم',
                        'size': '١ كجم + ٧٥٠ جم', 'sizeValue': 1750.0, 'sizeUnit': 'g',
                        'unitBasis': 'كجم', 'unitPrice': 34.26},
    # خير زمان new-year-savings ص1 — «فراولة ٥٠٠ جرام» ٢٩,٩٩ (القديم المشطوب على الصفحة ٧٩,٩٩)
    'kheir-5433f002': {'price': 29.99, 'unitPrice': 59.98},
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
    for c in changed:
        print(' ', c[0], c[1], c[2], '->', c[3])
