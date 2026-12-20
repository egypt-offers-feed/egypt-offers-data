#!/usr/bin/env python3
"""BIM — Super Savings / كل احتياجات البيت تحت البيت — ٢١ إلى ٢٣ ديسمبر ٢٠٢٦ (٣ صفحات).

المصدر: https://www.wowdeals.me/eg/bim-egypt/catalogs/super-savings
        (٣ صفحات، من ٢١ ديسمبر إلى ٢٣ ديسمبر ٢٠٢٦ — مؤكد من صفحة الكتالوج نفسها)

قراءة الأغلفة: كل صفحة فيها هيدر «كل احتياجات البيت تحت البيت — الاثنين ٢١ ديسمبر
حتي الاربعاء ٢٣ ديسمبر»، وبادج كورنر «٢ قطعتين فقط لكل عميل» على كل صفحة،
وفوتر «BIM تقدم خدمة إعادة المنتجات اذا لم تثل اعضاء عمالئها» + www.bim.eg + «Dec.2026».

السعر الأحمر = price، والمشطوب فوقه = oldPrice، والنسبة في المربع الأزرق = printedDiscount،
والمحسوب في discountCalc. البادج الأصفر «وفر … جنيه» مطبوع كرقم توفير مش نسبة،
ومش محفوظ هنا لأن الحقل الموجود للنسبة.

صفحة ١: ٥ كروت (٣ فوق + ٢ تحت). صفحة ٢: ٦ كروت (٣ + ٣). صفحة ٣: ٥ كروت (٢ عراض فوق + ٣ تحت).
"""
import json, os, re, sys
from collections import OrderedDict

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = 'super-savings'
DIR = 'magazines/bim/' + SLUG
SRC = 'bim/' + SLUG
KEY = 'bim/' + SLUG
WEB = 'https://www.wowdeals.me/eg/bim-egypt/catalogs/super-savings'
START, END = '2026-12-21', '2026-12-23'
DATE_TEXT = 'عرض ٣ أيام — من الاثنين ٢١ إلى الأربعاء ٢٣ ديسمبر ٢٠٢٦'
STORE = 'بيم'
PROMO = '٢ قطعة فقط لكل عميل (حسب المطبوع)'

# (name, price, old, printed %, page, box, category, size, sizeValue, sizeUnit, unitBasis, unitType)
ROWS = [
    # ---- صفحة ١ ----
    ('كريستال زيت عباد شمس 2.5 لتر', 249.95, 265.95, 6, 1, [1.0, 10.0, 32.0, 50.0],
     'زيوت وسمن', '2.5 لتر', 2500, 'ml', 'لتر', 'حجم'),
    ('العابد بط 1.30 - 1.40 كجم', 269.95, 339.95, 21, 1, [33.0, 10.0, 33.0, 50.0],
     'لحوم ودواجن وأسماك', '1.30 - 1.40 كجم', 1.3, 'kg', 'كجم', 'وزن'),
    ('كوكي ناجتس 400 جم', 124.95, 148.95, 16, 1, [66.0, 23.0, 33.0, 37.0],
     'مجمدات', '400 جم', 400, 'g', 'كجم', 'وزن'),
    ('افانتي شرائح شيدر طبيعي مستورد 200 جم', 89.95, 104.95, 14, 1, [13.0, 62.0, 32.0, 34.0],
     'ألبان وأجبان', '200 جم', 200, 'g', 'كجم', 'وزن'),
    ('افانتي جينة شيدر انواع شرائح 200 جم', 69.95, 78.75, 12, 1, [47.0, 62.0, 36.0, 36.0],
     'ألبان وأجبان', '200 جم', 200, 'g', 'كجم', 'وزن'),

    # ---- صفحة ٢ ----
    ('جهينة عصير مانجو - اناناس 1 لتر', 33.95, 38.95, 13, 2, [1.0, 14.0, 32.0, 50.0],
     'مشروبات', '1 لتر', 1000, 'ml', 'لتر', 'حجم'),
    ('جهينة عصير برتقال - تفاح 1 لتر', 32.95, 38.95, 15, 2, [33.0, 14.0, 33.0, 50.0],
     'مشروبات', '1 لتر', 1000, 'ml', 'لتر', 'حجم'),
    ('نوتيلا شيكولاتة سبرد 750 جم', 124.95, 174.95, 29, 2, [66.0, 24.0, 33.0, 40.0],
     'معلبات وعطارة', '750 جم', 750, 'g', 'كجم', 'وزن'),
    ('العبد سمسمية بار 40 جم', 9.95, 11.45, 17, 2, [1.0, 66.0, 29.0, 32.0],
     'سكر وحلويات', '40 جم', 40, 'g', 'كجم', 'وزن'),
    ('تايجر اكسلانس بطاطس انواع 58 - 68 جم', 12.75, 14.75, 15, 2, [30.0, 66.0, 32.0, 32.0],
     'بقالة', '58 - 68 جم', 58, 'g', 'كجم', 'وزن'),
    ('هاتلو وافل كونز محشو شوكولاتة 100 جم', 19.95, 34.95, 43, 2, [63.0, 66.0, 33.0, 32.0],
     'مجمدات', '100 جم', 100, 'g', 'كجم', 'وزن'),

    # ---- صفحة ٣ ----
    ('اريال مسحوق غسالات اوتوماتيك 2.5 كجم', 234.95, 272.95, 14, 3, [1.0, 14.0, 48.0, 50.0],
     'منظفات المنزل', '2.5 كجم', 2500, 'g', 'كجم', 'وزن'),
    ('فاميليا مناديل مطبخ 6 رول', 70.95, 89.95, 21, 3, [49.0, 24.0, 48.0, 38.0],
     'مناديل وورقيات', '6 رول', 6, 'pcs', 'قطعة', 'عدد'),
    ('بروتكس اكياس ساندوتش شفاف 25 × 30 سم', 34.95, 39.75, 14, 3, [1.0, 66.0, 31.0, 32.0],
     'أدوات منزلية', '25 × 30 سم', None, None, None, None),
    ('بروتكس مفرش سفرة 90 × 110 سم', 34.95, 43.95, 20, 3, [32.0, 66.0, 30.0, 32.0],
     'أدوات منزلية', '90 × 110 سم', None, None, None, None),
    ('دوش صابون سائل لليدين 500 مل', 39.95, 44.95, 11, 3, [62.0, 66.0, 32.0, 32.0],
     'العناية الشخصية', '500 مل', 500, 'ml', 'لتر', 'حجم'),
]


def build():
    out = []
    seen = {}
    for (name, price, old, badge, page, box, cat, size,
         sval, sunit, basis, utype) in ROWS:
        seen[page] = seen.get(page, 0) + 1
        rid = 'bim-ss21-p%02d-%02d' % (page, seen[page])
        row = OrderedDict()
        row['store'] = STORE
        row['name'] = name
        row['price'] = price
        row['oldPrice'] = old
        row['startDate'] = START
        row['endDate'] = END
        row['dateText'] = DATE_TEXT
        row['endType'] = 'date'
        row['category'] = cat
        row['image'] = ''
        row['size'] = size
        row['qtyText'] = size if sunit == 'pcs' else ''
        if rid == 'bim-ss21-p03-02':
            row['packCount'] = 6
            row['packUnit'] = 'رول'
        row['alsoAt'] = []
        row['srcPage'] = '%s/p%02d' % (SRC, page)
        row['flyerFile'] = '%s/p%02d.jpg' % (DIR, page)
        row['srcBox'] = list(box)
        row['pageNo'] = page
        row['srcWeb'] = WEB
        row['id'] = rid
        row['flyer'] = 'bim-' + SLUG
        row['printedDiscount'] = badge
        row['promoNote'] = PROMO
        row['availabilityNote'] = 'حتى نفاد الكمية'
        row['sizeValue'] = sval
        row['sizeUnit'] = sunit
        row['unitBasis'] = basis
        row['unitType'] = utype
        # نطاق سعرين: unitPrice على أصغر رقم، وبس لما الفرق ≤ ١٠٪ (قاعدة ١٥ ديسمبر)
        wide = False
        m = re.search(r'(\d+(?:\.\d+)?)\s*[-–]\s*(\d+(?:\.\d+)?)', size)
        if m and sval:
            lo, hi = float(m.group(1)), float(m.group(2))
            if lo and (hi - lo) / lo > 0.10:
                wide = True
        if sval is None or wide:
            row['unitPrice'] = None
            row['no_unit'] = True
        else:
            if sunit == 'pcs':
                row['unitPrice'] = round(price / sval, 2)
            elif sunit in ('kg', 'l'):
                row['unitPrice'] = round(price / sval, 2)
            else:
                row['unitPrice'] = round(price / sval * 1000.0, 2)
        row['discountCalc'] = round((old - price) * 100.0 / old, 1)
        # البادج المطبوع مش مطابق للحساب في ٣ صفوف: البادج بيتسجل في printedBadge
        # والرقمين في badgeVsPrices، وprintedDiscount بيفضل فاضي (مش بنخترع نسبة).
        BADGE_OFF = {
            'bim-ss21-p03-03': ('خصم 14%', 'البادج المطبوع ١٤٪ والحساب ١٢٫٠٨٪ — البادج مش مستخدم، القرار لمعتز'),
            'bim-ss21-p02-04': ('خصم 17%', 'البادج المطبوع ١٧٪ والحساب ١٣٫١٪ — البادج مش مستخدم، القرار لمعتز'),
            'bim-ss21-p02-05': ('خصم 15%', 'البادج المطبوع ١٥٪ والحساب ١٣٫٥٦٪ — البادج مش مستخدم، القرار لمعتز'),
        }
        if rid in BADGE_OFF:
            badge_txt, note = BADGE_OFF[rid]
            row['printedDiscount'] = None
            row['printedBadge'] = badge_txt
            row['badgeVsPrices'] = OrderedDict([
                ('diff', round(old - price, 2)),
                ('pct', round((old - price) * 100.0 / old, 2)),
                ('note', note),
            ])
        out.append(row)
    return out


if __name__ == '__main__':
    rows = build()
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
        off_path = os.path.join(HERE, 'offers.json')
        offers = json.load(open(off_path, encoding='utf-8'))
        offers = [o for o in offers if not str(o.get('id', '')).startswith('bim-ss21-')]
        offers.extend(rows)
        with open(off_path, 'w', encoding='utf-8') as f:
            f.write(json.dumps(offers, ensure_ascii=False, separators=(',', ':')))

        idx_path = os.path.join(HERE, 'magazines/index.json')
        with open(idx_path, encoding='utf-8') as f:
            idx = json.load(f, object_pairs_hook=OrderedDict)
        idx[KEY] = OrderedDict([
            ('dir', DIR), ('pages', 3), ('start', START), ('end', END),
            ('srcWeb', WEB), ('store', STORE),
        ])
        with open(idx_path, 'w', encoding='utf-8') as f:
            f.write(json.dumps(idx, ensure_ascii=False, indent=2))
        print('applied rows %d, total offers %d' % (len(rows), len(offers)), file=sys.stderr)
    else:
        print(json.dumps(rows, ensure_ascii=False, indent=1))
        print('rows %d' % len(rows), file=sys.stderr)
