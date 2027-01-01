#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""كارفور — عروض عيد ميلاد كارفور ٢٤ سنة / Fresh Food (١→٣ يناير ٢٠٢٧): ١٠ صفحات.

Layout: صفحات زرقاء على خلفية خضرا. كل كارت فيه شيب مقاس أبيض فوق شمال،
شارة «N% Discount» حمرا فوق يمين، صورة المنتج، وتحت السعر القديم مشطوب في
مستطيل أحمر فوق سعر البيع في مستطيل أصفر، والاسم العربي + الإنجليزي يمين السعر.
"""
import json, os, sys, importlib.util
from collections import OrderedDict

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location('nk', os.path.join(HERE, 'tools', 'normalize-keys.py'))
nk = importlib.util.module_from_spec(spec)
spec.loader.exec_module(nk)

SLUG = 'anniversary-fresh-food-offers'
DIR = 'magazines/carrefour/' + SLUG
KEY = 'carrefour/' + SLUG
URL = 'https://www.wowdeals.me/eg/carrefour/catalogs/anniversary-fresh-food-offers'
START = '2027-01-01'
END = '2027-01-03'
DATE_TEXT = 'من ١ إلى ٣ يناير ٢٠٢٧ أو حتى نفاد الكمية (عروض عيد ميلاد كارفور ٢٤ سنة)'
STORE = 'كارفور'

MEAT = 'لحوم ودواجن وأسماك'
FISH = 'أسماك'
PROD = 'خضار وفاكهة'
DAIRY = 'ألبان وأجبان'
BAKERY = 'مخبوزات'
FROZEN = 'مجمدات'
GROCERY = 'بقالة'
DELI = 'لحوم باردة'

# ---- ص١ (الغلاف): ٤ كروت في الشريط الأزرق تحت
P01 = [[5.0, 48.2, 43.8, 18.0], [51.6, 48.2, 43.8, 18.0],
       [5.0, 67.5, 43.8, 21.6], [51.6, 67.5, 43.8, 21.6]]


def grid3(ys, hs, x=(2.0, 33.5, 65.0), w=(30.5, 31.0, 33.0)):
    out = []
    for y, h in zip(ys, hs):
        for i in range(3):
            out.append([x[i], y, w[i], h])
    return out


# ---- ص٢: أسماك وجمبري، ٣×٤
P02 = grid3((7.8, 29.4, 52.2, 73.7), (19.5, 22.5, 21.0, 20.0))

# ---- ص٣: فراولة وكريزيات، كارت عريض فوق + ٢×٣
P03 = [[2.0, 7.0, 96.0, 22.0],
       [2.0, 30.0, 46.0, 21.5], [49.0, 30.0, 49.0, 21.5],
       [2.0, 53.0, 46.0, 20.0], [49.0, 53.0, 49.0, 20.0],
       [2.0, 73.5, 46.0, 20.5], [49.0, 73.5, 49.0, 20.5]]

# ---- ص٤: خضار، عمودين + كارت بطاطس طويل
P04 = [[2.0, 7.0, 46.0, 22.0], [49.0, 7.0, 49.0, 22.0],
       [2.0, 29.5, 46.0, 22.0], [49.0, 29.5, 49.0, 22.0],
       [2.0, 52.0, 46.0, 20.5], [49.0, 52.0, 49.0, 42.5],
       [2.0, 73.0, 46.0, 21.5]]

# ---- ص٥: لحوم باردة (فودينا / فريش فارم / ماي ميت / كوكي / دايم)
P05 = [[4.4, 15.3, 25.0, 16.5], [29.4, 15.3, 22.0, 16.5],
       [4.4, 37.6, 25.0, 14.0], [29.4, 37.6, 22.0, 14.0],
       [53.8, 19.6, 17.2, 16.7], [74.4, 19.6, 23.3, 16.7],
       [53.8, 36.6, 17.2, 15.0], [74.4, 36.6, 23.3, 15.0],
       [4.4, 51.8, 46.6, 39.2],
       [53.8, 69.0, 23.9, 9.5], [77.7, 69.0, 21.7, 9.5],
       [53.8, 86.3, 23.9, 9.0], [77.7, 86.3, 21.7, 9.0]]

# ---- ص٦: ألبان (٢×٢ كروت طويلة)
P06 = [[2.0, 7.0, 46.0, 41.5], [49.0, 7.0, 49.0, 41.5],
       [2.0, 50.0, 46.0, 43.5], [49.0, 50.0, 49.0, 43.5]]

# ---- ص٧: مخبوزات وتورتات
P07 = [[2.0, 7.0, 46.0, 41.0], [49.0, 7.0, 49.0, 41.0],
       [2.0, 48.2, 96.0, 19.5], [2.0, 68.0, 96.0, 25.6]]

# ---- ص٨: لحوم بلدي، ٣×٤
P08 = grid3((7.0, 29.5, 52.0, 73.5), (22.0, 22.0, 21.0, 20.5))

# ---- ص٩: رومي وبط ودجاج (٢×٣)
P09 = [[2.0, 7.0, 46.0, 28.5], [49.0, 7.0, 49.0, 28.5],
       [2.0, 36.5, 46.0, 28.5], [49.0, 36.5, 49.0, 28.5],
       [2.0, 66.5, 46.0, 27.5], [49.0, 66.5, 49.0, 27.5]]

# ---- ص١٠: شهد دواجن (٢×٣)
P10 = [[2.0, 7.0, 46.0, 29.0], [49.0, 7.0, 49.0, 29.0],
       [2.0, 36.5, 46.0, 29.0], [49.0, 36.5, 49.0, 29.0],
       [2.0, 66.5, 46.0, 27.5], [49.0, 66.5, 49.0, 27.5]]

# name, printed, price, old, badge, page, box, category, size, sizeValue,
# sizeUnit, packCount, sizeNote
ROWS = [
    # ---- ص١ (الغلاف)
    ('جبنة رومي بطارخ ٢٥٠ جم', 'Romy Batarekh Cheese', 74.99, 92.99, 19, 1, P01[0], DAIRY, '٢٥٠ جم', 250, 'g', None, None),
    ('أرز بسمتي ١ كجم', 'Basmati Rice', 64.99, 75.99, 14, 1, P01[1], GROCERY, '١ كجم', 1000, 'g', None, None),
    ('جمبري مجمد مقشر ١ كجم', 'Frz Peeled Shrimp Size 80/120 1Kg', 589.99, 854.99, 30, 1, P01[2], FISH, '١ كجم', 1000, 'g', None, 'مقاس ٨٠/١٢٠ حبة/كجم'),
    ('مكعبات بقري بلدي ١ كجم', 'Balady Beef Cubes', 408.99, 509.99, 19, 1, P01[3], MEAT, '١ كجم', 1000, 'g', None, None),
    # ---- ص٢
    ('سمك لوت ١ كجم', 'Medium Lott', 319.99, 399.99, 20, 2, P02[0], FISH, '١ كجم', 1000, 'g', None, None),
    ('سمك بوري كبير ١ كجم', 'Big Mullet', 219.99, 249.99, 12, 2, P02[1], FISH, '١ كجم', 1000, 'g', None, None),
    ('بلطي وسط ١ كجم', 'Medium Tilapia', 84.99, 99.99, 15, 2, P02[2], FISH, '١ كجم', 1000, 'g', None, None),
    ('رنجة سوير جامبو ١ كجم', 'Herring Super Jumbo', 184.99, 209.99, 11, 2, P02[3], FISH, '١ كجم', 1000, 'g', None, None),
    ('سمك فيليه أبيض محمد ١ كجم', 'Frz White Fish Fillet 1Kg', 174.99, 219.99, 20, 2, P02[4], FISH, '١ كجم', 1000, 'g', None, None),
    ('كابوريا ستيك ٢٥٠ جم', 'Frz Crab Steak 250G', 49.99, 79.99, 37, 2, P02[5], FISH, '٢٥٠ جم', 250, 'g', None, None),
    ('جمبري جامبو كامل ٥٠٠ جم', 'Jumbo Whole Shrimp (10-20 Pcs/Kg)', 449.99, 509.99, 11, 2, P02[6], FISH, '٥٠٠ جم', 500, 'g', None, 'مقاس ١٠-٢٠ حبة/كجم'),
    ('جمبري جامبو كامل ٥٠٠ جم', 'Jumbo Whole Shrimp (20-30 Pcs/Kg)', 299.99, 399.99, 25, 2, P02[7], FISH, '٥٠٠ جم', 500, 'g', None, 'مقاس ٢٠-٣٠ حبة/كجم'),
    ('جمبري صغير كامل ٥٠٠ جم', 'Small Whole Shrimp (50-60 Pcs/Kg)', 234.99, 299.99, 21, 2, P02[8], FISH, '٥٠٠ جم', 500, 'g', None, 'مقاس ٥٠-٦٠ حبة/كجم'),
    ('جمبري مجمد مقشر ١ كجم', 'Frz Peeled Shrimp Size 16/20 1Kg', 949.99, 1199.99, 20, 2, P02[9], FISH, '١ كجم', 1000, 'g', None, 'مقاس ١٦/٢٠ حبة/كجم'),
    ('جمبري مجمد مقشر ١ كجم', 'Frz Peeled Shrimp Size 20/40 1Kg', 849.99, 1049.99, 19, 2, P02[10], FISH, '١ كجم', 1000, 'g', None, 'مقاس ٢٠/٤٠ حبة/كجم'),
    ('شرائح سلمون ٥٠٠ جم', 'Salmon Steak', 399.99, 499.99, 20, 2, P02[11], FISH, '٥٠٠ جم', 500, 'g', None, None),
    # ---- ص٣
    ('فراولة ١ كجم', 'Strawberry', 39.99, 59.99, 33, 3, P03[0], PROD, '١ كجم', 1000, 'g', None, None),
    ('بيكو فراولة بابت ٣٠٠ جم', 'Pico Strawberry 300Gm', 56.99, 93.99, 39, 3, P03[1], PROD, '٣٠٠ جم', 300, 'g', None, 'الكارت بيطبع كمان: فراولة ٢٥٠ جم متاحة بخصم ٢٤٪'),
    ('فراولة ٧٥٠ جم', 'Strawberry Pack 750Gm', 66.99, 75.99, 11, 3, P03[2], PROD, '٧٥٠ جم', 750, 'g', None, None),
    ('ليتشي ٢٥٠ جم', 'Lýchee', 44.99, 95.99, 53, 3, P03[3], PROD, '٢٥٠ جم', 250, 'g', None, None),
    ('توت راسبيري بريميوم ١٢٥ جم', 'Raspberry Premium 125Gm', 99.99, 145.99, 31, 3, P03[4], PROD, '١٢٥ جم', 125, 'g', None, None),
    ('تفاح أحمر ١ كجم', 'Apple Red (Small)', 79.99, 94.99, 15, 3, P03[5], PROD, '١ كجم', 1000, 'g', None, None),
    ('تفاح سكري ١ كجم', 'Apple Royal Gala', 84.99, 123.99, 31, 3, P03[6], PROD, '١ كجم', 1000, 'g', None, None),
    # ---- ص٤
    ('جزر ١ كجم', 'Carrots', 19.99, 31.99, 37, 4, P04[0], PROD, '١ كجم', 1000, 'g', None, None),
    ('جريب فروت أحمر ١ كجم', 'Grapefruit Pink', 19.99, 35.99, 44, 4, P04[1], PROD, '١ كجم', 1000, 'g', None, None),
    ('افوكادو ١ كجم', 'Avocado', 154.99, 175.99, 11, 4, P04[2], PROD, '١ كجم', 1000, 'g', None, None),
    ('شمام أصفر ١ كجم', 'Yellow Melon', 39.99, 48.99, 18, 4, P04[3], PROD, '١ كجم', 1000, 'g', None, None),
    ('بصل أخضر ١٢٥ جم', 'Spring Onion 125 Gm', 4.99, 7.99, 37, 4, P04[4], PROD, '١٢٥ جم', 125, 'g', None, 'الكارت بيطبع كمان: بصل أخضر جامبو متاح بخصم ٤٪'),
    ('بطاطس للطهي ١ كجم', 'Potato For Cooking', 19.99, 29.99, 33, 4, P04[5], PROD, '١ كجم', 1000, 'g', None, 'الكارت بيطبع كمان: بطاطس للتحمير متاحة بخصم ٢٦٪'),
    ('كزبرة/شبت/بقدونس/جرجير ٥٠ جم', 'Coriander/Dill/Parsley/Watercress 50Gr', 2.99, 4.99, 40, 4, P04[6], PROD, '٥٠ جم', 50, 'g', None, 'الكارت بيطبع «OR» — أي واحد من الأربعة'),
]

_p05 = [
    (1, 'لانشون بيف بقطع اللحم/البسطرمة ٢٥٠ جم', 'Foodina Beef Luncheon W/ Pastrami Pieces', 71.99, 82.99, 13, DELI, 250),
    (2, 'لانشون بيف/فراخ سادة/زيتون/فلفل أسود ٢٥٠ جم', 'Beef Luncheon Plain/Olive/Black Pepper', 62.99, 74.99, 16, DELI, 250),
    (3, 'بسطرمة فاكيوم ٢٥٠ جم', 'Foodina Vacuum Pastrami', 221.99, 249.99, 11, DELI, 250),
    (4, 'فودينا لانشون تركي/فراخ مدخن ٢٥٠ جم', 'Foodina Smoked Turkey / Chicken Breast', 105.99, 199.99, 47, DELI, 250),
    (5, 'دجاج/رومي/لحم جمبري مدخن ٢٥٠ جم', 'Smoked Turkey/ Chicken/ Shrimp', 106.99, 129.99, 17, DELI, 250),
    (6, 'لانشون دجاج/بقري سادة/زيتون/فلفل أسود ٢٥٠ جم', 'Beef/Chicken Luncheon Plain/ Olives/ Pepper', 73.99, 86.99, 14, DELI, 250),
    (7, 'صدور رومي/دجاج مدخن/لحم بقري مدخن ٢٥٠ جم', 'Smoked Beef/ Turkey/ Chicken Breast', 82.99, 99.99, 17, DELI, 250),
    (8, 'ماميت لانشون بيف/دجاج سادة/زيتون ٢٥٠ جم', 'Luncheon Beef/Chicken Plain/ Olive', 49.99, 59.99, 16, DELI, 250),
    (9, 'لانشون بقري سادة/بالفلفل/بالزيتون ٢٥٠ جم', 'Beef Luncheon Plain/Black Pepper/Olive', 54.99, 64.99, 15, DELI, 250),
    (10, 'دايم لانشون بقري سادة/زيتون/فلفل ٢٥٠ جم', 'Dalm Luncheon Beef Plain/ Olive/ Pepper', 54.99, 69.99, 21, DELI, 250),
    (11, 'دايم قشطة دجاج ٢٥٠ جم', 'Dalm Cooked Chicken', 79.99, 99.99, 20, DELI, 250),
    (12, 'بسطرمة فاكيوم بدون توم ٢٥٠ جم', 'Vacuum Pastrami Without Garlic', 209.99, 249.99, 16, DELI, 250),
    (13, 'دايم لحم رومي مدخن ٢٥٠ جم', 'Dalm Smoked Turkey', 79.99, 102.99, 22, DELI, 250),
]
for (idx, nm, en, pr, old, badge, cat, sv) in _p05:
    ROWS.append((nm, en, pr, old, badge, 5, P05[idx - 1], cat, '٢٥٠ جم', sv, 'g', None, None))

_p06 = [
    (1, 'جبنة قريش ٢٥٠ جم', 'Karish Cheese', 29.99, 37.99, 21, DAIRY, 250, None),
    (2, 'جبنة فيتا - اسطنبولي - براميلي - دوبل كريم ٢٥٠ جم', 'Cheese Feta - Istanbuly - Bramily - Dobel Cream', 32.99, 38.99, 15, DAIRY, 250, None),
    (3, 'زبدة طبيعي بولندي ملكوفيتا ٢٥٠ جم', 'Polish Pure Butter Mlekovita/Kg', 94.99, 125.99, 24, DAIRY, None, 'الكارت بيطبع «/ Kg» جنب الاسم مع شيب ٢٥٠ جم — سيبت سعر الوحدة فاضي'),
    (4, 'جبنة قلمنك مستورد ملكوفيتا ٢٥٠ جم', 'Mlekovita Edam Cheese', 84.99, 128.99, 34, DAIRY, 250, None),
]
for (idx, nm, en, pr, old, badge, cat, sv, note) in _p06:
    ROWS.append((nm, en, pr, old, badge, 6, P06[idx - 1], cat, '٢٥٠ جم', sv, 'g', None, note))

_p07 = [
    (1, 'خبز كايزر سادة ٥ قطع', 'Kayser Plain X5', 19.99, 24.99, 20, '٥ قطع', 5, 5),
    (2, 'باجيت ميني ٥ قطع', 'Baguette Mini X5', 19.99, 24.99, 20, '٥ قطع', 5, 5),
    (3, 'تورتة بلاك فورست صغيرة شوكولاتة/فاكهة', 'Black Forest Small Tart Chocolate/ Fruits', 124.99, 149.99, 16, '١ قطعة', 1, 1),
    (4, 'تورتة سويسرول', 'Swiss Roll Cake', 224.99, 249.99, 10, '١ قطعة', 1, 1),
]
for (idx, nm, en, pr, old, badge, sz, sv, pack) in _p07:
    ROWS.append((nm, en, pr, old, badge, 7, P07[idx - 1], BAKERY, sz, sv, 'pcs', pack, None))

_p08 = [
    (1, 'روستو بقري بلدي ١ كجم', 'Balady Beef Roast', 549.99, 679.99, 19, MEAT, '١ كجم', 1000, None),
    (2, 'كتف ضاني ١ كجم', 'Balady Lamb Shoulder', 529.99, 599.99, 11, MEAT, '١ كجم', 1000, None),
    (3, 'رقبة ضاني ١ كجم', 'Balady Lamb Neck', 519.99, 584.99, 11, MEAT, '١ كجم', 1000, None),
    (4, 'ريب اي او انتركوته بقري بلدي ١ كجم', 'Balady Beef Ribeye Or Entrecote', 529.99, 599.99, 11, MEAT, '١ كجم', 1000, None),
    (5, 'رقبة او سن بقري بلدي ١ كجم', 'Balady Beef Neck Or Chuck', 479.99, 579.99, 17, MEAT, '١ كجم', 1000, None),
    (6, 'برجر او كفتة او سجق بقري بلدي ١ كجم', 'Balady Beef Burger, Kofta, Sausage', 399.99, 479.99, 16, MEAT, '١ كجم', 1000, None),
    (7, 'وست فخذة بقري بلدي ١ كجم', 'Balady Beef Topside', 519.99, 599.99, 13, MEAT, '١ كجم', 1000, None),
    (8, 'مفروم بقري بلدي ١ كجم', 'Balady Beef Mince', 398.99, 489.99, 18, MEAT, '١ كجم', 1000, None),
    (9, 'كبدة مجمدة شرائح ٨٥٠ جم', 'Sliced Liver', 259.99, 299.99, 13, FROZEN, '٨٥٠ جم', 850, None),
    (10, 'مفروم مجمد ٨٥٠ جم', 'Minced Beef', 319.99, 374.99, 14, FROZEN, '٨٥٠ جم', 850, None),
    (11, 'هيلثست سجق ٨٥٠ جم', 'Healthiest Sausage', 289.99, 344.99, 15, FROZEN, '٨٥٠ جم', 850, None),
    (12, 'كفتة ضاني او كفتة بقري ٨٥٠ جم', 'Beef Kofta or Lamb Kofta', 274.99, 340.99, 19, FROZEN, '٨٥٠ جم', 850, None),
]
for (idx, nm, en, pr, old, badge, cat, sz, sv, note) in _p08:
    ROWS.append((nm, en, pr, old, badge, 8, P08[idx - 1], cat, sz, sv, 'g', None, note))

_p09 = [
    (1, 'رومي كامل ١ كجم', 'Whole Turkey', 259.99, 299.99, 13, MEAT, '١ كجم', 1000, 'g', None, None),
    (2, 'أوراك رومي ١ كجم', 'Turkey Legs', 169.99, 199.99, 15, MEAT, '١ كجم', 1000, 'g', None, None),
    (3, 'رقبة ديك رومي ١ كجم', 'Turkey Neck', 89.99, 104.99, 14, MEAT, '١ كجم', 1000, 'g', None, None),
    (4, 'بط قريش ١ كجم', 'Fresh Duck', 124.99, 149.99, 16, MEAT, '١ كجم', 1000, 'g', None, None),
    (5, 'تشيكن فريش فيليه ١ كجم', 'Chicken Fresh Fillet 1Kg', 299.99, 339.99, 11, MEAT, '١ كجم', 1000, 'g', None, None),
    (6, 'تشيكن فريش شيش ١ كجم', 'Chicken Fresh Shish 1Kg', 284.99, 324.99, 12, MEAT, '١ كجم', 1000, 'g', None, None),
]
for (idx, nm, en, pr, old, badge, cat, sz, sv, su, pack, note) in _p09:
    ROWS.append((nm, en, pr, old, badge, 9, P09[idx - 1], cat, sz, sv, su, pack, note))

_p10 = [
    (1, 'شهد دجاجة كاملة ١٦٠٠-١٧٠٠ جم', 'Fresh Whole Chicken 1600-1700 G', 299.99, 399.99, 25, MEAT, '١٦٠٠-١٧٠٠ جم', 1600, 'g', None, 'المقاس مطبوع كمدى؛ sizeValue على الحد الأدنى'),
    (2, 'دجاجتين ٨٠٠-٨٥٠ جم', 'Fresh Whole Chicken (800-850) X 2', 294.99, 359.99, 18, MEAT, '٨٠٠-٨٥٠ جم × ٢', 1600, 'g', 2, 'دجاجتين في العبوة، كل واحدة ٨٠٠-٨٥٠ جم'),
    (3, 'شهد دجاجة كاملة ١٠٠٠-١١٠٠ جم', 'Shahd Whole Chicken 1000-1100 G', 194.99, 264.99, 26, MEAT, '١٠٠٠-١١٠٠ جم', 1000, 'g', None, 'المقاس مطبوع كمدى؛ sizeValue على الحد الأدنى'),
    (4, 'شهد أوراك دجاج ٨٠٠ جم', 'Shahd Chicken Legs 800G', 99.99, 144.99, 31, MEAT, '٨٠٠ جم', 800, 'g', None, None),
    (5, 'وجبة دجاج ٤ قطع ٦٠٠-٦٥٠ جم', 'Fresh Meal Chicken 4 Pcs', 109.99, 144.99, 24, MEAT, '٤ قطع (٦٠٠-٦٥٠ جم)', 600, 'g', 4, '٤ قطع، الوزن المطبوع للعبوة ٦٠٠-٦٥٠ جم'),
    (6, 'شهد كبد وقوانص ٥٠٠ جم', 'Shahd Liver & Gizzard 500G', 49.99, 66.99, 25, MEAT, '٥٠٠ جم', 500, 'g', None, None),
]
for (idx, nm, en, pr, old, badge, cat, sz, sv, su, pack, note) in _p10:
    ROWS.append((nm, en, pr, old, badge, 10, P10[idx - 1], cat, sz, sv, su, pack, note))


def build():
    out = []
    seen = {}
    for (name, printed, price, old, badge, page, box, cat, size, sval,
         sunit, pack, sizenote) in ROWS:
        seen[page] = seen.get(page, 0) + 1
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
        row['alsoAt'] = []
        row['srcPage'] = '%s/p%02d' % (DIR, page)
        row['flyerFile'] = '%s/p%02d.jpg' % (DIR, page)
        row['srcBox'] = list(box)
        row['pageNo'] = page
        row['srcWeb'] = URL
        row['id'] = 'carrefour-anniv-ff-p%02d-%02d' % (page, seen[page])
        row['flyer'] = 'carrefour-' + SLUG
        row['namePrinted'] = printed
        row['printedDiscount'] = badge
        row['packCount'] = pack
        row['sizeValue'] = sval
        row['sizeUnit'] = sunit
        row['unitBasis'] = 'كجم' if sunit == 'g' else None
        row['unitType'] = 'وزن' if sunit == 'g' else None
        row['unitPrice'] = (round(price / sval * 1000.0, 2) if sval and sunit == 'g' else None)
        row['discountCalc'] = round((old - price) * 100.0 / old, 1)
        if sizenote:
            row['sizeNote'] = sizenote
        row['availabilityNote'] = 'حتى نفاد الكمية'
        row['productKey'] = nk.key_for(row)
        out.append(row)
    return out


if __name__ == '__main__':
    rows = build()
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
        off_path = os.path.join(HERE, 'offers.json')
        offers = json.load(open(off_path, encoding='utf-8'))
        offers = [o for o in offers if not str(o.get('id', '')).startswith('carrefour-anniv-ff-')]
        offers.extend(rows)
        with open(off_path, 'w', encoding='utf-8') as f:
            f.write(json.dumps(offers, ensure_ascii=False, separators=(',', ':')))
        print('applied rows %d, total offers %d' % (len(rows), len(offers)), file=sys.stderr)
    else:
        for r in rows:
            print(r['id'], r['name'], r['price'], '/', r['oldPrice'], '|', r['size'], '|', r['printedDiscount'], r['discountCalc'])
        print('rows %d' % len(rows), file=sys.stderr)
