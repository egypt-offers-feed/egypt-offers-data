#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""أولاد رجب — عروض رأس السنة Weekend (فروع مختارة) — ٣١ ديسمبر ٢٠٢٦ ← ٢ يناير ٢٠٢٧ — ١٢ صفحة."""
import json, os, sys
from collections import OrderedDict
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'أولاد رجب'
SLUG = 'awlad-ragab/new-year-weekend-offers-selected-branches'
DIR = 'magazines/' + SLUG
URL = 'https://www.wowdeals.me/eg/awlad-ragab/catalogs/new-year-weekend-offers-selected-branches'
START, END = '2026-12-31', '2027-01-02'
DATE_TEXT = '٣١ ديسمبر ٢٠٢٦ — ٢ يناير ٢٠٢٧'
DAIRY = 'ألبان وأجبان'; MEAT = 'لحوم ودواجن وأسماك'; GROC = 'بقالة'; CLEAN = 'منظفات'
CARE = 'العناية الشخصية'; SWEET = 'سكر وحلويات'; CAN = 'معلبات وعطارة'; DRINK = 'مشروبات'
Y = 27.5; H = 61.0
TWO = [8.5, 52.5]; W2 = 38.0
THREE = [10.0, 38.5, 66.5]; W3 = 25.5
TWO_COL_PAGES = {1, 4, 5, 6, 8, 9, 10, 11, 12}
# (page, idx): (name_ar, name_en, price, old, category, size, pack)
P = {
 (1,1): ('جبنة براميلي طبيعي سادة / فلفل', 'Baramili Cheese Plain / Pepper', 42.99, None, DAIRY, '٤٥٠ جم', None),
 (1,2): ('الأحفاد حلاوة سادة', 'El Ahfad Halawa Plain', 22.99, None, SWEET, '٤٥٠ جم', None),
 (2,1): ('المراعي لانشون بقري / لانشون دجاج', 'Almarai Beef Luncheon / Chicken Luncheon', 52.99, None, MEAT, '٤٥٠ جم', None),
 (2,2): ('الطحان جبنة رومي', 'El Tahan Roumy Cheese', 98.99, None, DAIRY, '٤٥٠ جم', None),
 (2,3): ('أورجانكس جبنة فلمنك طبيعي', 'Organics Gouda Cheese Natural', 126.99, None, DAIRY, '٤٥٠ جم', None),
 (3,1): ('سمك بلطي وسط ٣/٤', 'Tilapia Fish Medium 3/4', 84.95, None, MEAT, '٣/٤ كيلو', None),
 (3,2): ('جمبري بالقشر ٣٠-٤٠', 'Shrimp with Shell 30-40', 449.95, None, MEAT, 'كيلو', None),
 (3,3): ('سمك فيليه بلطي', 'Tilapia Fish Fillet', 229.95, None, MEAT, 'كيلو', None),
 (4,1): ('كباب حلة مستورد', 'Imported Kofta Casserole', 309.99, None, MEAT, 'كيلو', None),
 (4,2): ('كبدة بقري مستوردة', 'Imported Beef Liver', 184.95, None, MEAT, 'كيلو', None),
 (5,1): ('كباب حلة كندوز بلدي صافي', 'Local Kandooz Casserole Kebab', 499.99, None, MEAT, 'كيلو', None),
 (5,2): ('مكعبات لحم مستورد بالدسم', 'Imported Beef Cubes with Fat', 284.99, None, MEAT, 'كيلو', None),
 (6,1): ('مفروم مستورد', 'Imported Minced Meat', 289.99, None, MEAT, 'كيلو', None),
 (6,2): ('لحم خضار بلدي', 'Local Vegetable Meat', 399.99, None, MEAT, 'كيلو', None),
 (7,1): ('زيتا دقيق فاخر', 'Zeta Fine Flour', 24.95, None, GROC, 'كيلو', None),
 (7,2): ('أهل الدار سكر أبيض', 'Ahl Al Dar White Sugar', 29.95, None, GROC, '١ كجم', None),
 (7,3): ('أهل الدار أرز فاخر', 'Ahl Al Dar Excellent Rice', 25.95, None, GROC, 'كيلو', None),
 (8,1): ('صن رايز تونة مفتتة ساتار / حار', 'Sunrise Tuna Shredded', 28.95, None, CAN, '٨٠ جم', None),
 (8,2): ('صن رايز تونة قطع', 'Sunrise Tuna Chunks', 44.99, None, CAN, '٨٠ جم', None),
 (9,1): ('جهينة حليب كامل / نصف / خالي الدسم', 'Juhayna Milk Full / Half / Skimmed', 49.95, None, DAIRY, '١ لتر', None),
 (9,2): ('ليبتون شاي أفتلة شكل جديد', 'Lipton Yellow Label Tea', 109.95, None, DRINK, '', None),
 (10,1): ('سنسوداين معجون أسنان فلورايد / أحمر', 'Sensodyne Toothpaste Fluoride', 52.95, None, CARE, '٥٠ مل', None),
 (10,2): ('فاست سائل أطباق ليمون أصفر / أخضر', 'Fast Dish Liquid Lemon', 99.95, None, CLEAN, '٤ لتر', None),
 (11,1): ('برسيل مسحوق أتوماتيك', 'Persil Automatic Powder', 194.95, None, CLEAN, '٢.٥ كجم', None),
 (11,2): ('فومو مسحوق أتوماتيك', 'Fomo Automatic Powder', 54.95, None, CLEAN, 'كيلو', None),
 (12,1): ('اكتيف مزيل دهون', 'Active Degreaser', 48.95, None, CLEAN, '٥٠٠ مل', None),
 (12,2): ('تايد جل ملابس', 'Tide Liquid Detergent', 199.95, None, CLEAN, '٢.٥ لتر', None),
}
def box(page, idx):
    xs, w = (TWO, W2) if page in TWO_COL_PAGES else (THREE, W3)
    return [xs[idx-1], Y, w, H]
def build():
    out = []
    for (page, idx) in sorted(P):
        name, name_en, price, old, cat, size, pack = P[(page, idx)]
        r = OrderedDict()
        r['store'] = STORE; r['name'] = name
        r['price'] = float(price); r['oldPrice'] = float(old) if old else None
        r['startDate'] = START; r['endDate'] = END; r['dateText'] = DATE_TEXT
        r['endType'] = 'date'; r['category'] = cat; r['image'] = ''
        r['size'] = size; r['alsoAt'] = []
        r['srcPage'] = '%s/p%02d' % (DIR, page); r['flyerFile'] = '%s/p%02d.jpg' % (DIR, page)
        r['srcBox'] = box(page, idx); r['pageNo'] = page; r['srcWeb'] = URL
        r['id'] = 'arwk-p%02d-%02d' % (page, idx); r['flyer'] = 'awlad-ragab-newyear-weekend'
        r['namePrinted'] = name_en
        r['printedDiscount'] = None
        r['packCount'] = pack; r['unitPrice'] = None; r['discountCalc'] = None
        if size == '١ كجم':
            r['unitPrice'] = round(float(price), 2); r['unitBasis'] = 'كجم'; r['unitType'] = 'وزن'; r['sizeUnit'] = 'kg'; r['sizeValue'] = 1.0
        elif size == '١ لتر':
            r['unitPrice'] = round(float(price), 2); r['unitBasis'] = 'لتر'; r['unitType'] = 'حجم'; r['sizeUnit'] = 'l'; r['sizeValue'] = 1.0
        out.append(r)
    return out
if __name__ == '__main__':
    rows = build()
    if '--apply' in sys.argv:
        p = os.path.join(HERE, 'offers.json'); data = json.load(open(p, encoding='utf-8'))
        data = [o for o in data if not str(o.get('id','')).startswith('arwk-')] + rows
        open(p, 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied', len(rows), 'total', len(data))
    else:
        print('rows', len(rows))
