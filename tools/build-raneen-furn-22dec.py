"""رنين: عروض الأثاث — ٤٥ صفحة، ٢٢–٢٣ ديسمبر ٢٠٢٦.

المصدر: https://www.wowdeals.me/eg/raneen/catalogs/furniture-offers
ص١ غلاف. كل صفحة كارت واحد إلا الصفحات ٢٣، ٣٠، ٣٦، ٣٧، ٣٩ فيها كارتين (L/R).
منتجات أثاث بمقاسات بالسنتيمتر: المقاس نص زي المطبوع، ومن غير سعر وحدة
(المقاس مش وزن ولا عدد، فسعر الوحدة مالوش معنى هنا).

التشغيل: python3 tools/build-raneen-furn-22dec.py [--apply]
"""
import json, os, sys
from collections import OrderedDict

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TSV = os.path.join(HERE, 'tools', 'data', 'rn-furn-rows.tsv')
STORE = 'رنين'
KEY = 'raneen/furniture-offers'
DIR = 'magazines/raneen/furniture-offers'
PAGES = 45
START = '2026-12-22'
END = '2026-12-23'
DATE_TEXT = 'عروض الأثاث — من ٢٢ إلى ٢٣ ديسمبر ٢٠٢٦'
CATEGORY = 'منزل وأجهزة'
SRC_WEB = 'https://www.wowdeals.me/eg/raneen/catalogs/furniture-offers'

FULL = (1.5, 1.5, 97.0, 97.0)
LEFT = (6.2, 23.2, 42.8, 69.8)
RIGHT = (52.2, 23.2, 41.8, 69.8)
TWO_CARD = {23, 30, 36, 37, 39}

# صفوف نفس المنتج بنفس السعر موجودة أصلاً في فلاير ٢٠ ديسمبر
# (raneen-frm20-*، من ٢٠ إلى ٢٣ ديسمبر) — القاعدة: تتحدّث القطعة القديمة
# بس لو التواريخ تمدّد عمرها، وهنا الفلاير الجديد ٢٢–٢٣ ديسمبر بيقصّر العمر،
# فبنسيب القديم زي ما هو ومبنضيفش صف تاني لنفس المنتج.
SKIP = {(9, ''), (11, ''), (30, 'R'), (31, ''), (37, 'L'), (39, 'L'), (40, ''), (45, '')}


def box_for(page, cell):
    if page in TWO_CARD:
        x0, y0, w, h = LEFT if cell == 'L' else RIGHT
        return [x0, y0, w, h]
    x0, y0, w, h = FULL
    return [x0, y0, w, h]


def load_rows():
    rows = []
    with open(TSV, encoding='utf-8') as f:
        for line in f:
            line = line.rstrip('\n')
            if not line or line.startswith('#'):
                continue
            p = line.split('|')
            if len(p) != 6:
                raise SystemExit('bad line: %r' % line)
            page, name, price, old, size, note = p
            rows.append({'page': int(page), 'name': name, 'price': float(price),
                         'old': float(old) if old.strip() else None,
                         'size': size.strip(), 'cell': note.strip()})
    return rows


def build():
    counters = {}
    out = []
    for r in load_rows():
        pg = r['page']
        if (pg, r['cell']) in SKIP:
            continue
        counters[pg] = counters.get(pg, 0) + 1
        row = OrderedDict()
        row['id'] = 'raneen-furn-p%02d-%02d' % (pg, counters[pg])
        row['store'] = STORE
        row['name'] = r['name']
        row['price'] = r['price']
        row['oldPrice'] = r['old']
        row['startDate'] = START
        row['endDate'] = END
        row['dateText'] = DATE_TEXT
        row['endType'] = 'date'
        row['category'] = CATEGORY
        row['image'] = ''
        row['size'] = r['size']
        row['alsoAt'] = []
        row['srcPage'] = '%s/p%02d' % (DIR, pg)
        row['pageNo'] = pg
        row['flyerFile'] = '%s/p%02d.jpg' % (DIR, pg)
        row['srcBox'] = box_for(pg, r['cell'])
        row['srcWeb'] = SRC_WEB
        if r['old']:
            row['discountCalc'] = round((r['old'] - r['price']) * 100.0 / r['old'], 1)
        out.append(row)
    return out


def main():
    rows = build()
    if '--apply' in sys.argv:
        p = os.path.join(HERE, 'offers.json')
        offers = json.load(open(p, encoding='utf-8'))
        offers = [o for o in offers if not str(o.get('id', '')).startswith('raneen-furn-')]
        offers.extend(rows)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(offers, ensure_ascii=False, separators=(',', ':')))

        ip = os.path.join(HERE, 'magazines', 'index.json')
        with open(ip, encoding='utf-8') as f:
            idx = json.load(f, object_pairs_hook=OrderedDict)
        idx[KEY] = OrderedDict([
            ('dir', DIR), ('pages', PAGES), ('start', START), ('end', END),
            ('srcWeb', SRC_WEB), ('store', STORE),
        ])
        with open(ip, 'w', encoding='utf-8') as f:
            f.write(json.dumps(idx, ensure_ascii=False, indent=2))
        print('applied rows %d, total offers %d' % (len(rows), len(offers)), file=sys.stderr)
    else:
        print(json.dumps(rows, ensure_ascii=False, indent=1))
        print('rows %d' % len(rows), file=sys.stderr)


if __name__ == '__main__':
    main()
