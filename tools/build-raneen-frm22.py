#!/usr/bin/env python3
"""رنين — خصومات المفروشات والسجاد والمراتب (Furniture, rugs and mattress deals) — ١٢ صفحة، ٢٢–٢٣ ديسمبر ٢٠٢٦.

المصدر: https://www.wowdeals.me/eg/raneen/catalogs/furniture-rugs-and-mattress-deals
        ١٢ صفحة، من ٢٢ إلى ٢٣ ديسمبر ٢٠٢٦، ٤٩ فرع، «المراتب المختارة تشمل شحن مجاني حسب المحدد في الكتالوج».

ص١ غلاف. الصفحات ٢–١٢: ٤ كروت في الأغلب، وص٨/ص٩/ص١٠ فيها ٦ كروت (٢ كبير فوق + ٤ صغير تحت أو العكس)،
ص١١ فيها ٥ كروت (٢ صغير + ١ كبير فوق، ٢ كبير تحت). كل كارت بسعر قديم مطبوع مشطوب + سعر جديد.

قاعدة معتز (٢١ ديسمبر ٠١:٤٧): منتج موجود بسعر نفسه في فلاير أحدث = تحديث الصف القديم مش صف جديد،
بس لو الـendDate عنده ٢٣ ديسمبر أو بعده يفضل زي ما هو. كتالوج المفروشات القديم
(furniture-rugs-mattress-discounts-20-december) كله بينتهي ٢٠٢٦-١٢-٢٣ أصلاً، و٤٩ كارت من الجديد
اتطابقوا معاه بنفس السعر ونفس السعر المشطوب → مفيش صف جديد ولا تعديل لهم.
الـ١٠ صفوف الجديدة هنا هي الكروت اللي ملهاش صف قديم.

اختلافين سعر (نفس المنتج ونفس السعر المشطوب بس السعر الجديد أعلى ١٠٠ جنيه) اتبعتوا لمعتز كسؤال،
والصفوف القديمة اتسابت زي ما هي: raneen-frm20-p45 (٤٥٩٩ مقابل ٤٦٩٩ مطبوع) و
raneen-frm20-p35 (٩٩٩٩ مقابل ١٠٠٩٩ مطبوع).

ص١٠ كارت توب رايت مكرر: نفس الجزامة اللي في كارت توب ليفت بنفس السعر ونفس الاسم (فرق ١ سم في الارتفاع)
→ عرض واحد، مفيش صف تاني.
"""
import json, os, sys
from collections import OrderedDict

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = 'furniture-rugs-and-mattress-deals'
DIR = 'magazines/raneen/' + SLUG
SRC = 'raneen/' + SLUG
KEY = 'raneen/' + SLUG
WEB = 'https://www.wowdeals.me/eg/raneen/catalogs/' + SLUG
START, END = '2026-12-22', '2026-12-23'
DATE_TEXT = 'من ٢٢ إلى ٢٣ ديسمبر ٢٠٢٦'
STORE = 'رنين'
CAT = 'منزل وأجهزة'
FREE = 'شحن مجاني - التوصيل ضمن النطاق الجغرافي للفرع'

# id-suffix, page, box[x,y,w,h], name, price, oldPrice, size, brand
ROWS = [
    ('p02-tr', 2, [50.5, 0.5, 49.0, 48.5], 'مرتبة سرير سامبا eldora', 3799, 3990, 'مقاس ١٢٠×١٩٥ سم - ارتفاع ٢٣ سم', 'eldora'),
    ('p03-tl', 3, [0.5, 0.5, 49.0, 48.5], 'مرتبة جولد هايياتس habitat', 5099, 5470, 'متصلة - مقاس ١٢٠×١٩٥ سم - ارتفاع ٢٣ سم', 'habitat'),
    ('p03-tr', 3, [50.5, 0.5, 49.0, 48.5], 'مرتبة سليبي جولادي', 5699, 7041, 'مقاس ١٢٠×١٩٥ سم - ارتفاع ٢٦ سم', None),
    ('p03-bl', 3, [0.5, 50.0, 49.0, 48.5], 'مرتبة فرست ريبوند German', 6199, 8036, 'مقاس ١٢٠×١٩٥ سم - ارتفاع ٢٦ سم', 'German'),
    ('p03-br', 3, [50.5, 50.0, 49.0, 48.5], 'مرتبة سوير', 6599, 7415, 'مقاس ١٢٠×١٩٥ سم - ارتفاع ٢٣ سم', None),
    ('p04-tl', 4, [0.5, 0.5, 49.0, 48.5], 'مرتبة المأمون أورنج', 7699, 8473, 'مقاس ١٦٠×١٩٥ سم - ارتفاع ٢٣ سم', None),
    ('p04-tr', 4, [50.5, 0.5, 49.0, 48.5], 'مرتبة سرير سليبي كمفورت', 8899, 10984, 'مقاس ١٦٠×١٩٥ سم - ارتفاع ٢٨ سم', None),
    ('p04-br', 4, [50.5, 50.0, 49.0, 48.5], 'مرتبة هيفن هايياتس', 11299, 12763, 'مقاس ١٦٠×١٩٥ سم - ارتفاع ٢٨ سم', None),
    ('p05-tl', 5, [0.5, 0.5, 49.0, 48.5], 'مرتبة فيسكو بيدك سوست منفصلة ENGLANDER', 17999, 19050, 'مقاس ١٦٠×١٩٥ سم - ارتفاع ٢٧ سم', 'ENGLANDER'),
    ('p12-tl', 12, [0.5, 0.5, 49.0, 48.5], 'مرتبة سرير روز سيلفر American', 3499, 4620, 'مقاس ١٢٠×١٩٥ سم - إرتفاع ٢٦ سم', 'American'),
]


def build():
    out = []
    for (sfx, page, box, name, price, old, size, brand) in ROWS:
        row = OrderedDict()
        row['id'] = 'raneen-frm22-' + sfx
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
        row['srcBox'] = list(box)
        row['pageNo'] = page
        row['srcWeb'] = WEB
        row['image'] = ''
        row['alsoAt'] = []
        row['spec'] = size
        row['discountCalc'] = round((old - price) * 100.0 / old, 1)
        row['promoNote'] = FREE
        if brand:
            row['brand'] = brand
        row['no_unit'] = True
        out.append(row)
    return out


if __name__ == '__main__':
    rows = build()
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
        off_path = os.path.join(HERE, 'offers.json')
        offers = json.load(open(off_path, encoding='utf-8'))
        offers = [o for o in offers if not str(o.get('id', '')).startswith('raneen-frm22-')]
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
        print('applied %d rows, total %d' % (len(rows), len(offers)), file=sys.stderr)
    else:
        print('rows %d' % len(rows), file=sys.stderr)
