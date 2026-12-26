#!/usr/bin/env python3
"""فتح الله ماركت — مهرجان السعادة (٢٦ ديسمبر ٢٠٢٦ → ٤ يناير ٢٠٢٧) + عرض اللحمة البلدي.

Rows read card by card from the print (4 pages: cover + 3 price pages, 12 cards each),
and the single-panel local-beef page. Sizes are recorded only where the card prints one;
a card whose size is not legible keeps price/old price and an empty size rather than a guess.
printedDiscount is left null: on ايبون بونبوني the printed 24% badge disagrees with the two
prices (66/47 = 28.8%), and a printed badge that far off is not copied onto a new row.
"""
import json, re, sys

OFFERS = 'offers.json'
STORE = 'فتح الله ماركت'
HAP = 'magazines/fathalla-market/happiness-festival-gifts-chocolate-offers'
BEEF = 'magazines/fathalla-market/local-beef-offer'
SRC_HAP = 'https://www.wowdeals.me/eg/fathalla-market/catalogs/happiness-festival-gifts-chocolate-offers'
SRC_BEEF = 'https://www.wowdeals.me/eg/fathalla-market/catalogs/local-beef-offer'

# 3 columns x 4 rows, measured from the printed price badges (yellow blocks) on each page
COLS = [(0.5, 32.0), (32.5, 64.0), (64.5, 99.5)]
ROWS = [(13.0, 36.6), (36.8, 55.2), (55.4, 73.5), (73.7, 92.0)]

def box(r, c):
    x0, x1 = COLS[c]
    y0, y1 = ROWS[r]
    return [round(x0, 1), round(y0, 1), round(x1 - x0, 1), round(y1 - y0, 1)]

# (name, price, oldPrice, size-arabic or '')
HAP_ROWS = {
 'p02': [
  ('فرسكا شوكولاتة سكوير ويفر مغطى شوكولاتة وكراميل', 129.0, 144.0, ''),
  ('فرسكا ميني شوكولاتة بار شير باك أق', 40.0, 50.0, ''),
  ('فرسكا شوكولاتة بار ويفر مغطى ومحشي كريمة', 95.0, 111.0, ''),
  ('هومهوز / تونيكس / تودو بومب كيك', 95.0, 110.0, ''),
  ('اونيرو كوكيز أق شوكولاتة / فانيليا', 8.0, 10.0, ''),
  ('بيمبو بسكويت شوفان استيفيا كلاسيك / زبيب', 69.0, 95.0, ''),
  ('كورونا شوكولاتة أق قهوة / لاتيه / اكسترا ميلك / كرسبي / دارك / حليب', 18.5, 24.0, ''),
  ('بيمبو بسكويت محشو شوفان نوت مشكل / نباتي', 49.5, 66.0, ''),
  ('كادبوري شوكولاتة اكياس سادة / بندق / اوريو / باني / فليك', 120.0, 199.0, ''),
  ('كادبوري شوكولاتة سادة / لوز / بندق', 110.0, 159.0, ''),
  ('بوريو بسكويت محشو أق', 35.0, 53.0, ''),
  ('كادبوري فنجرز بسكويت ٤٤ جم كراميل / شوكولاتة', 65.0, 90.0, '٤٤ جم'),
 ],
 'p03': [
  ('اوريو بسكويت شوكولاتة ٨+٤ مجانًا شوكولاتة / فانيليا', 80.0, 120.0, ''),
  ('سليبريشنز تشكيلة من الشوكولاتة ٥٥٠ جم', 620.0, 850.0, '٥٥٠ جم'),
  ('سليبريشن شيرينج باق مشكل ٣٤٠ جم', 310.0, 430.0, '٣٤٠ جم'),
  ('مانتيزر شوكولاتة ١٥٠ جم باونتي/مارس/سنيكرز/تميكس', 125.0, 225.0, '١٥٠ جم'),
  ('جالاكسي شوكولاتة ميني ٢٥٠ جم بالحليب / بندق', 140.0, 250.0, '٢٥٠ جم'),
  ('جالاكسي شوكولاتة بالحليب ٨٠ جم', 45.0, 72.0, '٨٠ جم'),
  ('توداي كيك سوفليه انواع', 65.0, 85.0, ''),
  ('توفيكس شوبس أق اكليز محشوة بطعم الكاكاو / محشو بطعم الفاكهة', 28.0, 39.5, ''),
  ('ايبون بونبوني ٨٠ جم', 47.0, 66.0, '٨٠ جم'),
  ('جوي بسكويت أق انواع', 45.0, 57.0, ''),
  ('مكفيتيز شوفان ذهبي مينيز ق', 60.0, 85.0, ''),
  ('مكفيتيز دايجستيف ١ ق / أق انواع', 90.0, 115.0, ''),
 ],
 'p04': [
  ('كيت كات شوكولاتة ٤ صوابع ٤ شرائح', 89.0, 127.0, ''),
  ('كيت كات مينيتشرز', 115.0, 160.0, ''),
  ('كيت كات شوكولاتة ٨٤ جم شانكي مانجو / فراولة', 35.0, 45.5, '٨٤ جم'),
  ('ابو عوف معمول بالشوكولاتة انواع', 70.0, 116.0, ''),
  ('ابو عوف بسكويت محشي تمر', 62.0, 98.0, ''),
  ('معمول بعجوة المجدول عادي / فرقعة', 59.0, 100.0, ''),
  ('بيسون مارشميلو ٨٠ جم انواع', 19.0, 35.0, '٨٠ جم'),
  ('بيستي بسكويت سادة ٥ ق', 45.0, 55.0, ''),
  ('ويكس ميكس انواع', 45.0, 57.0, ''),
  ('فيريرو روشيه شوكولاتة بالبندق ١٠٠ جم', 357.5, 395.0, '١٠٠ جم'),
  ('فيريرو روشيه شوكولاتة ٣٠٠ جم', 605.0, 669.0, '٣٠٠ جم'),
  ('فيريرو روشيه شوكولاتة', 204.5, 228.0, ''),
 ],
}

def size_fields(size):
    """Arabic size string -> (sizeValue, sizeUnit, unitBasis, unitPrice) for weight sizes."""
    m = re.match(r'^([٠-٩0-9.]+)\s*(جم|كجم)$', size or '')
    if not m:
        return None, None, None, None
    digits = m.group(1).translate(str.maketrans('٠١٢٣٤٥٦٧٨٩', '0123456789'))
    g = float(digits) * (1000.0 if m.group(2) == 'كجم' else 1.0)
    return g, 'g', 'كجم', None

def row(id_, name, price, old, size, page, srcbox, page_no, start, end, date_text, src_web, flyer, cat):
    sv, su, ub, up = size_fields(size)
    if sv:
        up = round(price / (sv / 1000.0), 2)
    return {
        'id': id_, 'store': STORE, 'name': name, 'price': price, 'oldPrice': old,
        'startDate': start, 'endDate': end, 'dateText': date_text, 'endType': 'date',
        'category': cat, 'image': '', 'size': size, 'alsoAt': [],
        'unitPrice': up, 'unitBasis': ub, 'sizeValue': sv, 'sizeUnit': su,
        'srcPage': f'{HAP}/{page}' if flyer == 'hap' else f'{BEEF}/{page}',
        'srcBox': srcbox, 'pageNo': page_no,
        'srcWeb': SRC_HAP if flyer == 'hap' else SRC_BEEF,
        'flyerFile': f'{HAP}/{page}.jpg' if flyer == 'hap' else f'{BEEF}/{page}.jpg',
        'printedDiscount': None, 'printedSavings': None,
    }

def build():
    out = []
    for pi, page in enumerate(['p02', 'p03', 'p04']):
        for i, (name, price, old, size) in enumerate(HAP_ROWS[page]):
            r, c = divmod(i, 3)
            out.append(row(f'fathalla-hfg-{page}-{i+1:02d}', name, price, old, size, page,
                           box(r, c), pi + 2, '2026-12-26', '2027-01-04',
                           'من ٢٦ ديسمبر ٢٠٢٦ إلى ٤ يناير ٢٠٢٧', SRC_HAP, 'hap', 'سكر وحلويات'))
    beef = row('fathalla-lbo-p01-01', 'لحم ضاني أو رقبة بقري', 510.0, 545.0, '١ كجم', 'p01',
               [1.0, 2.0, 98.0, 26.0], 1, '2026-12-26', '2027-01-01',
               'من ٢٦ ديسمبر ٢٠٢٦ إلى ١ يناير ٢٠٢٧', SRC_BEEF, 'beef', 'لحوم ودواجن وأسماك')
    out.append(beef)
    return out

def product_key(name, size):
    norm = lambda s: re.sub(r'[\s\-–—.,،:()\[\]/\\*+%×]', '', s or '')
    return norm(name) + '|' + norm(size)

if __name__ == '__main__':
    rows = build()
    offers = json.load(open(OFFERS, encoding='utf-8'))
    have = {r['id'] for r in offers}
    new = [r for r in rows if r['id'] not in have]
    for r in new:
        r['productKey'] = product_key(r['name'], r['size'])
    if '--apply' not in sys.argv:
        for r in new:
            print(r['id'], r['name'], r['price'], '/', r['oldPrice'], '|', r['size'] or '-', '|', r['srcBox'])
        print('new rows:', len(new), '| total would be', len(offers) + len(new))
    else:
        offers.extend(new)
        open(OFFERS, 'w', encoding='utf-8').write(json.dumps(offers, ensure_ascii=False, separators=(',', ':')))
        print('added', len(new), 'rows; total', len(offers))
