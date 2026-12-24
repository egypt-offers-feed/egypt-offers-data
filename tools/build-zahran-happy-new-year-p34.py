#!/usr/bin/env python3
"""zahran-market / happy-new-year, page 34 (حفاضات مولفيكس + مناديل وورقيات) - 20 cards, 4 bands.

Band 1 (7 cards): Molfix Premium / Jumbo / Pants with multi-size labels; two of them are
"جونيور" variants that print their own price badge (495 and 499) over the same label block,
so they get their own rows. Band 2 (4 cards): Molfix Mega + Pants Mega + a junior badge (485)
and Molped Family long pads. Band 3 (5 cards): Molped daily care, Papia/Familia kitchen towels
and Familia toilet paper. Band 4 (4 cards): Papia / Familia facial tissues "٥٠٠ × N".

Diaper labels print size ranges ("وسط أو ماكسى ...") and counts that the flyer sometimes
prints ambiguously; where the count could not be read with certainty the doubtful
parenthetical is dropped rather than guessed (sizeValue stays None).
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = 'p34'
PAGENO = 34
STORE = 'زهران ماركت'
SLUG = 'zahran-market/happy-new-year'
DIR = 'magazines/zahran-market/happy-new-year'
SRC_WEB = 'https://www.wowdeals.me/eg/zahran-market/catalogs/happy-new-year'
START, END = '2026-12-24', '2027-01-09'
DATETEXT = '٢٤ ديسمبر ٢٠٢٦ - ٩ يناير ٢٠٢٧'
BRANCH = 'الإسكندرية · القاهرة · الدلتا · السكة'
CAT_BABY = 'حاجات الأطفال'
CAT_PAPER = 'مناديل وورقيات'
CAT_CARE = 'العناية الشخصية'

# (card, name, price, old, size, sizeValue, sizeUnit, packCount, printedDiscount, sizeNote, box, category)
# box = [x%, y%, w%, h%] measured on the 1650x1650 page.
CARDS = [
    (1, 'مولفيكس بريميوم جامبو وسط أو ماكسى أو كبير جدا (٥٤ أو ٦٤ ق)', 434.0, 495.0,
     '٥٤ أو ٦٤ قطعة', None, None, 1, None, None, [0.5, 27.6, 22.2, 21.5], CAT_BABY),
    (2, 'مولفيكس بريميوم جامبو كبير (٥٦ ق)', 500.0, 722.0,
     '٥٦ قطعة', 56, 'pcs', 1, None, None, [21.2, 27.6, 13.6, 21.5], CAT_BABY),
    (3, 'مولفيكس بريميوم ميجا ماكسى أو كبير أو كبير جدا (٦٠ أو ٦٦ أو ٦٧ ق)', 500.0, 720.0,
     '٦٠ أو ٦٦ أو ٦٧ قطعة', None, None, 1, None, None, [34.5, 27.6, 15.8, 21.5], CAT_BABY),
    (4, 'مولفيكس جامبو وسط أو ماكسى أو كبير أو كبير جدا (٤٨ أو ٨٥ ق)', 400.0, 495.0,
     '٤٨ أو ٨٥ قطعة', None, None, 1, None, None, [50.3, 27.6, 13.9, 21.5], CAT_BABY),
    (5, 'مولفيكس جونيور جامبو وسط أو ماكسى أو كبير أو كبير جدا', 495.0, 671.0,
     'جونيور', None, None, 1, None, None, [63.0, 27.6, 9.7, 21.5], CAT_BABY),
    (6, 'مولفيكس بانتس جامبو وسط أو ماكسى (٥٨ ق)', 430.0, 527.0,
     '٥٨ قطعة', 58, 'pcs', 1, None, None, [73.3, 27.6, 11.5, 21.5], CAT_BABY),
    (7, 'مولفيكس بانتس جونيور جامبو كبير أو كبير جدا', 499.0, 584.0,
     'جونيور', None, None, 1, None, None, [84.2, 27.6, 11.5, 21.5], CAT_BABY),
    (8, 'مولفيكس ميجا وسط أو ماكسى أو كبير أو كبير جدا', 465.0, 665.0,
     'ميجا', None, None, 1, None, None, [7.3, 48.5, 17.5, 21.2], CAT_BABY),
    (9, 'مولفيكس جونيور ميجا', 485.0, 661.0,
     'جونيور', None, None, 1, None, None, [24.8, 48.5, 10.3, 21.2], CAT_BABY),
    (10, 'مولفيكس بانتس ميجا وسط أو ماكسى أو كبير', 465.0, 698.0,
     'ميجا', None, None, 1, None, None, [35.5, 48.5, 14.8, 21.2], CAT_BABY),
    (11, 'موليد فاميلين طويل', 113.0, 155.0,
     'فاميلي بامبيرز', None, None, 1, None, None, [68.5, 48.5, 29.7, 21.2], CAT_BABY),
    (12, 'مولبد عناية يومية (٦٠ ق)', 149.0, 250.95,
     '٦٠ قطعة', 60, 'pcs', 1, None, None, [5.5, 69.1, 15.8, 14.5], CAT_CARE),
    (13, 'بابيا فوط مطبخ ٥ + ١ مجانا', 490.0, 665.0,
     '٥ رول', 5, 'pcs', 6, None, '+١ رول مجانا', [21.8, 69.1, 18.2, 14.5], CAT_PAPER),
    (14, 'فاميليا كلاسيك فوط مطبخ ٥ + ١ مجانا', 75.0, 103.50,
     '٥ رول', 5, 'pcs', 6, None, '+١ رول مجانا', [41.8, 69.1, 20.0, 14.5], CAT_PAPER),
    (15, 'فاميليا رول مطبخ جامبو كبير جدا', 110.0, 138.0,
     '١ رول', 1, 'pcs', 1, None, None, [61.2, 69.1, 17.0, 14.5], CAT_PAPER),
    (16, 'فاميليا ورق تواليت ٥ + ١ مجانا', 65.0, 75.0,
     '٥ رول', 5, 'pcs', 6, None, '+١ رول مجانا', [77.6, 69.1, 18.2, 14.5], CAT_PAPER),
    (17, 'بابيا مناديل وجه ٥٠٠ منديل × ٤', 97.0, 130.50,
     '٥٠٠ منديل × ٤', 2000, 'pcs', 4, None, None, [10.9, 83.6, 16.4, 16.4], CAT_PAPER),
    (18, 'بابيا مناديل وجه ٥٠٠ منديل × ٦', 193.0, 278.0,
     '٥٠٠ منديل × ٦', 3000, 'pcs', 6, None, None, [29.1, 83.6, 20.6, 16.4], CAT_PAPER),
    (19, 'فاميليا مناديل وجه ٥٠٠ منديل × ٤', 86.0, 120.0,
     '٥٠٠ منديل × ٤', 2000, 'pcs', 4, None, None, [51.5, 83.6, 16.0, 16.4], CAT_PAPER),
    (20, 'فاميليا مناديل وجه ٥٠٠ منديل × ٦', 170.0, 272.50,
     '٥٠٠ منديل × ٦', 3000, 'pcs', 6, None, None, [66.7, 83.6, 21.2, 16.4], CAT_PAPER),
]


def pkey(name, size):
    return (name.replace(' ', '') + '|' + (size or '').replace(' ', ''))


def unit_bits(sizeUnit, sv, price):
    if not sizeUnit or not sv:
        return '', '', None
    if sizeUnit == 'kg':
        return 'كجم', 'وزن', round(price / sv, 2)
    if sizeUnit == 'g':
        return 'كجم', 'وزن', round(price / (sv / 1000.0), 2)
    if sizeUnit == 'l':
        return 'لتر', 'حجم', round(price / sv, 2)
    if sizeUnit == 'ml':
        return 'لتر', 'حجم', round(price / (sv / 1000.0), 2)
    if sizeUnit == 'pcs':
        return 'قطعة', 'قطعة', round(price / sv, 2)
    return '', '', None


def build():
    out = []
    seq = {}
    for card, name, price, old, size, sv, su, pack, pd, note, bx, cat in CARDS:
        seq[card] = seq.get(card, 0) + 1
        idx = ('%02d' % card) if seq[card] == 1 else ('%02d%s' % (card, chr(96 + seq[card])))
        ub, ut, up = unit_bits(su, sv, price)
        calc = round((old - price) * 100.0 / old, 1) if old else None
        if pd is not None and calc is not None and abs(pd - calc) > 1:
            pd = None
        out.append({
            'id': 'zahran-hny-%s-%s' % (PAGE, idx),
            'store': STORE, 'name': name,
            'price': float(price),
            'oldPrice': float(old) if old else None,
            'startDate': START, 'endDate': END, 'dateText': DATETEXT,
            'endType': 'until_stock', 'category': cat, 'image': '',
            'size': size, 'sizeValue': sv, 'sizeUnit': su,
            'unitBasis': ub, 'unitType': ut, 'unitPrice': up,
            'packCount': pack, 'alsoAt': [],
            'srcPage': '%s/%s' % (SLUG, PAGE), 'pageNo': PAGENO,
            'flyerFile': '%s/%s.jpg' % (DIR, PAGE), 'srcBox': list(bx), 'srcWeb': SRC_WEB,
            'printedDiscount': pd, 'printedSavings': None,
            'discountCalc': calc,
            'availabilityNote': 'حتى نفاد الكمية', 'branchNote': BRANCH,
            'sizeNote': note, 'productKey': pkey(name, size),
        })
    return out


if __name__ == '__main__':
    rows = build()
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
        p = os.path.join(HERE, '..', 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        ids = {r['id'] for r in data}
        rows = [r for r in rows if r['id'] not in ids]
        data.extend(rows)
        try:
            from fix_printed_discount import normalize
            normalize(data)
        except Exception as e:
            print('fix_printed_discount skipped:', e)
        with open(p, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, separators=(',', ':'))
        print('applied %d rows -> total %d' % (len(rows), len(data)))
        import subprocess
        rc = subprocess.call(['python3', os.path.join(HERE, 'precommit-check.py')])
        if rc:
            print('PRECOMMIT CHECK FAILED - do not commit')
            sys.exit(rc)
    else:
        print('dry run: %d rows' % len(rows))
        for r in rows:
            print(r['id'], r['name'], '|', r['price'], r['oldPrice'], '|', r['size'], r['sizeValue'], r['unitPrice'], '| pd', r['printedDiscount'], 'calc', r['discountCalc'], '| box', r['srcBox'])
