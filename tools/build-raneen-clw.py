#!/usr/bin/env python3
"""رنين — خصومات على الملابس والأحذية (Clothing and footwear deals) — ١٣ صفحة، ٢٢–٢٣ ديسمبر ٢٠٢٦.

المصدر: https://www.wowdeals.me/eg/raneen/catalogs/clothing-and-footwear-deals
        ١٣ صفحة، من ٢٢ إلى ٢٣ ديسمبر ٢٠٢٦، ٤٩ فرع.

ص١ غلاف. ص٢ و ص٣ كروت خصم على ماركات (١٠٪ جيل / ١٠٪ قطونيل / ١٠٪ ديكس / ٢٠٪ لافام / ٢٠٪ كريستال / «ادفع ٣٠٠ جنيه»)
بدون سعر منتج → مفيش صفوف. ص٤–ص١٣ شبكة ٢×٢ (ص١٣ كارت واحد بعرض الصفحة).
كل كارت بسعر قديم مطبوع مشطوب + سعر جديد.

قاعدة معتز (٢١ ديسمبر ٠١:٤٧): منتج موجود بسعر نفسه في فلاير أحدث = تحديث للصف القديم مش صف جديد،
بشرط إن التواريخ تمدّد العمر. كتالوج ٢٠ ديسمبر (clothing-shoes-discounts-20-december) بيغطي ٢٠–٢١ ديسمبر،
والجديد بيغطي ٢٢–٢٣ → التمديد لـ ٢٣ ديسمبر. الصفوف المطابقة بتتحدّث في مكانها (endDate + dateText +
srcPage/flyerFile/pageNo/srcBox/srcWeb) والاسم القديم بيفضل زي ما هو.
"""
import json, os, sys
from collections import OrderedDict

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = 'clothing-and-footwear-deals'
DIR = 'magazines/raneen/' + SLUG
SRC = 'raneen/' + SLUG
KEY = 'raneen/' + SLUG
WEB = 'https://www.wowdeals.me/eg/raneen/catalogs/' + SLUG
START, END = '2026-12-22', '2026-12-23'
DATE_TEXT = 'من ٢٢ إلى ٢٣ ديسمبر ٢٠٢٦'
STORE = 'رنين'
CAT = 'ملابس'

Q = {
    'tl': [0.5, 0.5, 48.5, 48.5],
    'tr': [51.0, 0.5, 48.5, 48.5],
    'bl': [0.5, 51.0, 48.5, 48.5],
    'br': [51.0, 51.0, 48.5, 48.5],
}

# صفوف جديدة: page, quad, name, price, oldPrice, size
NEW = [
    (6, 'tl', 'دفاية حريمى فاير', 249, 299, 'ألوان و أشكال - فري سايز'),
    (6, 'br', 'سويت شيرت شبابى', 199, 399, 'ميلتون - ألوان و موديلات مختلفة - مقاس ٨ : ١٨'),
    (8, 'tl', 'صابوه أولادى', 199, 299, 'إيفا - موديل تشونا - مقاس ٣٢ : ٣٥'),
    (8, 'bl', 'سليبر رجالى', 99, 199, 'ألوان - مقاس ٤٢ : ٤٥'),
    (9, 'tl', 'كوتشى رجالى تريكو', 99, 199, 'بنص - ألوان - موديلات - مقاس ٤١ : ٤٥'),
    (9, 'tr', 'سليبر رجالى', 129, 199, 'ألوان - مقاس ٤٢ : ٤٥'),
    (10, 'tl', 'سليبر حريمى مطاط', 99, 149, 'ألوان - مقاس ٣٧ : ٤١'),
    (11, 'tl', 'صابوه حريمى أشكال و ألوان', 129, 199, 'أشكال و ألوان - مقاس ٣٧ : ٤١'),
    (12, 'tr', 'طقم اندر حريمى ٢ قطعة ليكرا', 99, 129, 'ليكرا ديربي ألوان - M : 3XL'),
]

# تحديث صفوف ٢٠ ديسمبر (clothing-shoes-discounts-20-december، ٢٠–٢١ ديسمبر):
# نفس المنتج بنفس السعر ونفس السعر المشطوب في الفلاير الأحدث → تمديد العمر لـ ٢٣ ديسمبر.
# old_id, page, quad, price, oldPrice المطبوع على الكارت الجديد
UPD = [
    ('raneen-cloth20-p39', 4, 'tl', 99, 179),
    ('raneen-cloth20-p38', 4, 'tr', 99, 149),
    ('raneen-cloth20-p37', 4, 'bl', 99, 149),
    ('raneen-cloth20-p36', 4, 'br', 199, 279),
    ('raneen-cloth20-p34', 5, 'tl', 299, 449),
    ('raneen-cloth20-p32', 5, 'tr', 79, 99),
    ('raneen-cloth20-p05', 5, 'bl', 99, 149),
    ('raneen-cloth20-p04', 5, 'br', 99, 129),
    ('raneen-cloth20-p30', 6, 'tr', 229, 297),
    ('raneen-cloth20-p29', 6, 'bl', 229, 258),
    ('raneen-cloth20-p26', 7, 'tl', 399, 499),
    ('raneen-cloth20-p25', 7, 'tr', 399, 499),
    ('raneen-cloth20-p19', 7, 'bl', 79, 149),
    ('raneen-cloth20-p18', 7, 'br', 99, 199),
    ('raneen-cloth20-p21', 8, 'tr', 99, 199),
    ('raneen-cloth20-p23', 8, 'br', 99, 179),
    ('raneen-cloth20-p20', 9, 'bl', 129, 249),
    ('raneen-cloth20-p15', 9, 'br', 79, 99),
    ('raneen-cloth20-p11', 10, 'tr', 129, 199),
    ('raneen-cloth20-p12', 10, 'br', 129, 199),
    ('raneen-cloth20-p09', 11, 'br', 129, 199),
    ('raneen-cloth20-p10', 12, 'tl', 129, 199),
    ('raneen-cloth20-p17', 12, 'br', 99, 149),
    ('raneen-cloth20-p27', 12, 'bl', 249, 449),
    ('raneen-cloth20-p22', 13, 'tl', 99, 149),
]

# تصحيح مقاس مقروء غلط في صف قديم بقى كارت الفلاير الجديد هو مصدره
SIZE_FIX = {'raneen-cloth20-p18': 'إيفا - موديل لبيبو - مقاس ٢٢ : ٣٠'}

# كروت مطبوعة بنفس الاسم ونفس السعر ونفس سطر المقاس زي بعض → عرض واحد، مفيش صف تاني:
#   ص١٠ كارت بليس (سليبر حريمى ١٢٩) — الاسم والمقاس مطابقين لكارت ص١٠ يمين
#   ص١١ كارت توب رايت وكارت بليس (صابوه حريمى ١٢٩) — مطابقين لكارت ص١٠ بليس
SKIPPED = ['p10-bl', 'p11-tr', 'p11-bl']


def src_box(q, page):
    return [0.5, 0.5, 99.0, 99.0] if page == 13 else list(Q[q])


def new_rows():
    out = []
    for (page, q, name, price, old, size) in NEW:
        row = OrderedDict()
        row['id'] = 'raneen-clw-p%02d-%s' % (page, q)
        row['store'] = STORE
        row['name'] = name
        row['price'] = float(price)
        row['oldPrice'] = float(old)
        row['startDate'] = START
        row['endDate'] = END
        row['dateText'] = DATE_TEXT
        row['endType'] = 'date'
        row['category'] = CAT
        row['size'] = size
        row['sizeValue'] = None
        row['sizeUnit'] = None
        row['unitBasis'] = None
        row['unitType'] = None
        row['unitPrice'] = None
        row['packCount'] = None
        row['srcPage'] = '%s/p%02d' % (SRC, page)
        row['flyerFile'] = '%s/p%02d.jpg' % (DIR, page)
        row['srcBox'] = src_box(q, page)
        row['pageNo'] = page
        row['srcWeb'] = WEB
        row['image'] = ''
        row['alsoAt'] = []
        row['discountCalc'] = round((old - price) * 100.0 / old, 1)
        row['no_unit'] = True
        out.append(row)
    return out


if __name__ == '__main__':
    rows = new_rows()
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
        off_path = os.path.join(HERE, 'offers.json')
        offers = json.load(open(off_path, encoding='utf-8'))
        by_id = {o['id']: o for o in offers}
        offers = [o for o in offers if not str(o.get('id', '')).startswith('raneen-clw-')]
        offers.extend(rows)
        changed = []
        for (oid, page, q, price, old) in UPD:
            o = by_id.get(oid)
            if o is None:
                print('MISSING old row %s' % oid, file=sys.stderr)
                continue
            if abs(o['price'] - price) > 0.01 or abs(o['oldPrice'] - old) > 0.01:
                print('PRICE MISMATCH %s old %s/%s new %s/%s' % (oid, o['price'], o['oldPrice'], price, old), file=sys.stderr)
                continue
            before = (o['endDate'], o['srcPage'])
            o['endDate'] = END
            o['dateText'] = 'العروض سارية من ٢٠ إلى ٢٣ ديسمبر ٢٠٢٦'
            o['srcPage'] = '%s/p%02d' % (SRC, page)
            o['flyerFile'] = '%s/p%02d.jpg' % (DIR, page)
            o['pageNo'] = page
            o['srcBox'] = src_box(q, page)
            o['srcWeb'] = WEB
            if oid in SIZE_FIX:
                o['size'] = SIZE_FIX[oid]
            changed.append((oid, before, (o['endDate'], o['srcPage'])))
        with open(off_path, 'w', encoding='utf-8') as f:
            f.write(json.dumps(offers, ensure_ascii=False, separators=(',', ':')))
        idx_path = os.path.join(HERE, 'magazines/index.json')
        with open(idx_path, encoding='utf-8') as f:
            idx = json.load(f, object_pairs_hook=OrderedDict)
        idx[KEY] = OrderedDict([
            ('dir', DIR), ('pages', 13), ('start', START), ('end', END),
            ('srcWeb', WEB), ('store', STORE),
        ])
        with open(idx_path, 'w', encoding='utf-8') as f:
            f.write(json.dumps(idx, ensure_ascii=False, indent=2))
        print('new %d, updated %d, total %d' % (len(rows), len(changed), len(offers)), file=sys.stderr)
        for c in changed:
            print('  upd %s %s -> %s' % c, file=sys.stderr)
    else:
        print('new %d, updates %d, skipped %d' % (len(rows), len(UPD), len(SKIPPED)), file=sys.stderr)
