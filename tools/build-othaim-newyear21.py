#!/usr/bin/env python3
"""العثيم (عبدالله العثيم مصر): كتالوج رأس السنة — ٣٨ صفحة، من ٢١ ديسمبر ٢٠٢٦ لـ ٢ يناير ٢٠٢٧.

المصدر: مقال 3orood.info، ٣٨ صورة (webp). الغلاف والتذييل مطبوع عليهم
«OFFERS VALID FRO 21/12 To 2/1/2027» + «العروض سارية من ٢١/١٢/٢٠٢٦ وحتى ٢/١/٢٠٢٧».

الصفوف بتتقرا من tools/data/othaim-ny-rows.tsv (مراجعة صفحة صفحة على المطبوع):
page|name|price|old|printedDiscount|size|category|box(x,y,w,h %)

ص١٠ (إعلان جبنة كريسماس)، ص٢٣ (في سوبر سودا)، ص٢٤ (ماكس)، ص٣٨ (غلاف خلفي) مفيش فيهم أسعار.
ص٢٥ = فلاير «عروض النهاية» بتواريخ ٧/١٢ → ١٩/١٢/٢٠٢٦ (منتهي) — مش جزء من الكتالوج ده.

سعر الوحدة: g → لكل كيلو، ml → لكل لتر، pcs → لكل قطعة (زي باقي الكتالوجات).
"""
import json, os, re, sys
from collections import OrderedDict

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TSV = os.path.join(HERE, 'tools/data/othaim-ny-rows.tsv')
SLUG = 'new-year-21-december-2-january'
STORE_DIR = 'abdullah-alothaim-markets'
DIR = 'magazines/%s/%s' % (STORE_DIR, SLUG)
SRC = '%s/%s' % (STORE_DIR, SLUG)
KEY = SRC
STORE = 'العثيم'
START = '2026-12-21'
END = '2027-01-02'
DATE_TEXT = 'عروض رأس السنة — من ٢١ ديسمبر ٢٠٢٦ إلى ٢ يناير ٢٠٢٧'
WEB = ('https://3orood.info/%d8%b9%d8%b1%d9%88%d8%b6-%d8%a7%d9%84%d8%b9%d8%ab%d9%8a%d9%85'
       '-%d9%85%d8%b5%d8%b1-%d8%a7%d9%84%d9%8a%d9%88%d9%85-21-%d8%af%d9%8a%d8%b3%d9%85'
       '%d8%a8%d8%b1-2-%d9%8a%d9%86%d8%a7%d9%8a%d8%b1-2027/')
PAGES = 38

# بادج مطبوع مش مطابق للحساب (السعر المشطوب/السعر): printedDiscount بيتشال،
# والبادج المطبوع بيتسجل في printedBadge والفرق في badgeVsPrices — مش بنخترع رقم.
BADGE_MISMATCH = {
    'ميتكو هوت دوج ١ كجم': 'خصم 10%',
    'ايزيس زيت زيتون بكر ممتاز ٢٥٠ مل': 'خصم 10%',
    'هاينز كاتشب دوباك ٨٥ جم': 'خصم 22%',
    'اندومي سوبريم جامبو ١٠٠ جم خضار / لحم / دجاج': 'خصم 10%',
    # اتقرت من الكارت نفسه في مراجعة ٢١ ديسمبر: البادج المطبوع ٢٧/١٣/٢٢/١٤٪
    # والحساب من السعرين ٢٠.١/١١.٥/١٢.٤/١٦.٥٪ — البادج المطبوع بيتسجل زي ما هو.
    'حلو الشام كريم كراميل عرض ١٢ / حلو الشام جيلي فراولة عرض ١٣': 'خصم 27%',
    'ماكسى كولا كانز بلك مشروب غازي ٣٢٠ مل ٣ قطع': 'خصم 13%',
    'ايزيس ٥٠ فلتر ينسون / نعناع / كركدية': 'خصم 22%',
    'فيريرو روشية شيكولاتة 16T': 'خصم 14%',
}

# الاسم بيطبع عرض باك («٥+١ قطع ٤٨ جم») والحجم المطبوع للقطعة الواحدة:
# sizeValue لازم يكون الباك كله (قاعدة المالك: سعر الوحدة على إجمالي الباك).
PACK_FIX = {
    'بسكويت اوريو ٥+١ قطع ٤٨ جم': {'size': '٥+١ قطع ٤٨ جم', 'sizeValue': 288, 'packCount': 6},
    'بسكويت اوريو ٨+٢ قطع ٨٠ جم': {'size': '٨+٢ قطع ٨٠ جم', 'sizeValue': 800, 'packCount': 10},
    'برسيل مسحوق اوتوماتيك ٧+١ كيلو': {'size': '٧+١ كجم', 'sizeValue': 8000, 'packCount': 1},
    'برسيل جل ٩.٣ ك للغندر + جل بلاك ٨٨٠ جم': {'size': '١٠٫١٨ كجم', 'sizeValue': 10180, 'packCount': 1},
    'جيليت فينوس سيمبل كيس ٨+٤': {'packCount': 12},
}

# قاعدة ١٦ ديسمبر: منتج مش غذائي ٥٠ جم/مل أو أقل من غير سعر وحدة.
NONFOOD_TOKENS = ('عناية', 'منظف', 'منزل', 'أجهزة', 'أدوات', 'مناديل', 'ملابس',
                  'مفروشات', 'إلكترونيات', 'كريسماس', 'عطور', 'تجميل')

AR_DIGITS = str.maketrans('٠١٢٣٤٥٦٧٨٩٫', '0123456789.')


def num(s):
    s = s.translate(AR_DIGITS).replace('٫', '.')
    return float(s)


UNIT_MAP = [
    ('كجم', 'g', 1000.0), ('كيلو', 'g', 1000.0), ('جم', 'g', 1.0), ('جرام', 'g', 1.0),
    ('لتر', 'ml', 1000.0), ('مل', 'ml', 1.0), ('مليلتر', 'ml', 1.0),
    ('قرص', 'pcs', 1.0), ('اقراص', 'pcs', 1.0), ('كبسولة', 'pcs', 1.0),
    ('قطعة', 'pcs', 1.0), ('قطع', 'pcs', 1.0), ('بكره', 'pcs', 1.0),
    ('رول', 'pcs', 1.0), ('منديل', 'pcs', 1.0), ('كيس', 'pcs', 1.0),
    ('شكارة', 'pcs', 1.0), ('علبة', 'pcs', 1.0), ('عبوة', 'pcs', 1.0),
    ('فلتر', 'pcs', 1.0), ('فتلة', 'pcs', 1.0), ('ظرف', 'pcs', 1.0), ('حفاضة', 'pcs', 1.0),
    ('فوطة', 'pcs', 1.0), ('مكعب', 'pcs', 1.0), ('لفة', 'pcs', 1.0),
    ('شريط', 'pcs', 1.0), ('كيس', 'pcs', 1.0),
]

NUM = r'([0-9]+(?:\.[0-9]+)?)'


def unit_of(txt):
    t = txt.translate(AR_DIGITS)
    best = None
    for word, unit, mult in UNIT_MAP:
        if word in t and (best is None or len(word) > len(best[0])):
            best = (word, unit, mult)
    return best


def size_fields(size):
    """يرجّع dict فيه sizeValue/sizeUnit/unitBasis/unitType/packCount/packSize/packUnit."""
    out = {'sizeValue': None, 'sizeUnit': None, 'unitBasis': None, 'unitType': None,
           'packCount': None, 'packSize': None, 'packUnit': None}
    s = (size or '').strip()
    if not s or s in ('—', '-', 'انواع'):
        return out
    t = s.translate(AR_DIGITS)

    # «A × N» أو «A * N» — عدد باكات
    m = re.match(r'^%s\s*([^0-9]*?)\s*[×xX*]\s*%s\s*([^0-9]*)$' % (NUM, NUM), t)
    if m:
        a, ua, b = float(m.group(1)), m.group(2), float(m.group(3))
        u = unit_of(ua) or unit_of(m.group(4) or '')
        if u:
            word, unit, mult = u
            out['sizeUnit'] = unit
            out['sizeValue'] = a * mult * b
            out['packCount'] = int(b)
            out['packSize'] = a
            out['packUnit'] = word
            out['unitBasis'] = {'g': 'كجم', 'ml': 'لتر', 'pcs': 'قطعة'}[unit]
            out['unitType'] = {'g': 'وزن', 'ml': 'حجم', 'pcs': 'عدد'}[unit]
        return out

    # «A+B» كيلو مجمّع → مجموع الاتنين
    m = re.match(r'^%s\s*\+\s*%s\s*([^0-9]*)$' % (NUM, NUM), t)
    if m:
        u = unit_of(m.group(3) or '')
        if u:
            word, unit, mult = u
            out['sizeUnit'] = unit
            out['sizeValue'] = (float(m.group(1)) + float(m.group(2))) * mult
            out['unitBasis'] = {'g': 'كجم', 'ml': 'لتر', 'pcs': 'قطعة'}[unit]
            out['unitType'] = {'g': 'وزن', 'ml': 'حجم', 'pcs': 'عدد'}[unit]
            return out

    # «A أو B» و«A / B» — أكتر من حجم في الكارت → من غير سعر وحدة
    if re.search(r'\+|أو|او|/', t):
        return out

    # حجم واحد أو مدى «A-B»
    m = re.match(r'^%s(?:\s*[-–]\s*%s)?\s*(.*)$' % (NUM, NUM), t)
    if not m:
        return out
    a = float(m.group(1))
    b = float(m.group(2)) if m.group(2) else None
    u = unit_of(m.group(3) or '')
    if not u:
        return out
    word, unit, mult = u
    out['sizeUnit'] = unit
    wide = False
    if b is not None:
        lo, hi = a, b
        if lo > hi:
            lo, hi = hi, lo
        wide = (hi - lo) / lo > 0.10   # فرق أكبر من ١٠٪ → مفيش سعر وحدة
        a = lo                         # قاعدة ١٥ ديسمبر: أصغر رقم في المدى
    out['sizeValue'] = a * mult
    out['unitBasis'] = {'g': 'كجم', 'ml': 'لتر', 'pcs': 'قطعة'}[unit]
    out['unitType'] = {'g': 'وزن', 'ml': 'حجم', 'pcs': 'عدد'}[unit]
    out['wideSpread'] = wide
    return out


def load_rows():
    rows = []
    with open(TSV, encoding='utf-8') as f:
        for line in f:
            line = line.rstrip('\n')
            if not line or line.startswith('#'):
                continue
            p = line.split('|')
            if len(p) != 8:
                raise SystemExit('bad line: %r' % line)
            page, name, price, old, disc, size, cat, box = p
            box = [float(x) for x in box.split(',')]
            rows.append({
                'page': int(page), 'name': name, 'price': float(price),
                'old': float(old) if old else None,
                'disc': int(re.sub(r'[^0-9]', '', disc.translate(AR_DIGITS))) if re.sub(r'[^0-9]', '', disc.translate(AR_DIGITS)) else None,
                'size': size, 'cat': cat, 'box': box,
            })
    return rows


def build():
    rows = load_rows()
    counters = {}
    out = []
    for r in rows:
        pg = r['page']
        counters[pg] = counters.get(pg, 0) + 1
        sf = size_fields(r['size'])
        pf = PACK_FIX.get(r['name'])
        if pf:
            if pf.get('size'):
                r['size'] = pf['size']
            if pf.get('sizeValue'):
                sf['sizeValue'] = pf['sizeValue']
            if pf.get('packCount'):
                sf['packCount'] = pf['packCount']
        row = OrderedDict()
        row['id'] = 'othaim-ny21-p%02d-%02d' % (pg, counters[pg])
        row['store'] = STORE
        row['name'] = r['name']
        row['price'] = r['price']
        row['oldPrice'] = r['old']
        row['startDate'] = START
        row['endDate'] = END
        row['dateText'] = DATE_TEXT
        row['endType'] = 'date'
        row['category'] = r['cat']
        row['image'] = ''
        row['size'] = r['size']
        row['alsoAt'] = []
        row['srcPage'] = '%s/p%02d' % (SRC, pg)
        row['flyerFile'] = '%s/p%02d.jpg' % (DIR, pg)
        row['srcBox'] = r['box']
        row['pageNo'] = pg
        row['srcWeb'] = WEB
        row['sizeValue'] = sf['sizeValue']
        row['sizeUnit'] = sf['sizeUnit']
        row['unitBasis'] = sf['unitBasis']
        row['unitType'] = sf['unitType']
        if sf['sizeValue'] and not sf.get('wideSpread'):
            if sf['sizeUnit'] == 'pcs':
                row['unitPrice'] = round(r['price'] / sf['sizeValue'], 2)
            else:
                row['unitPrice'] = round(r['price'] / sf['sizeValue'] * 1000.0, 2)
        else:
            row['unitPrice'] = None
            row['no_unit'] = True
        if (any(tok in r['cat'] for tok in NONFOOD_TOKENS)
                and sf['sizeUnit'] in ('g', 'ml') and sf['sizeValue']
                and sf['sizeValue'] <= 50):
            row['unitPrice'] = None
            row['unitBasis'] = None
            row['no_unit'] = True
        if sf['packCount']:
            row['packCount'] = sf['packCount']
            row['packSize'] = sf['packSize']
            row['packUnit'] = sf['packUnit']
        badge = BADGE_MISMATCH.get(r['name'])
        if badge:
            row['printedBadge'] = badge
            if r['old']:
                row['badgeVsPrices'] = OrderedDict([
                    ('diff', round(r['old'] - r['price'], 2)),
                    ('pct', round((r['old'] - r['price']) * 100.0 / r['old'], 1)),
                    ('note', 'البادج المطبوع لا يساوي الفرق ولا النسبة - لم يستخدم'),
                ])
            row['printedDiscount'] = None
        else:
            row['printedDiscount'] = r['disc']
        if r['old']:
            row['discountCalc'] = round((r['old'] - r['price']) * 100.0 / r['old'], 1)
        out.append(row)
    return out


if __name__ == '__main__':
    rows = build()
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
        off_path = os.path.join(HERE, 'offers.json')
        offers = json.load(open(off_path, encoding='utf-8'))
        offers = [o for o in offers if not str(o.get('id', '')).startswith('othaim-ny21-')]
        offers.extend(rows)
        with open(off_path, 'w', encoding='utf-8') as f:
            f.write(json.dumps(offers, ensure_ascii=False, separators=(',', ':')))

        idx_path = os.path.join(HERE, 'magazines/index.json')
        with open(idx_path, encoding='utf-8') as f:
            idx = json.load(f, object_pairs_hook=OrderedDict)
        idx[KEY] = OrderedDict([
            ('dir', DIR), ('pages', PAGES), ('start', START), ('end', END),
            ('srcWeb', WEB), ('store', STORE),
        ])
        with open(idx_path, 'w', encoding='utf-8') as f:
            f.write(json.dumps(idx, ensure_ascii=False, indent=2))
        print('applied rows %d, total offers %d' % (len(rows), len(offers)), file=sys.stderr)
    else:
        no = [r for r in rows if r.get('no_unit')]
        print(json.dumps(rows[:2], ensure_ascii=False, indent=1))
        print('rows %d | no unit price %d' % (len(rows), len(no)), file=sys.stderr)
        for r in no:
            print('  p%02d %s | %s' % (r['pageNo'], r['size'], r['name']), file=sys.stderr)
