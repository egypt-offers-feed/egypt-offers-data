#!/usr/bin/env python3
"""رنين — «منتجات تكمل بيتك بـ٢٠٠ جنيه» (EGP 200 home essentials).

المصدر: https://www.wowdeals.me/eg/raneen/catalogs/egp-200-home-essentials-offer
        ٤٥ صفحة، من ٢٧ إلى ٢٨ ديسمبر ٢٠٢٦ (Start/End Date على صفحة المصدر).

ص١ غلاف «رنين عشرة سنين — عروض يناير عندنا وأكتر» بدون منتج.
الصفحات ٢–٤٥: منتج واحد لكل صفحة — الاسم + سطر المواصفات تحت يمين،
وبادج السعر ٢٠٠ جنيه تحت شمال. مفيش سعر قديم ومفيش بادج خصم مطبوع في أي صفحة.

سعر ثابت ٢٠٠ جنيه على كل صفحة.
سعر الوحدة بيتحسب بس لما سعة واحدة مطبوعة وعدد القطع معروف (كوباية/برطمان/سلة).
أطقم بمقاسات أو سعات مختلفة → من غير سعر وحدة (سعر وحدة غلط أسوأ من فاضي)،
وكذلك مقاسات السنتيمتر والأدوات (مقلاة، جزامة، ترولي) — الحجم مش هو المنتج.
"""
import json, os, sys
from collections import OrderedDict

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = 'egp-200-home-essentials-offer'
DIR = 'magazines/raneen/' + SLUG
SRC = 'raneen/' + SLUG
KEY = 'raneen/' + SLUG
WEB = 'https://www.wowdeals.me/eg/raneen/catalogs/' + SLUG
START, END = '2026-12-27', '2026-12-28'
DATE_TEXT = 'عروض يناير عندنا وأكتر — من ٢٧ إلى ٢٨ ديسمبر ٢٠٢٦'
STORE = 'رنين'
CAT = 'منزل وأجهزة'
PRICE = 200.0

# صفحة كاملة = كارت واحد (صورة فوق، اسم ومواصفات تحت يمين، بادج تحت شمال)
BOX = [1.5, 1.5, 97.0, 97.0]

# (page, name, size, sizeValue(ml) or None, packCount or None, unitPrice or None)
ROWS = [
    (2, 'قطاعة نايسر دايرس', 'متعددة الاستخدامات - بلاستيك - أسلحة معدن', None, None, None),
    (3, 'طقم صواني بلاستيك 3 قطع', 'رسومات - مقاسات مختلفة - طقم واحد', None, 3, None),
    (4, 'طقم علب ثلاجة بلاستيك 24 قطعة', 'شفاف مربعة بغطاء - ألوان - مقاسات مختلفة', None, 24, None),
    (5, 'طقم عصير زجاج فيرونا 7 قطع', 'ألوان', None, 7, None),
    (6, 'حلة ألومنيوم شيف كوك', 'مقاس 28', None, None, None),
    (7, 'حلة ألومنيوم بيدين ستانلس بالغطاء شيف كوك', 'مقاس 20 سم', None, None, None),
    (8, 'طقم مقلاية ألومنيوم شيف كوك 3 قطع', 'مقاس 16-20-24 سم', None, 3, None),
    (9, 'طقم مقلاية ألومنيوم شيف كوك 2 قطعة', 'مقلاية عميقة 28 سم + مقلاية 18 سم', None, 2, None),
    (10, 'صينية جرانيت مستديرة كلاسيك abdeen', 'مقاس 28 سم - ألوان', None, None, None),
    (11, 'صينية فرن ألومنيوم جامبو شيف كوك', 'مقاس 32 سم', None, None, None),
    (12, 'طقم عدلية معدن شيف كوك 4 قطع', 'مقاسات', None, 4, None),
    (13, 'طقم مصفاة معدن شيف كوك 4 قطع', 'مقاس (27-30-33-36) سم', None, 4, None),
    (14, 'طقم صواني تقديم ستانلس 5 قطع', 'مقاس (27-29-32-35-40.5) سم', None, 5, None),
    (15, 'صينية عشاء ستانلس مستديرة شيف كوك', 'مقاس 70 سم', None, None, None),
    (16, 'طقم صواني ميلامين ماربل 3 قطع', 'مستطيل - مقاس 18×28 سم - 22×33 سم - 25.7×37.5 سم', None, 3, None),
    (17, 'طقم صواني ميلامين مسطحة 3 قطع', 'أشكال', None, 3, None),
    (18, 'طقم صواني تقديم ROSEWOOD 3 قطع', 'خشب - بقاعدة زجاج - ألوان - رسومات و مقاسات', None, 3, None),
    (19, 'طقم كأس عصير زجاج CITY GLASS 6 قطع', 'سعة 220 مللي', 1320, 6, 151.52),
    (20, 'طقم شوب فيروز Luminarc 6 قطع', 'زجاج - 330 مللي - إماراتي', 1980, 6, 101.01),
    (21, 'طقم أكواب زجاج 24 قطعة',
     '6 شوب عصير 250 مللي + 6 كوب وسط 310 مللي + 6 كوب وسط 290 مللي + 6 كوب 150 مللي', None, 24, None),
    (22, 'طقم شوب زجاج باريل معرج Pasabahce 6 قطع', '500 مللي', 3000, 6, 66.67),
    (23, 'طقم شوب زجاج دينمكس Pasabahce 6 قطع', 'حفر - سعة 337 مللي - ألوان', 2022, 6, 98.91),
    (24, 'طقم بولة زجاج 16 قطعة', '6 بولة 12 سم + 6 بولة 14 سم + 4 بولة 17 سم', None, 16, None),
    (25, 'طقم خشاف زجاج مزخرف 7 قطع', '6 بولة مقاس 10 + بولة كبيرة مقاس 19 سم مستدير - ألوان', None, 7, None),
    (26, 'طبق فواكه زجاج', 'بقاعدة - مقاس 30 سم', None, None, None),
    (27, 'طقم أطباق زجاج 7 قطع', 'شكل سمكة - طبق كبير + 6 طبق صغير', None, 7, None),
    (28, 'طقم بولة بورسلين 6 قطع', 'ألوان - مقاس 11 سم', None, 6, None),
    (29, 'برطمان زجاج كليبس', '4 لتر - بغطاء - ألوان - قطعة واحدة', 4000, None, 50.00),
    (30, 'طقم برطمان توابل صاج ROSE GOLD 3 قطع', 'مستدير - سعة 1250 مللي - طقم واحد', None, 3, None),
    (31, 'طقم علب ثلاجة بلاستيك ELITE 6 قطع',
     'سعة 2 لتر / 1.5 لتر / 1 لتر / 800 مللي / 600 مللي / 400 مللي', None, 6, None),
    (32, 'طقم علب تخزين 5 قطع',
     'بلاستيك شفاف بكلبس - مقاسات مختلفة (1.2 لتر / 1.8 لتر / 2.4 لتر / 3.7 لتر / 8.5 لتر)', None, 5, None),
    (33, 'طقم علب بلاستيك شفاف 6 قطع', 'مقاسات', None, 6, None),
    (34, 'طقم أطباق بلاستيك 7 قطع', 'مربعة - مقاسات - ألوان', None, 7, None),
    (35, 'طقم أدوات تقطيع ستانلس 5 قطع', '5 قطع', None, 5, None),
    (36, 'طقم توزيع سيليكون 7 قطع', 'يد ستانلس بمقبض سيليكون - ستاند ستانلس - مستطيل كيرف', None, 7, None),
    (37, 'مكبس بيتي فور ستانلس', 'بمقبض بلاستيك / ستانلس + 20 غيار تزويق - أشكال مختلفة', None, None, None),
    (38, 'رول مفرش دانتيل', 'ألوان و رسومات - مقاس 10 متر بعرض 50 سم', None, None, None),
    (39, 'جزامة بلاستيك 5 رفوف', 'جراب قماش - مقاس 90×60×30 سم - قطعة واحدة', None, None, None),
    (40, 'ستاند منزلي', '5 دور متحرك - 4 عجلات بلاستيك أبيض', None, None, None),
    (41, 'ترايزة خشب MDF مستديرة', 'فك وتركيب أرجل بلاستيك - مقاس 35 × 50 سم', None, None, None),
    (42, 'باسكت راتان بشاشية خشب الجمال', 'مقاس 25×30 سم - متعدد الاستخدام', None, None, None),
    (43, 'ترولي بلاستيك 5 دور', 'مقاس 30×44×105 سم - ألوان', None, None, None),
    (44, 'ترولي راتان 3 دور', 'مربع بشاشية خشب - مقاس 26×32×75 سم', None, None, None),
    (45, 'سلة قمامة بالدواسة golden falcon', '30 لتر - اليجانس', 30000, None, 6.67),
]


def build():
    out = []
    for (page, name, size, sval, pc, up) in ROWS:
        row = OrderedDict()
        row['id'] = 'raneen-egp200-p%02d' % page
        row['store'] = STORE
        row['name'] = name
        row['price'] = PRICE
        row['oldPrice'] = None
        row['startDate'] = START
        row['endDate'] = END
        row['dateText'] = DATE_TEXT
        row['endType'] = 'date'
        row['category'] = CAT
        row['image'] = ''
        row['size'] = size
        row['sizeValue'] = None if sval is None else float(sval)
        row['sizeUnit'] = None if sval is None else 'ml'
        row['unitBasis'] = None if sval is None else 'لتر'
        row['unitType'] = None if sval is None else 'حجم'
        row['unitPrice'] = up
        row['alsoAt'] = []
        row['srcPage'] = '%s/p%02d' % (SRC, page)
        row['pageNo'] = page
        row['flyerFile'] = '%s/p%02d.jpg' % (DIR, page)
        row['srcBox'] = list(BOX)
        row['srcWeb'] = WEB
        row['packCount'] = pc
        out.append(row)
    return out


if __name__ == '__main__':
    rows = build()
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
        off_path = os.path.join(HERE, 'offers.json')
        offers = json.load(open(off_path, encoding='utf-8'))
        before = len(offers)
        offers = [o for o in offers if not str(o.get('id', '')).startswith('raneen-egp200-')]
        offers.extend(rows)
        with open(off_path, 'w', encoding='utf-8') as f:
            f.write(json.dumps(offers, ensure_ascii=False, separators=(',', ':')))
        idx_path = os.path.join(HERE, 'magazines/index.json')
        idx = json.load(open(idx_path, encoding='utf-8'))
        assert KEY in idx, 'catalogue must be registered in magazines/index.json first'
        print('applied rows %d | offers %d -> %d | index title %r'
              % (len(rows), before, len(offers), idx[KEY].get('title')), file=sys.stderr)
    else:
        print('rows %d' % len(rows), file=sys.stderr)
