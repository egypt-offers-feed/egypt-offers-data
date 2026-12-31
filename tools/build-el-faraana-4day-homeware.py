#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""الفراعنة سنتر — 4 Day Homeware Deals (٣١ ديسمبر ٢٠٢٦ ← ٣ يناير ٢٠٢٧) — ٩٧ صفحة، كارت واحد لكل صفحة."""
import json, os, sys
from collections import OrderedDict
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'الفراعنة سنتر'
SLUG = 'el-faraana-center/4-day-homeware-deals'
DIR = 'magazines/' + SLUG
URL = 'https://www.wowdeals.me/eg/el-faraana-center/catalogs/4-day-homeware-deals'
START, END = '2026-12-31', '2027-01-03'
DATE_TEXT = '٣١ ديسمبر ٢٠٢٦ — ٣ يناير ٢٠٢٧'
F = [2.0, 11.0, 96.0, 84.0]
CLEAN = 'منظفات'; HOME = 'منزل وأجهزة'; CARE = 'العناية الشخصية'
TIS = 'مناديل وورقيات'; ELEC = 'إلكترونيات'; KIDS = 'حاجات الأطفال'
# page: (name, price, old, pack, category)
P = {
 2: ('جوانتي شفاف ١٠٠ قطعه', 9.99, 18, 100, CLEAN),
 3: ('رول لاصق شفاف ٣ متر', 30, 38, None, HOME),
 4: ('صينية دهبي لوكس', 35, 45, None, HOME),
 5: ('منخل استيل شى ان كبير', 85, 107, None, HOME),
 6: ('اكرة باب سيليكون', 16, 23, None, HOME),
 7: ('كوب زبادي ديزني', 15, 19, None, HOME),
 8: ('برطمان زبادي ديزني', 18, 25, None, HOME),
 9: ('طقم برطمان زبادي ديزني ١٠ قطع', 149, 199, 10, HOME),
 10: ('جوانتي استحمام', 27, 35, None, CARE),
 11: ('كوستر خوص مستورد', 59, 74, None, HOME),
 12: ('قفل امان للاطفال ٢ قطعه', 25, 32, 2, HOME),
 13: ('مصفاية + قمع مستورد لوكس', 39, 49, None, HOME),
 14: ('كورة تواليت 1*6 الوان', 39, 49, 6, CLEAN),
 15: ('علبة ورق صابون الوان', 9.99, 15, None, CLEAN),
 16: ('جوانتي طبي ١٠٠ قطعه', 145, 182, 100, CLEAN),
 17: ('مناديل ازالة الدهون جامبو ٨٠ قطعه', 29, 37, 80, CLEAN),
 18: ('اقراص تواليت كيس ١٠ قطع', 20, 25, 10, CLEAN),
 19: ('منظف الحوض السحرى', 12, 15, None, CLEAN),
 20: ('بونيه فويل ١٠ قطع', 10, 25, 10, CARE),
 21: ('اكياس طعام ١٠٠ قطعه باندا', 9.99, 15, 100, HOME),
 22: ('فرشة تنظيف سمك ٣ قطع', 11.99, 15, 3, HOME),
 23: ('قاعدة كرسي 4x1 سيليكون', 17, 22, 4, HOME),
 24: ('كفر تكييف داخلي وتر بروف', 35, 44, None, HOME),
 25: ('راديو جرامافون بلوتوث + USB + ميموري + AUX', 595, 755, None, ELEC),
 26: ('سكوشي دونات مستورد', 33, 42, None, KIDS),
 27: ('سكوشي كف ملون', 49, 62, None, KIDS),
 28: ('سكوشي كف شفاف', 59, 74, None, KIDS),
 29: ('كيس تواليت نايلون ٤٠ قطعه', 13, 17, 40, HOME),
 30: ('علبة رول اكياس قمامة يتم تثبيتها داخل الباسكت', 7, 15, None, HOME),
 31: ('حامل دش سيليكون', 5, 7, None, HOME),
 32: ('مجفف الخضار وطنيه', 140, 175, None, HOME),
 33: ('فرشه زجاجه سيليكون', 9, 12, None, HOME),
 34: ('مساحه ارضيات', 12, 15, None, HOME),
 35: ('مالى فراغات سيراميك', 34.99, 49, None, HOME),
 36: ('مطبخيه مودرن الوطنيه', 155, 184, None, HOME),
 37: ('سدادة بانيو سيليكون', 9, 12, None, HOME),
 38: ('شمع ازاله واكس ايطالى', 55, 69, None, CARE),
 39: ('علبة مناديل شمع عدد ١٠٠ منديل مقاس ٧*٢٠ سم', 29, 37, 100, TIS),
 40: ('شاليموه زجاج 1x1', 25, 35, None, HOME),
 41: ('مرايا ستيكر ٣٠×٧٠', 35, 44, None, HOME),
 42: ('فازة ديكور للورد وتجميل البيت', 7, 9, None, HOME),
 43: ('فرشه شاور سيليكون', 12, 15, None, CARE),
 44: ('طقم فرشه نينجا ٢×١', 9, 12, 2, HOME),
 45: ('صينيه اكريلك دهبي', 59, 74, None, HOME),
 46: ('حقنة تواليت لوكس', 14.99, 22, None, CLEAN),
 47: ('ودانه خشب', 10, 13, None, CARE),
 48: ('شيش طاووق', 12, 15, None, HOME),
 49: ('بونيه استحمام مستورد', 12, 15, None, CARE),
 50: ('دبل فيس متعدد الاستخدام ٦٠ قطعه', 5, 7, 60, HOME),
}

def build():
    out = []
    for page in sorted(P):
        name, price, old, pack, cat = P[page]
        r = OrderedDict()
        r['store'] = STORE; r['name'] = name
        r['price'] = float(price); r['oldPrice'] = float(old) if old else None
        r['startDate'] = START; r['endDate'] = END; r['dateText'] = DATE_TEXT
        r['endType'] = 'date'; r['category'] = cat; r['image'] = ''
        r['size'] = ''; r['alsoAt'] = []
        r['srcPage'] = '%s/p%02d' % (DIR, page); r['flyerFile'] = '%s/p%02d.jpg' % (DIR, page)
        r['srcBox'] = list(F); r['pageNo'] = page; r['srcWeb'] = URL
        r['id'] = 'ff-hw-p%02d-c1' % page; r['flyer'] = 'el-faraana-center-4-day-homeware-deals'
        calc = round((old - price) * 100.0 / old, 1) if old else None
        r['printedDiscount'] = None
        r['packCount'] = pack; r['unitPrice'] = None; r['discountCalc'] = calc
        out.append(r)
    return out

if __name__ == '__main__':
    rows = build()
    if '--apply' in sys.argv:
        p = os.path.join(HERE, 'offers.json'); data = json.load(open(p, encoding='utf-8'))
        data = [o for o in data if not str(o.get('id', '')).startswith('ff-hw-')] + rows
        open(p, 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied', len(rows), 'total', len(data))
    else:
        print('rows', len(rows))
