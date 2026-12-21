#!/usr/bin/env python3
"""raneen/clothing-shoes-discounts-20-december: 34 rows over p02-p39 (45 pages); 3 rows held.

Held rows (kept in the rows file, skipped here):
  p13, p14 — the same offer as p12: «صبوه حريمي» 129/199, «إيفا - ألوان - مقاس ٣٧ : ٤٠», printed
    identically on all three pages (checked at 3x on the caption band: no brand, no model number,
    only the design differs). One offer, one row, so p12 is published and the other two are held.
  p31 — the same offer as p04: «بنطلون حريمي سادة» 99/129, 365 DAY, cotton/lycra, printed twice in
    the edition. p04 carries the explicit size range (M : 3XL) and is published.

Brand-separated names (main's kitchen ruling of 20 Dec 10:50: a genuinely different product at the
same printed name and price is separated by its printed brand):
  p02 «كوتشي حريمي جلد» New Lion against p06 «كوتشي حريمي جلد» with no brand printed;
  p03 «كوتشي حريمي» Revstone against p08 «كوتشي حريمي» New Life;
  p10 «سلاير حريمي» KATHY against p11 «سلاير حريمي» M.AFEN;
  p07 «كوتشي حريمي جلد» VIR SPORT at 199/499 against p06 «كوتشي حريمي جلد» 199/399 with no brand;
  p18 «صبوه أطفالي» 99/199 with its printed subtitle «موديل لابوب» and size ٢٢ : ٣٠ against
    p17 «صبوه أطفالي» 99/149 at ٢٧ : ٣٥ (two different products, same printed name and price);
  p23 «سلاير رجالي» 99/179 with its printed subtitle «وش ملون» and size ٤١ - ٤٥ against p22
    «سلاير رجالي» 99/149 «موديل ايفاوش» at ٤٢ : ٤٨.

No-row pages: p01 cover, p24 coupon («قسيمة مشتريات هدية ٣٠٠ جنيه … بـ٦٩٩ جنيه», to the backlog),
p40-p45 brand-discount banners (Zietoon 30%, Valentino 30%, Incotton 25%, Cottonil 20%, Jil 15%,
Dice 10%) with no product price.
"""
import json, os, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = 'clothing-shoes-discounts-20-december'
DIR = 'magazines/raneen/' + SLUG
URL = 'https://www.wowdeals.me/eg/raneen/catalogs/clothing-shoes-discounts-20-december'
START, END = '2026-12-20', '2026-12-21'
DATE_TEXT = 'العروض سارية من ٢٠ إلى ٢١ ديسمبر ٢٠٢٦'
BOX = [0.5, 13.0, 99.0, 85.0]
SKIP = {13, 14, 31}
NAMES = {}
ROWS = json.load(open(os.path.join(HERE, 'tools/data/raneen-cloth-20dec-rows.json'), encoding='utf-8'))


def build():
    out = []
    for r in ROWS:
        if r['page'] in SKIP:
            continue
        rid = 'raneen-cloth20-' + (r.get('rid') or 'p%02d' % r['page'])
        row = {
            'id': rid,
            'store': 'رنين',
            'name': NAMES.get(r['page'], r['name']),
            'price': float(r['price']),
            'oldPrice': float(r['old']),
            'startDate': START,
            'endDate': END,
            'dateText': DATE_TEXT,
            'endType': 'date',
            'category': r['cat'],
            'size': r['size'],
            'sizeValue': float(r['sv']) if r['sv'] else None,
            'sizeUnit': r['su'] or None,
            'unitBasis': r['basis'] or None,
            'unitType': r['utype'] or None,
            'unitPrice': (round(float(r['price']) / float(r['sv']) * (1000 if r['su'] in ('g', 'ml') else 1), 2) if r['sv'] else None),
            'packCount': None,
            'srcPage': 'raneen/%s/p%02d' % (SLUG, r['page']),
            'flyerFile': '%s/p%02d.jpg' % (DIR, r['page']),
            'pageNo': r['page'],
            'srcBox': list(r['box']) if r.get('box') else list(BOX),
            'srcWeb': URL,
            'image': '',
            'alsoAt': [],
            'spec': r['size'],
            'discountCalc': round((float(r['old']) - float(r['price'])) * 100.0 / float(r['old']), 1),
        }
        if r.get('brand'):
            row['brand'] = r['brand']
        if r.get('promoNote'):
            row['promoNote'] = r['promoNote']
        out.append(row)
    return out


if __name__ == '__main__':
    rows = build()
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
        off_path = os.path.join(HERE, 'offers.json')
        offers = json.load(open(off_path, encoding='utf-8'))
        mine = set(r['id'] for r in rows)
        # صف بقى على فلاير أحدث (srcPage مش بتاع الإصدار ده) ما يتلمسش: التوليد بيملاش
        # الصفوف اللي لسه على الإصدار ده بس. من غير الحارس ده، إعادة التشغيل بترجّع
        # endDate لـ٢١ ديسمبر وتضيّع التمديد لـ٢٣ (حصلت فعلاً ٢١ ديسمبر ٢٠٢٦).
        carried = set()
        for o in offers:
            oid = str(o.get('id', ''))
            if oid in mine and not str(o.get('srcPage', '')).startswith('raneen/%s/' % SLUG):
                carried.add(oid)
        # الصفوف بتتبدل في مكانها (نفس ترتيب المصفوفة) بدل ما تتشال وتتضاف في الآخر،
        # عشان إعادة التشغيل ما تعملش diff في الملف كله وهو سطر واحد.
        by_id = {r['id']: r for r in rows}
        replaced = set()
        out = []
        for o in offers:
            oid = str(o.get('id', ''))
            if oid in by_id and oid not in carried:
                out.append(by_id[oid])
                replaced.add(oid)
            else:
                out.append(o)
        out.extend(r for r in rows if r['id'] not in replaced and r['id'] not in carried)
        offers = out
        if carried:
            print('carried-forward rows left alone: %d' % len(carried), file=sys.stderr)
        with open(off_path, 'w', encoding='utf-8') as f:
            f.write(json.dumps(offers, ensure_ascii=False, separators=(',', ':')))

        idx_path = os.path.join(HERE, 'magazines/index.json')
        idx = json.load(open(idx_path, encoding='utf-8'))
        entry = {
            'dir': DIR,
            'pages': 45,
            'cover': 'p01.jpg',
            'start': START,
            'end': END,
            'srcWeb': URL,
            'store': 'رنين',
        }
        # الـindex في الريبو مفاتيحه مكتوبة أبجدياً جوه كل مدخل (sort_keys)،
        # فلو كتبناه بترتيب الإدخال بيتعمل diff في المدخل من غير أي تغيير حقيقي.
        idx['raneen/' + SLUG] = {k: entry[k] for k in sorted(entry)}
        with open(idx_path, 'w', encoding='utf-8') as f:
            f.write(json.dumps(idx, ensure_ascii=False, indent=2))
        print('applied rows', len(rows), 'total offers', len(offers), file=sys.stderr)
    else:
        print(json.dumps(rows, ensure_ascii=False, indent=1))
        print('rows', len(rows), file=sys.stderr)
