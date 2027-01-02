# -*- coding: utf-8 -*-
"""لولو: breakfast-festival — ٣ صفحات، مهرجان الفطار ٢–٩ يناير ٢٠٢٧.

ص١: ٤ ساندوتشات (فول، فلافل، بطاطس مقلية، بطاطس مهروسة) — من غير وزن مطبوع.
ص٢: كرواسون، مناقيش (خضار / زعتر — نكهتين بالاسم = صف لكل واحدة)، شريحة بيتزا، توست (أبيض / بني = صفين).
ص٣: عصير برتقال ٥٠٠ مل و٢٥٠ مل (سعرين على كارت واحد)، ساندوتش كلوب هاوس، سلطة فواكه ٢٥٠ جم، معجنات جبنة ١ كجم.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'لولو'
SLUG = 'lulu/breakfast-festival'
DIR = 'magazines/' + SLUG
START, END = '2027-01-02', '2027-01-09'
SRC_WEB = 'https://www.wowdeals.me/eg/lulu/catalogs/breakfast-festival'
DATETEXT = 'مهرجان الفطار — من ٢ حتى ٩ يناير ٢٠٢٧'
CAT = 'مأكولات طازجة'
FLYER = 'lulu-breakfast-festival'

# (page, idx) -> (name, price, size, sizeValue, sizeUnit, unitBasis, unitType, unitPrice, packCount, namePrinted, note)
P = {
    (1, 1): ('ساندوتش فول', 9.95, '', None, None, None, None, None, None, 'Foul Sandwich', None),
    (1, 2): ('ساندوتش فلافل', 9.95, '', None, None, None, None, None, None, 'Falafel Sandwich', None),
    (1, 3): ('ساندوتش بطاطس مقلية', 11.95, '', None, None, None, None, None, None, 'Potato Fries Sandwich', None),
    (1, 4): ('ساندوتش بطاطس مهروسة', 11.95, '', None, None, None, None, None, None, 'Mashed Potato Sandwich', None),
    (2, 1): ('كرواسون بالزبدة ١ قطعة', 29.95, '', None, None, None, None, None, 1, 'Butter Croissant 1Pc', 'الكارت مطبوع ١ قطعة من غير وزن'),
    (2, 2): ('مناقيش خضار كبيرة ١ قطعة', 24.95, '', None, None, None, None, None, 1, 'Manakish Vegetable big 1pc', 'نكهتين بالاسم على كارت واحد → صف لكل نكهة'),
    (2, 3): ('مناقيش زعتر كبيرة ١ قطعة', 24.95, '', None, None, None, None, None, 1, 'Manakish Zaatar big 1pc', 'نكهتين بالاسم على كارت واحد → صف لكل نكهة'),
    (2, 4): ('شريحة بيتزا سوبر سوبريم ١ قطعة', 34.95, '', None, None, None, None, None, 1, 'Pizza Super Supreme Slice 1pc', 'الكارت مطبوع ١ قطعة من غير وزن'),
    (2, 5): ('توست أبيض وسط ١ قطعة', 31.95, '', None, None, None, None, None, 1, 'White Toast Medium 1pc', 'أبيض/بني على كارت واحد → صف لكل واحد'),
    (2, 6): ('توست بني وسط ١ قطعة', 31.95, '', None, None, None, None, None, 1, 'Brown Toast Medium 1pc', 'أبيض/بني على كارت واحد → صف لكل واحد'),
    (3, 1): ('عصير برتقال ٥٠٠ مل', 29.95, '٥٠٠ مل', 500, 'ml', 'لتر', 'حجم', 59.9, None, 'Fresh Orange Juice 500 ml', None),
    (3, 2): ('عصير برتقال ٢٥٠ مل', 16.95, '٢٥٠ مل', 250, 'ml', 'لتر', 'حجم', 67.8, None, 'Fresh Orange Juice 250ml', None),
    (3, 3): ('ساندوتش كلوب هاوس', 54.95, '', None, None, None, None, None, None, 'Club House Sandwich', None),
    (3, 4): ('سلطة فواكه ٢٥٠ جم', 29.95, '٢٥٠ جم', 250, 'g', 'كجم', 'وزن', 119.8, None, 'Fruit Salad 250 gm', None),
    (3, 5): ('معجنات جبنة ١ كجم', 125.0, '١ كجم', 1.0, 'kg', 'كجم', 'وزن', 125.0, None, 'Cheese Moagnate 1 kg', None),
}

BOXES = {
    (1, 1): [5.8, 32.9, 43.1, 30.7],
    (1, 2): [50.5, 32.9, 43.2, 30.7],
    (1, 3): [5.8, 65.4, 43.1, 30.7],
    (1, 4): [50.5, 65.4, 43.2, 30.7],
    (2, 1): [5.8, 32.9, 43.1, 30.7],
    (2, 2): [50.5, 32.9, 43.2, 30.7],
    (2, 3): [50.5, 32.9, 43.2, 30.7],
    (2, 4): [5.8, 65.4, 43.1, 30.7],
    (2, 5): [50.5, 65.4, 43.2, 30.7],
    (2, 6): [50.5, 65.4, 43.2, 30.7],
    (3, 1): [5.5, 34.3, 42.5, 16.2],
    (3, 2): [5.5, 50.5, 42.5, 15.1],
    (3, 3): [50.5, 34.3, 43.2, 31.3],
    (3, 4): [5.5, 65.6, 42.5, 30.6],
    (3, 5): [50.5, 65.6, 43.2, 30.6],
}


def pkey(name):
    return re.sub(r'[\s\-–—.,،:()\[\]/\\*+%"]', '', name) + '|'


def rows():
    out = []
    for (pg, idx), v in sorted(P.items()):
        name, price, size, sv, su, ub, ut, up, pc, printed, note = v
        r = {
            'id': 'lulu-bf-p%02d-%02d' % (pg, idx),
            'store': STORE, 'name': name,
            'price': price, 'oldPrice': None,
            'startDate': START, 'endDate': END, 'dateText': DATETEXT,
            'endType': 'date', 'category': CAT, 'image': '',
            'size': size, 'alsoAt': [],
            'srcPage': '%s/p%02d' % (DIR, pg), 'pageNo': pg,
            'flyerFile': '%s/p%02d.jpg' % (DIR, pg),
            'srcBox': BOXES[(pg, idx)],
            'srcWeb': SRC_WEB,
            'flyer': FLYER, 'namePrinted': printed,
            'printedDiscount': None, 'printedSavings': None,
            'discountCalc': None,
            'packCount': pc,
            'sizeValue': sv, 'sizeUnit': su,
            'unitBasis': ub, 'unitType': ut, 'unitPrice': up,
            'productKey': pkey(name),
        }
        if note:
            r['sizeNote'] = note
        elif not size:
            r['sizeNote'] = 'الكارت من غير وزن مطبوع → المقاس فاضي'
        out.append(r)
    return out


if __name__ == '__main__':
    rs = rows()
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
        p = os.path.join(HERE, 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        byid = {r['id']: r for r in rs}
        add = [r for r in rs if r['id'] not in {x['id'] for x in data}]
        data = [byid.get(x['id'], x) for x in data] + add
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied %d rows -> total %d' % (len(add), len(data)))
    else:
        print('dry run: %d rows' % len(rs))
        for r in rs:
            print(r['id'], r['name'], r['price'], r['size'], r['unitPrice'])
