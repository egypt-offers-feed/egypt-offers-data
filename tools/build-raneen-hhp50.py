#!/usr/bin/env python3
"""رنين — «كل اللي بيتك محتاجه من ٥٠ إلى ١٠٠ جنيه» (Household Picks at EGP 50 and 100).

المصدر: https://www.wowdeals.me/eg/raneen/catalogs/household-picks-at-egp-50-and-100
        ١٢ صفحة، من ٢٢ إلى ٢٣ ديسمبر ٢٠٢٦، ٤٩ فرع، «Terms and conditions apply».

ص١ غلاف «رنين عشرة سنين — كل اللي بيتك محتاجه من 50 إلى 100 جنيه» بدون منتج.
الصفحات ٢–١٢ شبكة ٢×٢ (كارت لكل ربع): صورة + بادج السعر (٥٠ أو ١٠٠ جنيه) + الاسم + سطر المواصفات.
ص١٢ الكارت الشمال تحت فاضي (أبيض) — ٣ كروت بس.

ص٥ كارت ٤ (٣ شماعة بناطيل ٥ دور) مش منزّل: نفس المنتج بنفس السعر ٥٠ موجود
أصلاً من فلاير home-decor-discounts-20-december ص٢٢ (بسعر قديم ٧٨) — تكرار.

سعر ثابت ٥٠/١٠٠ جنيه، مفيش سعر قديم ومفيش بادج خصم مطبوع.
sizeValue = إجمالي الطقم (عدد القطع × السعة) لما السعة مطبوعة؛
أطقم بمقاسات مختلفة أو مقاسات بالسنتيمتر من غير سعة → من غير سعر وحدة (سعر وحدة غلط أسوأ من فاضي).
"""
import json, os, sys
from collections import OrderedDict

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = 'household-picks-at-egp-50-and-100'
DIR = 'magazines/raneen/' + SLUG
SRC = 'raneen/' + SLUG
KEY = 'raneen/' + SLUG
WEB = 'https://www.wowdeals.me/eg/raneen/catalogs/' + SLUG
START, END = '2026-12-22', '2026-12-23'
DATE_TEXT = 'من ٢٢ إلى ٢٣ ديسمبر ٢٠٢٦'
STORE = 'رنين'
CAT = 'منزل وأجهزة'

Q = {
    'tl': [0.5, 0.5, 48.5, 48.5],
    'tr': [51.0, 0.5, 48.5, 48.5],
    'bl': [0.5, 51.0, 48.5, 48.5],
    'br': [51.0, 51.0, 48.5, 48.5],
}

# (page, quadrant, name, price, size, sizeValue(ml), packCount, unitPrice)
ROWS = [
    (2, 'tl', 'براد زجاج حراري غطاء خشبي', 100, '١ لتر', 1000, None, 100.00),
    (2, 'tr', 'دورق مياه زجاج بغطاء بلاستيك مضلع', 100, '١٫٥ لتر', 1500, None, 66.67),
    (2, 'bl', 'زجاجة مياه زجاج مستديرة بغطاء دوار', 50, '١ لتر - قطعة واحدة', 1000, None, 50.00),
    (2, 'br', 'طقم بولة زجاج ٦ قطع', 50, '٦ قطع - مقاس ١٤ سم', None, 6, None),
    (3, 'tl', '٢ سكرية زجاج بالغطاء', 50, '٢ قطعة - سعة ٣٠٠ مللي', 600, 2, 83.33),
    (3, 'tr', 'طبق زجاج', 50, 'مقاس ٣٠ سم', None, None, None),
    (3, 'bl', 'طقم مج زجاج ٦ قطع ٢١٠ مللي', 50, '٦ قطع - سعة ٢١٠ مللي', 1260, 6, 39.68),
    (3, 'br', 'دورق زجاج بغطاء بلاستيك', 50, '١٫٥ لتر', 1500, None, 33.33),
    (4, 'tl', 'طقم مج زجاج ٣ قطع ١٩٠ مللي', 50, '٣ قطع - مقاس ١٩٠ مللي', 570, 3, 87.72),
    (4, 'tr', 'طقم شوب زجاج ٣ قطع سلفانا', 50, '٣ قطع - ٢٨٠ مللي - سلفانا', 840, 3, 59.52),
    (4, 'bl', '٢ بولة شيف زجاج', 50, '٢ قطعة - ٣٤٠ مللي', 680, 2, 73.53),
    (4, 'br', 'بونبونيرة زجاج شفاف', 50, 'أشكال و مقاسات', None, None, None),
    (5, 'tl', 'طقم صواني فخار ٣ قطع', 50, '٣ قطع - مقاسات', None, 3, None),
    (5, 'tr', '٢ زجاجة مياه زجاج بغطاء شكل وردة', 50, '٢ قطعة - ١٠٠٠ مللي لكل زجاجة', 2000, 2, 25.00),
    (5, 'bl', '٤ كوب عصير زجاج', 50, '٤ قطع - أشكال و مقاسات', None, 4, None),
    (6, 'tl', 'طقم شماعة ملابس ١٢ قطعة', 50, '١٢ قطعة - مقاس ٣٨ سم', None, 12, None),
    (6, 'tr', 'سبت غسيل بلاستيك', 50, 'مستدير - ٤٥ × ٣٠ سم - ٢ يد', None, None, None),
    (6, 'bl', 'طقم علب ثلاجة ٦ قطع', 50, '٦ قطع - مقاسات - شفاف', None, 6, None),
    (6, 'br', 'سبت مستطيل ٣ قطع', 50, '٣ قطع - مقاس ٢ لتر', 6000, 3, 8.33),
    (7, 'tl', '٢ شوب زجاج كولسيام', 50, '٢ قطعة - سعة ٣٦٠ مللي', 720, 2, 69.44),
    (7, 'tr', 'جرادل بلاستيك بالعصارة', 50, '٢٠ لتر', 20000, None, 2.50),
    (7, 'bl', 'طقم مج زجاج ٦ قطع فيروز', 50, '٦ قطع - ١٠٠ مللي', 600, 6, 83.33),
    (7, 'br', 'طقم مج زجاج ٦ قطع لوتس', 50, '٦ قطع - ٩٠ مللي', 540, 6, 92.59),
    (8, 'tl', 'طبق فواكه زجاج رويال', 100, 'بالقاعدة - مقاس ٣٥ سم - ألوان', None, None, None),
    (8, 'tr', 'طقم مج شاي زجاج ١٢ قطعة', 100, '٦ مج ١٩٠ مللي + ٦ طبق', None, 12, None),
    (8, 'bl', 'طقم براد تقديم زجاج حراري ٥ قطع', 100, 'براد ١٢٥٠:١٠٠٠ مللي بمصفاة + ٤ منجان ١٥٠:١٠٠ مللي', None, 5, None),
    (8, 'br', 'مج حراري بغطاء كليبس', 100, '٣٨٠ مللي', 380, None, 263.16),
    (9, 'tl', 'زجاجة مياه ستانلس من الداخل', 100, '٥٥٠ مللي - غطاء برباط ماكس', 550, None, 181.82),
    (9, 'tr', 'مج حراري بشاشة ديجيتال', 100, '٥٠٠ مللي - ستانلس من الداخل', 500, None, 200.00),
    (9, 'bl', 'طقم مج زجاج ٦ قطع أشكال و مقاسات', 100, 'أشكال و مقاسات', None, 6, None),
    (9, 'br', 'طقم مج زجاج ١٢ قطعة نوفا', 100, '٦ مج شاي ٢٤٠ مللي + ٦ مج قهوة ١٨٠ مللي', None, 12, None),
    (10, 'tl', 'طقم شوب زجاج ٦ قطع ٤٤٥ مللي', 100, '٦ قطع - سعة ٤٤٥ مللي', 2670, 6, 37.45),
    (10, 'tr', 'مقلاية ألومنيوم بيدين', 100, 'ستانلس - مقاس ٢٤ سم', None, None, None),
    (10, 'bl', 'طقم مج زجاج ٦ قطع ٢٤٠ مللي', 100, '٦ قطع - سعة ٢٤٠ مللي', 1440, 6, 69.44),
    (10, 'br', 'طقم بولة زجاج شفاف ٦ قطع', 100, '٦ قطع - سعة ٣٠٠ مللي', 1800, 6, 55.56),
    (11, 'tl', 'مقلاية غويطة ألومنيوم', 100, 'يد ستانلس - مقاس ٢٤ سم', None, None, None),
    (11, 'tr', 'طقم صواني ٣ قطع', 100, '٣ قطع - مستديرة - مقاسات', None, 3, None),
    (11, 'bl', 'طقم كوب زجاج ٦ قطع', 100, '٦ قطع - سعة ٣٦٠ مللي', 2160, 6, 46.30),
    (11, 'br', 'قاعدة ثلاجة معدن ٢ عجلة', 100, 'من ٤٥ سم : ٧٠ سم', None, None, None),
    (12, 'tl', 'طقم توزيع سيليكون ٣ قطع', 100, '٣ قطع - (فرشاة + سباتولا + ملعقة)', None, 3, None),
    (12, 'tr', 'ترمس قهوة ستانلس حراري', 100, 'مقاس ٢٥٠ مللي - ألوان', 250, None, 400.00),
    (12, 'br', 'شيالة فواكه معدن ألوان ٢ دور', 100, 'مستطيلة بيد خشب - مقاس ٣١×٣٠×٢٠ سم', None, None, None),
]


def build():
    out = []
    for (page, q, name, price, size, sval, pc, up) in ROWS:
        row = OrderedDict()
        row['id'] = 'raneen-hhp-p%02d-%s' % (page, q)
        row['store'] = STORE
        row['name'] = name
        row['price'] = float(price)
        row['oldPrice'] = None
        row['startDate'] = START
        row['endDate'] = END
        row['dateText'] = DATE_TEXT
        row['endType'] = 'date'
        row['category'] = CAT
        row['size'] = size
        row['sizeValue'] = None if sval is None else float(sval)
        row['sizeUnit'] = None if sval is None else 'ml'
        row['unitBasis'] = None if sval is None else 'لتر'
        row['unitType'] = None if sval is None else 'حجم'
        row['unitPrice'] = up
        row['packCount'] = pc
        row['srcPage'] = '%s/p%02d' % (SRC, page)
        row['flyerFile'] = '%s/p%02d.jpg' % (DIR, page)
        row['srcBox'] = list(Q[q])
        row['pageNo'] = page
        row['srcWeb'] = WEB
        row['image'] = ''
        row['alsoAt'] = []
        if sval is None:
            row['no_unit'] = True
        out.append(row)
    return out


if __name__ == '__main__':
    rows = build()
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
        off_path = os.path.join(HERE, 'offers.json')
        offers = json.load(open(off_path, encoding='utf-8'))
        offers = [o for o in offers if not str(o.get('id', '')).startswith('raneen-hhp-')]
        offers.extend(rows)
        with open(off_path, 'w', encoding='utf-8') as f:
            f.write(json.dumps(offers, ensure_ascii=False, separators=(',', ':')))
        idx_path = os.path.join(HERE, 'magazines/index.json')
        with open(idx_path, encoding='utf-8') as f:
            idx = json.load(f, object_pairs_hook=OrderedDict)
        idx[KEY] = OrderedDict([
            ('dir', DIR), ('pages', 12), ('start', START), ('end', END),
            ('srcWeb', WEB), ('store', STORE),
        ])
        with open(idx_path, 'w', encoding='utf-8') as f:
            f.write(json.dumps(idx, ensure_ascii=False, indent=2))
        print('applied rows %d, total offers %d' % (len(rows), len(offers)), file=sys.stderr)
    else:
        print('rows %d' % len(rows), file=sys.stderr)
