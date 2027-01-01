#!/usr/bin/env python3
"""بناء صفوف كتالوج رنين egp-200-home-essentials-offer-1 (٢٦ صفحة، منتج واحد لكل صفحة، كلها ٢٠٠ جنيه).

الصفحات ١، ٨، ١٦، ٢٠، ٢٥ أغلفة/فواصل — مفيش صفوف.
"""
import json, sys

DIR = 'magazines/raneen/egp-200-home-essentials-offer-1'
STORE = 'رنين'
SLUG = 'egp-200-home-essentials-offer-1'
SRCWEB = 'https://www.wowdeals.me/eg/raneen/catalogs/egp-200-home-essentials-offer-1'
START = '2027-01-03'
END = '2027-01-04'
DATETEXT = '٣ يناير ٢٠٢٧ — ٤ يناير ٢٠٢٧'
CAT = 'منزل وأجهزة'
PRICE = 200

# (page, name, packCount, size, sizeNote)
ROWS = [
    (2, 'مقلاية كريب جرانيت ٢٦ سم', None, '٢٦ سم', 'يد بلاستيك - ألوان'),
    (3, 'طقم أطباق بلاستيك ٧ قطع', 7, '', 'مربعة - مقاسات - ألوان'),
    (4, 'طقم أطباق زجاج ٧ قطع', 7, '', 'شكل سمكة - طبق كبير + ٦ طبق صغير'),
    (5, 'جزامة بلاستيك ٥ رفوف', None, '٩٠×٦٠×٣٠ سم', 'جراب قماش - قطعة واحدة'),
    (6, 'صينية بيتزا ألومنيوم مستديرة', None, '٣٦ سم', ''),
    (7, 'صينية عشاء ستانلس مستديرة', None, '٧٠ سم', ''),
    (9, 'طقم مقلاية ألومنيوم ٢ قطعة ٢٦/٢٢ سم', 2, '', 'يد ستانلس'),
    (10, 'طقم مقلاية ألومنيوم ٢ قطعة ٢٨/١٨ سم', 2, '', 'مقلاية عميقة ٢٨ سم + مقلاية ١٨ سم'),
    (11, 'صينية فرن ألومنيوم جامبو', None, '٣٢ سم', ''),
    (12, 'طقم صواني تقديم ٥ قطع ستانلس', 5, '', 'مقاس (٢٧-٢٩-٣٢-٣٥-٤٠٫٥) سم'),
    (13, 'طبق بورسلين مغربي مسطح', None, '٢٦٫٥ سم', ''),
    (14, 'سرفيس بورسلين مربع', None, '٢٣×١٨ سم', 'بيدين'),
    (15, 'بولة تقديم بورسلين بيضاوي', None, '٢٣×١٥ سم', 'بيدين - أشكال مغربي - عمق ٥ سم'),
    (17, 'طقم خشاف زجاج مزخرف ٧ قطع', 7, '', '٦ بولة مقاس ١٠ + بولة كبيرة مقاس ١٩ سم - مستدير - ألوانتك'),
    (18, 'طقم كأس عصير زجاج ٦ قطع ٢٢٠ مللي', 6, '', ''),
    (19, 'طقم أكواب زجاج ٢٤ قطعة', 24, '', '٦ شوب عصير ٢٥٠ مللي + ٦ كوب وسط ٣١٠ مللي + ٦ كوب وسط ٢٩٠ مللي + ٦ كوب ١٥٠ مللي'),
    (21, 'طقم كأس عصير زجاج ٦ قطع ٢٤٠ مللي', 6, '', 'تبويب توستد - حفر'),
    (22, 'طقم شوب زجاج ٦ قطع دينمكس ٣٣٧ مللي', 6, '', 'حفر - ألوان'),
    (23, 'طقم مج زجاج ٦ قطع', 6, '', 'شكل ميكرفون مزخرف ٢٥٠ مللي'),
    (24, 'طقم شوب زجاج ٦ قطع إماراتي ٣١٠ مللي', 6, '', ''),
    (26, 'طقم مج شاي زجاج بالطبق ١٢ قطعة', 12, '', '٦ مج شاي ٢٢٠ مللي + ٦ طبق'),
]


def build():
    out = []
    for page, name, pack, size, note in ROWS:
        out.append({
            'store': STORE, 'name': name, 'price': PRICE, 'oldPrice': None,
            'startDate': START, 'endDate': END, 'dateText': DATETEXT, 'endType': 'date',
            'category': CAT, 'image': '', 'size': size, 'alsoAt': [],
            'srcPage': '%s/p%02d' % (DIR, page),
            'flyerFile': '%s/p%02d.jpg' % (DIR, page),
            'srcBox': [0, 0, 100, 100], 'pageNo': page, 'srcWeb': SRCWEB,
            'id': 'raneen-egp200-p%02d' % page, 'flyer': SLUG,
            'namePrinted': '', 'printedDiscount': None, 'printedSavings': None,
            'sizeNote': note, 'packCount': pack,
            'sizeValue': None, 'sizeUnit': None, 'unitBasis': None, 'unitType': None,
            'unitPrice': None, 'discountCalc': None,
        })
    return out


def main():
    rows = build()
    for r in rows:
        print(r['id'], r['name'], r['price'], r['size'], r['packCount'] or '')
    if '--apply' not in sys.argv:
        print('dry run — pass --apply'); return
    data = json.load(open('offers.json'))
    data = [r for r in data if not r['id'].startswith('raneen-egp200-')]
    data.extend(rows)
    json.dump(data, open('offers.json', 'w'), ensure_ascii=False, indent=1)
    idx = json.load(open('magazines/index.json'))
    idx['raneen/' + SLUG] = {
        'cover': 'p01.jpg', 'dir': DIR, 'end': END, 'endDate': END, 'pages': 26,
        'srcWeb': SRCWEB, 'start': START, 'store': STORE, 'title': 'عروض يناير ٢٠٢٧',
    }
    json.dump(idx, open('magazines/index.json', 'w'), ensure_ascii=False, indent=1, sort_keys=True)
    print('applied', len(rows), 'total', len(data))


if __name__ == '__main__':
    main()
