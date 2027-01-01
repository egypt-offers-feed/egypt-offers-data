#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""الملاوي ستورز (Mart Ville) — عروض السنة الجديدة — ٣١ ديسمبر ٢٠٢٦ ← ٦ يناير ٢٠٢٧ — ٦١ صفحة.
ص١ غلاف · ص٢ HOT PRICES (٥ أعمدة × ٦ صفوف = ٣٠ صف)."""
import json, os, sys, re
from collections import OrderedDict
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'الملاوي ستورز'
DIR = 'magazines/el-mahlawy-stores/new-year-offers-el-mahlawy-mart-ville'
URL = 'https://www.wowdeals.me/eg/el-mahlawy-stores/catalogs/new-year-offers-el-mahlawy-mart-ville'
START, END = '2026-12-31', '2027-01-06'
DATE_TEXT = '٣١ ديسمبر ٢٠٢٦ — ٦ يناير ٢٠٢٧'
MEAT = 'لحوم ودواجن وأسماك'
FISH = 'أسماك'
PROD = 'خضار وفاكهة'
CHZ = 'ألبان وأجبان'
FRZ = 'مجمدات'
COLD = 'لحوم باردة'
BAK = 'مخبوزات'
GRO = 'بقالة'
CAN = 'معلبات وعطارة'
HOM = 'منزل وأجهزة'

# شبكة الصفحة: ٥ أعمدة × ٦ صفوف
CX = [0.5, 21.9, 40.5, 59.2, 78.5]
CW = [21.4, 18.6, 18.7, 19.3, 21.3]
RY = [15.2, 28.9, 42.5, 56.1, 69.7, 83.3]
RH = [13.9, 13.9, 13.9, 13.9, 13.9, 13.9]


GRID = {
    2: dict(cx=[0.5, 21.9, 40.5, 59.2, 78.5], cw=[21.4, 18.6, 18.7, 19.3, 21.3],
            ry=[15.2, 28.9, 42.5, 56.1, 69.7, 83.3], rh=[13.9] * 6),
    3: dict(cx=[0.5, 21.5, 40.2, 60.4, 79.5], cw=[21.0, 18.7, 20.2, 19.1, 20.2],
            ry=[14.2, 31.5, 48.2, 64.9, 81.6], rh=[17.2, 16.6, 16.6, 16.6, 16.6]),
    4: dict(cx=[0.5, 21.9, 41.7, 60.8, 79.6], cw=[21.3, 19.5, 19.0, 18.7, 20.2],
            ry=[14.2, 32.1, 48.2, 64.9, 81.6], rh=[17.9, 16.1, 16.6, 16.6, 16.6]),
    5: dict(cx=[0.5, 21.4, 40.5, 59.5, 78.6], cw=[20.8, 19.0, 19.0, 19.0, 21.2],
            ry=[15.6, 32.6, 48.9, 65.4, 81.7], rh=[16.8, 16.2, 16.3, 16.2, 16.3]),
}


def bx(page, col, row):
    g = GRID[page]
    return [g['cx'][col - 1], g['ry'][row - 1], g['cw'][col - 1], g['rh'][row - 1]]


# (page, idx) -> dict(name, price, cat, size, box, note?, pack?)
P = {}
_rows = [
    (1, 1, 'الزهار جلاش ٣٥٠ جم فويل', 29.99, FRZ, '٣٥٠ جم', None, None),
    (1, 2, 'كبد و قوانص دجاج فريش الكيلو', 84.99, MEAT, '١ كيلو', None, None),
    (1, 3, 'سمك بلطي كبير الكيلو', 74.99, FISH, '١ كيلو', None, None),
    (1, 4, 'دانون زبادي طبيعي ٨٥ جم ١٢ ق', 77.99, CHZ, '٨٥ جم', None, 12),
    (1, 5, 'مشكل بوليڤي لوكس الكيلو', 39.99, COLD, '١ كيلو', 'عرض مطبوع: ١+٢ هدية', None),
    (2, 1, 'شهرزاد ملوخية ٤٠٠ جم كيس', 34.99, FRZ, '٤٠٠ جم', 'عرض مطبوع: ١+٢ هدية', None),
    (2, 2, 'وراك دجاج فريش الكيلو', 99.99, MEAT, '١ كيلو', None, None),
    (2, 3, 'جمبري قشر ٣٠/٤٠ الكيلو', 459.99, FISH, '١ كيلو', None, None),
    (2, 4, 'المراعي جبنة تتراك ٥٠٠ جم', 44.99, CHZ, '٥٠٠ جم', None, None),
    (2, 5, 'تشيزا جبنة الكيلو (فيتا - اسطنبولي - براميلي)', 104.99, CHZ, '١ كيلو', None, None),
    (3, 1, 'العابد بط مجمد الكيلو', 114.99, FRZ, '١ كيلو', None, None),
    (3, 2, 'وراك رومي مجمد الكيلو', 134.99, FRZ, '١ كيلو', None, None),
    (3, 3, 'بطاطس تحمير الكيلو', 24.99, PROD, '١ كيلو', None, None),
    (3, 4, 'دومتي جودة جبنه طبيعي ٥٠٠ جم ٥ انواع عبوة', 84.99, CHZ, '٥٠٠ جم', None, None),
    (3, 5, 'جبن رومي كافيار الكيلو', 349.99, CHZ, '١ كيلو', None, None),
    (4, 1, 'الوطنية دجاج مجمد الكيلو', 139.99, FRZ, '١ كيلو', None, None),
    (4, 2, 'كبدة بقرى مجمد شرائح الكيلو', 164.99, FRZ, '١ كيلو', None, None),
    (4, 3, 'جوز هند القطعة', 99.99, PROD, '١ قطعة', None, None),
    (4, 4, 'روتانا زبدة طبيعي ٢٠٠ جم', 124.99, CHZ, '٢٠٠ جم', None, None),
    (4, 5, 'شيدر طبيعي مستورد الكيلو', 329.99, CHZ, '١ كيلو', None, None),
    (5, 1, 'ديك رومي مجمد الكيلو', 249.99, FRZ, '١ كيلو', None, None),
    (5, 2, 'لحم مفروم مستورد الكيلو', 214.99, MEAT, '١ كيلو', None, None),
    (5, 3, 'اناناس شجر القطعة', 199.99, PROD, '١ قطعة', None, None),
    (5, 4, 'دومتي جبن مثلث خفيف ٧٠٠ جم علبه', 219.99, CHZ, '٧٠٠ جم', None, None),
    (5, 5, 'دايم لانشون بقري / دجاج الكيلو (سادة - زيتون - بهار)', 184.99, COLD, '١ كيلو', None, None),
    (6, 1, 'بريحة استربس دجاج ١ كجم (بارد - حار)', 184.99, FRZ, '١ كجم', None, None),
    (6, 2, 'كندوز كباب حلة الكيلو', 459.99, MEAT, '١ كيلو', None, None),
    (6, 3, 'تفاح احمر ايطالي الكيلو', 59.99, PROD, '١ كيلو', None, None),
    (6, 4, 'الزهار رقاق مدور ٤٠٠ جم', 39.99, BAK, '٤٠٠ جم', None, None),
    (6, 5, 'المراعي لحم رومي مدخن الكيلو', 329.99, COLD, '١ كيلو', None, None),
]
for (row, col, nm, pr, cat, sz, note, pack) in _rows:
    P[(2, (row - 1) * 5 + col)] = dict(name=nm, price=pr, cat=cat, size=sz, note=note, pack=pack, box=bx(2, col, row))

_p3 = [
    (1, 1, 'غالية ارز بلدي شكارة ١٠ كجم', 234.99, GRO, '١٠ كجم', None, None),
    (1, 2, 'حلو الشام دقيق فاخر ٩٠٠ جم', 22.50, GRO, '٩٠٠ جم', None, None),
    (1, 3, 'درية زيت زيتون ممتاز ٥٠٠ مل', 299.99, GRO, '٥٠٠ مل', 'عرض مطبوع: ١+١ هدية', None),
    (1, 4, 'فينسيا مكرونة انواع ٤٠٠ جم ٤ كيس + بيور فود صلصة ٣٧٥ جم', 79.99, GRO, '٤٠٠ جم', 'عرض مطبوع: ٤ كيس + صلصة ٣٧٥ جم', 4),
    (1, 5, 'درية تونة مفتت ١٤٠ جم عبوة', 99.99, CAN, '١٤٠ جم', 'عرض مطبوع: ١+٣ هدية', None),
    (2, 1, 'عدس أصفر الكيلو', 49.99, GRO, '١ كيلو', None, None),
    (2, 2, 'درية ارز بسمتي طويل الحبة', 69.99, GRO, '', None, None),
    (2, 3, 'سلايت زيت عباد ٢٫١ لتر عبوة', 239.99, GRO, '٢٫١ لتر', None, None),
    (2, 4, 'الرشيدي الميزان صلصة طماطم ٣٠٠ جم برطمان', 69.99, CAN, '٣٠٠ جم', 'عرض مطبوع: ١+٢ عبوة', None),
    (2, 5, 'بوردن لانشون دجاج / لحم ٣٢٠ جم علبة', 99.99, COLD, '٣٢٠ جم', 'عرض مطبوع: ١+٢ عبوة', None),
    (3, 1, 'مزيج أرز بسمتي ذهبي الكيلو', 49.99, GRO, '١ كيلو', None, None),
    (3, 2, 'افندي ارز بسمتي كيلو شكارة', 134.99, GRO, '١ كيلو', None, None),
    (3, 3, 'حلوة زيت قلي فاخر ٤٫٥ لتر', 399.99, GRO, '٤٫٥ لتر', None, None),
    (3, 4, 'الملكة مكرونة انواع ١ كيلو كيس', 34.99, GRO, '١ كيلو', None, None),
    (3, 5, 'رايت / هنية فول سادة ٤٠٠ جم', 44.99, CAN, '٤٠٠ جم', 'عرض مطبوع: ١+٢ عبوة', None),
    (4, 1, 'فاصوليا بلدي / لوبيا فاخرة الكيلو', 64.99, GRO, '١ كيلو', None, None),
    (4, 2, 'لمتاجر عزيز ٥ كجم شكارة', 149.99, GRO, '٥ كجم', None, None),
    (4, 3, 'عافية بلس زيت ذرة ٢٫٢ لتر عبوة', 299.99, GRO, '٢٫٢ لتر', None, None),
    (4, 4, 'مصرية مكرونة ١ كجم كيس', 44.99, GRO, '١ كجم', None, None),
    (4, 5, 'سردينيتو سردين مفيلي ١٢٥ جم علبة', 44.99, CAN, '١٢٥ جم', None, None),
    (5, 1, 'غالية مكرونة فاخر ١٠ كجم', 264.99, GRO, '١٠ كجم', None, None),
    (5, 2, 'كنور مرقة دجاج ١٢ مكعب باكو', 39.99, GRO, '', 'عرض مطبوع: ١+٢ عبوة', 12),
    (5, 3, 'خل بيور فود عبوة', 39.99, GRO, '', 'عرض مطبوع: ١+٢ عبوة · الطبعة: بيور فود خل التر عبوة', None),
    (5, 4, 'هانيز كاتشب دوبياك ٢٨٥ جم شركة', 74.99, GRO, '٢٨٥ جم', None, None),
    (5, 5, 'هانيز مايونيز دوبياك ٢٨٥ جم شركة', 86.99, GRO, '٢٨٥ جم', None, None),
]
for (row, col, nm, pr, cat, sz, note, pack) in _p3:
    P[(3, (row - 1) * 5 + col)] = dict(name=nm, price=pr, cat=cat, size=sz, note=note, pack=pack,
                                       box=bx(3, col, row), pdisc={24: 10, 25: 20}.get((row - 1) * 5 + col),
                                       nounit=((row, col) == (1, 4)))

SWT = 'سكر وحلويات'
DRK = 'مشروبات'
_p4 = [
    # idx, row, col, name, price, cat, size, note, pack, box, pdisc, nounit
    (1, 1, 1, 'ليبتون شاي ناعم ٥٠٠ جم باكو', 94.99, GRO, '٥٠٠ جم', None, None, None, None, False),
    (2, 1, 2, 'لينتا حليب كامل ٤٥٠ مل كيس', 21.99, CHZ, '٤٥٠ مل', None, None, None, None, False),
    (3, 1, 3, 'الرشيدي الميزان عسل اسود ٦٥٠ جم عبوة', 39.99, GRO, '٦٥٠ جم', None, None, None, None, False),
    (4, 1, 4, 'كوكاكولا - سبرايت - فانتا مشروب غازي ٢٫٤٥ لتر', 38.50, DRK, '٢٫٤٥ لتر', None, None, None, None, False),
    (5, 1, 5, 'فيني رول فيز طعوم مستورد ٢٠ جم', 24.99, SWT, '٢٠ جم', None, None, None, None, False),
    (6, 2, 1, 'ايزيس اعشاب ٢٠ فتنلة (نعناع - ينسون - كركاديه)', 69.99, GRO, '', 'عرض مطبوع: ١+٢ هدية', 20, None, None, False),
    (7, 2, 2, 'فايف مينتس سحلب ١٦٥ جم كيس', 54.99, GRO, '١٦٥ جم', 'عرض مطبوع: ١+٢ هدية', None, None, None, False),
    (8, 2, 3, 'حلوائي مربي تين / فراولة ٣٨٠ جم برطمان', 99.99, CAN, '٣٨٠ جم', 'عرض مطبوع: ١+٢ هدية', None, None, None, False),
    (9, 2, 4, 'صن توب عصير انواع ٢٥٠ مل عبوة', 36.99, DRK, '٢٥٠ مل', 'عرض مطبوع: ١+٢ عبوة', None, None, None, False),
    (10, 2, 5, 'كورونا جروڤي شوكولاتة ٢٢ جم (ميلك - دارك - فليكس)', 19.99, SWT, '٢٢ جم', 'عرض مطبوع: ١+٢ هدية', None, None, None, False),
    (11, 3, 1, 'ليبتون شاي ٥٠ فتنلة عبوة', 49.99, GRO, '', None, 50, None, None, False),
    (12, 3, 2, 'مارت فييل تمر سكري رطب ١ كجم علبة', 149.99, GRO, '١ كجم', None, None, None, None, False),
    (13, 3, 3, 'اكسترا كريمة شيكولاتة ٧٠٠ جم علبة', 74.99, GRO, '٧٠٠ جم', None, None, None, None, False),
    (14, 3, 4, 'كوكاكولا - سبرايت مشروب غازي كانز ٣٠٠ مل', 49.99, DRK, '٣٠٠ مل', 'عرض مطبوع: ١+٣ عبوة', None, None, None, False),
    (15, 3, 5, 'كرونزو سناكس اطعمة ٤٠ جم كيس', 32.99, GRO, '٤٠ جم', 'عرض مطبوع: ١+٢ هدية', None, None, None, False),
    (16, 4, 1, 'تيڤا كورن فليكس انواع ٢٥٠ جم', 99.99, GRO, '٢٥٠ جم', 'عرض مطبوع: ١+٢ هدية', None, None, None, False),
    (17, 4, 2, 'المراعي حليب محلي شرنك شيكولاتة/فراولة ٢٠٠ مل', 69.99, CHZ, '٢٠٠ مل', 'عرض مطبوع: ١+٥ عبوة', None, None, None, False),
    (18, 4, 3, 'مرام عسل ابيض طبيعي ٨٥٠ جم سكويز', 144.99, GRO, '٨٥٠ جم', None, None, None, None, False),
    (19, 4, 4, 'في كولا مشروب غازي كانز ٣٠٠ مل', 74.99, DRK, '٣٠٠ مل', 'عرض مطبوع: ١+٥ عبوة', None, None, None, False),
    (20, 4, 5, 'بيگيز بسكويت سادة ٩ قطع علبة ٦ باكو', 24.99, GRO, '', '٩ قطع في العلبة × ٦ باكو (مطبوع)', 6, None, None, False),
    (21, 5, 1, 'ابو عوف قهوة ١٠٠ جم فاتح مدموج كيس', 89.99, GRO, '١٠٠ جم', 'مدموج (مطبوع على شارة السعر)', None, [0.5, 81.6, 10.6, 16.6], None, True),
    (22, 5, 1, 'ابو عوف قهوة ١٠٠ جم فاتح سادة كيس', 69.99, GRO, '١٠٠ جم', 'سادة (مطبوع على شارة السعر)', None, [11.1, 81.6, 10.6, 16.6], None, True),
    (23, 5, 2, 'نيدو حليب بودر اساسي ٥٠٠ جم كيس', 154.99, CHZ, '٥٠٠ جم', None, None, None, None, False),
    (24, 5, 3, 'الرشيدي الميزان حلاوة سادة ٩٠٠ جم علبة', 134.99, GRO, '٩٠٠ جم', None, None, None, None, False),
    (25, 5, 4, 'نستلة جالون ١٨٫٩ لتر + غيار', 229.99, DRK, '١٨٫٩ لتر', 'غيار (مطبوع على شارة السعر)', None, [60.8, 81.6, 9.3, 16.6], None, True),
    (26, 5, 4, 'نستلة غيار', 96.99, DRK, '', 'غيار فقط (مطبوع على شارة السعر)', None, [70.2, 81.6, 9.3, 16.6], None, True),
    (27, 5, 5, 'حاج عرفة معمول بالتمر ١٢ ق علبة', 74.99, SWT, '', 'عرض مطبوع: ١+١ عبوة', 12, None, None, False),
]
for (idx, row, col, nm, pr, cat, sz, note, pack, box, pdisc, nounit) in _p4:
    P[(4, idx)] = dict(name=nm, price=pr, cat=cat, size=sz, note=note, pack=pack,
                       box=box or bx(4, col, row), pdisc=pdisc, nounit=nounit)

PPR = 'مناديل وورقيات'
DET = 'منظفات'
CAR = 'العناية الشخصية'
_p5 = [
    (1, 1, 1, 'بابيا باندل ٣ طبقة بريميوم ٥٠٠ مناديل', 174.99, PPR, '٥٠٠ منديل', 'عرض مطبوع: ١+٥ عبوة', None, None, False),
    (2, 1, 2, 'تاید جيل اتوماتيك ٣٫٦ كجم', 264.99, DET, '٣٫٦ كجم', None, None, None, False),
    (3, 1, 3, 'اوسوم بودي سبلاش ٢٥٠ مل', 129.99, CAR, '٢٥٠ مل', 'عرض مطبوع: ١+١ هدية', None, None, False),
    (4, 1, 4, 'فاميليا مطبخ كلاسيك ٢+٦ رول', 64.99, PPR, '', '٢+٦ رول (مطبوع)', 8, None, True),
    (5, 1, 5, 'اريال جيل اتوماتيك ٣ لتر', 419.99, DET, '٣ لتر', 'عرض مطبوع: ١+١ هدية', None, None, False),
    (6, 2, 1, 'يونو مناديل مبللة ٧٢ منديل', 49.99, PPR, '٧٢ منديل', 'عرض مطبوع: ١+٢ عبوة', None, None, False),
    (7, 2, 2, 'برسيل جيل اتوماتيك ٣ لتر', 234.99, DET, '٣ لتر', None, None, None, False),
    (8, 2, 3, 'فاين برستيج ٣ طبقة ٥٠٠ منديل', 154.99, PPR, '٥٠٠ منديل', 'عرض مطبوع: ١+٥ عبوة', None, None, False),
    (9, 2, 4, 'فاين تواليت سمارت جامبو ٦ بكرة', 59.99, PPR, '٦ بكرة', None, None, None, False),
    (10, 2, 5, 'برسيل ابيض اتوماتيك ٨ كجم', 424.99, DET, '٨ كجم', None, None, None, False),
    (11, 3, 1, 'ريكسونا رول اون ٥٠ مل خصم ١٠ جنيه', 59.99, CAR, '٥٠ مل', None, None, 15, True),
    (12, 3, 2, 'لوكس صابون ٧٥ جم', 84.99, CAR, '٧٥ جم', 'عرض مطبوع: ١+٥ عبوة', None, None, False),
    (13, 3, 3, 'بليدج ملمع موبيليا طبيعي ٤٠٠ مل', 64.99, DET, '٤٠٠ مل', None, None, None, False),
    (14, 3, 4, 'موليد سويت بلووم عائلي ٤٠/٣٦ فوطة', 99.99, PPR, '', '٤٠/٣٦ فوطة (مطبوع)', None, None, False),
    (15, 3, 5, 'فيري الترا المركز الاصلي ٦٢٠ مل خصم ٥ ج', 99.99, DET, '٦٢٠ مل', None, None, None, False),
    (16, 4, 1, 'تريزمي شامبو + بلسم ٤٠٠ مل', 249.99, CAR, '٤٠٠ مل', None, None, None, False),
    (17, 4, 2, 'ريال مان اسبراي ١٥٠ مل', 84.99, CAR, '١٥٠ مل', None, None, None, False),
    (18, 4, 3, 'كلوز اب جيل اسنان ١٠٠ مل عبوة', 39.99, CAR, '١٠٠ مل', None, None, 15, False),
    (19, 4, 4, 'مولفيكس بانتس كبير ضد البكتيريا ميجا ٦٦ ج م ٥', 449.99, CAR, '', 'ميجا ٦٦ ج م ٥ (مطبوع)', None, None, False),
    (20, 4, 5, 'لوكس شاور جيل ٥٠٠ مل', 74.99, CAR, '٥٠٠ مل', None, None, 10, False),
    (21, 5, 1, 'كامي شاور وفر ١٠', 99.99, CAR, '', 'الطبعة: كامي شاور التر وفر ١٠', None, None, False),
    (22, 5, 2, 'ايزابيلا قطن اذن ٢٠٠ عود', 64.99, CAR, '٢٠٠ عود', 'عرض مطبوع: ١+٢ عبوة', None, None, False),
    (23, 5, 3, 'جليد مالت اسبراي معطر جو ٤٦٠ مل', 49.99, HOM, '٤٦٠ مل', None, None, None, False),
    (24, 5, 4, 'كلينو صابون سائل اطباق ٥ لتر', 89.99, DET, '٥ لتر', None, None, None, False),
    (25, 5, 5, 'بيرفول جيل اتوماتيك الوان ٩٠٠ مل', 64.99, DET, '٩٠٠ مل', None, None, None, False),
]
for (idx, row, col, nm, pr, cat, sz, note, pack, pdisc, nounit) in _p5:
    P[(5, idx)] = dict(name=nm, price=pr, cat=cat, size=sz, note=note, pack=pack,
                       box=bx(5, col, row), pdisc=pdisc, nounit=nounit)

GRID[6] = dict(cx=[0.3, 20.8, 39.9, 59.3, 78.8], cw=[20.3, 19.0, 19.4, 19.5, 20.5],
               ry=[31.7, 45.0, 58.3, 71.7, 85.0], rh=[12.8, 12.8, 12.8, 12.7, 12.8])
TOP6 = dict(cx=[0.3, 17.1, 34.1, 51.2, 68.3], cw=[16.8, 17.0, 17.1, 17.1, 17.0], ry=14.2, rh=13.9)
_p6 = [
    (1, 0, 1, 'ديفا هاند فوم ١٢٥ جم', 19.99, CAR, '١٢٥ جم', 'عرض مطبوع: ١+١ هدية', None, None, False, True),
    (2, 0, 2, 'ديفا شاور جيل ٢ لتر أنواع', 219.99, CAR, '٢ لتر', 'عرض مطبوع: ١+١ هدية', None, None, False, True),
    (3, 0, 3, 'فيبا منظف صحون ٤ لتر + ماكسيل ارضيات ١ لتر هدية', 174.99, DET, '٥ لتر', '+ ماكسيل ارضيات ١ لتر هدية', None, None, False, True),
    (4, 0, 4, 'ماكسيل ماجيك المتخصص ٧٠٠ مل أنواع', 59.99, DET, '٧٠٠ مل', None, None, 50, False, True),
    (5, 0, 5, 'كلوريل ابيض ٤ لتر + كلوريل الوان ٢ لتر', 124.99, DET, '', 'عبوتين مطبوعتين', None, 50, True, True),
    (6, 1, 1, 'بليد اسبري مزيل لرائحة العرق مستورد ١٥٠ مل', 99.99, CAR, '١٥٠ مل', None, None, 33, False, False),
    (7, 1, 2, 'دورو شامبو مستورد ٦٠٠ مل', 99.99, CAR, '٦٠٠ مل', None, None, 33, False, False),
    (8, 1, 3, 'اسيريوكس أقراص غسالات اطباق ٤٠ قرص', 339.99, DET, '', '٤٠ قرص (مطبوع)', None, 20, True, False),
    (9, 1, 4, 'كوفي جيل اتوماتيك ومنعم ومعطر للملابس ٣ لتر + عبوة ١ لتر هدية', 224.99, DET, '٤ لتر', '+ عبوة ١ لتر هدية', None, 25, False, False),
    (10, 1, 5, 'باهي مسحوق اتوماتيك ٩ كجم', 436.99, DET, '٩ كجم', None, None, 15, False, False),
    (11, 2, 1, 'مستكه سحب ٥٠٠ منديل', 44.99, PPR, '٥٠٠ منديل', 'عرض مطبوع: ١+٢ هدية', None, None, False, False),
    (12, 2, 2, 'باليت صبغة سيمي كيت / ناتشورال ٥٠ جم', 99.99, CAR, '٥٠ جم', None, None, 30, True, False),
    (13, 2, 3, 'ماستر كلين تربو ليفة قنفد', 34.99, HOM, '', 'عرض مطبوع: ١+٢ هدية', None, None, True, False),
    (14, 2, 4, 'ستريس ١×٧ منظف ومتعدد الأغراض الترا', 104.99, DET, '', '١×٧ (مطبوع)', None, 25, True, False),
    (15, 2, 5, 'كوفي مسحوق فوق اتوماتيك ١٠ كجم', 499.99, DET, '١٠ كجم', None, None, 25, False, False),
    (16, 3, 1, 'نيفيا رول اون ٥٠ مل', 74.99, CAR, '٥٠ مل', None, None, 25, True, False),
    (17, 3, 2, 'جليس شامبو مستورد ٤٠٠ مل + عبوة بلسم ٣٦٠ مل أنواع هدية', 244.99, CAR, '٧٦٠ مل', '+ عبوة بلسم ٣٦٠ مل هدية', None, None, False, False),
    (18, 3, 3, 'لودفيك ملح غسالات الاطباق ١٫٥ كجم', 249.99, DET, '١٫٥ كجم', None, None, 25, False, False),
    (19, 3, 4, 'كلوركس مزيل بقع باودر ٢٥٠ جم', 149.99, DET, '٢٥٠ جم', 'عرض مطبوع: ١+٢ هدية', None, None, False, False),
    (20, 3, 5, 'فل مسحوق يدوى ٢٫٢٥ كجم', 59.99, DET, '٢٫٢٥ كجم', None, None, 20, False, False),
    (21, 4, 1, 'كيفري فوط صحية يوميه ٤٨/٥٦ فوطة', 129.99, CAR, '', '٤٨/٥٦ فوطة (مطبوع)', None, 30, True, False),
    (22, 4, 2, 'سوتاتش صابون ١١٠ جم أنواع', 51.99, CAR, '١١٠ جم', 'عرض مطبوع: ١+٣ هدية', None, None, False, False),
    (23, 4, 3, 'بريكس منظف ارضيات ٧٣٠ جم', 36.99, DET, '٧٣٠ جم', None, None, 15, False, False),
    (24, 4, 4, 'سو تاتش معطر جو ٤٢٥ مل', 44.99, HOM, '٤٢٥ مل', None, None, 25, False, False),
    (25, 4, 5, 'الترا / فل مسحوق اتوماتيك ١٢ كجم شيكارة', 449.99, DET, '١٢ كجم', None, None, 25, False, False),
    (26, 5, 1, 'ليسترين غسول للفم ٢٥٠ مل', 79.99, CAR, '٢٥٠ مل', None, None, 33, False, False),
    (27, 5, 2, 'سكاي حمام كريم ١ كجم أنواع', 224.99, CAR, '١ كجم', 'عرض مطبوع: ١+٢ هدية', None, None, False, False),
    (28, 5, 3, 'فايتر فلاش مطهر ومنظف الحمام ١١٨٠ مل', 59.99, DET, '١١٨٠ مل', None, None, None, False, False),
    (29, 5, 4, 'راجون مبيد للحشرات الطائره ٢٥٠ مل', 89.99, HOM, '٢٥٠ مل', 'عرض مطبوع: ١+١ هدية', None, None, False, False),
    (30, 5, 5, 'اوكسي يدوى ٢ كجم + ٣٠٠ جم هدية', 159.99, DET, '٢٫٣ كجم', '+ ٣٠٠ جم هدية', None, None, False, False),
]
for (idx, row, col, nm, pr, cat, sz, note, pack, pdisc, nounit, top) in _p6:
    box = ([TOP6['cx'][col - 1], TOP6['ry'], TOP6['cw'][col - 1], TOP6['rh']] if top else bx(6, col, row))
    P[(6, idx)] = dict(name=nm, price=pr, cat=cat, size=sz, note=note, pack=pack,
                       box=box, pdisc=pdisc, nounit=nounit)

GRID[7] = dict(cx=[2.6, 21.0, 41.3, 58.9, 79.2], cw=[18.6, 20.5, 17.8, 20.5, 20.4], ry=[12.3, 26.5, 40.7, 54.9, 69.1, 83.3], rh=[14.2]*6)
_p7 = [
    (1, 1, 1, 'جوز هند القطعة', 99.99, PROD, '', 'سعر القطعة', None, None, True),
    (2, 1, 2, 'موز بلدي الكيلو', 29.99, PROD, '١ كيلو', None, None, None, False),
    (3, 1, 3, 'حرنكش الكيلو', 99.99, PROD, '١ كيلو', None, None, None, False),
    (4, 1, 4, 'فلفل حشو الكيلو', 21.99, PROD, '١ كيلو', None, None, None, False),
    (5, 1, 5, 'خيار الكيلو', 22.5, PROD, '١ كيلو', None, None, None, False),
    (6, 2, 1, 'الاناس شجر القطعة', 199.99, PROD, '', 'سعر القطعة', None, None, True),
    (7, 2, 2, 'برتقال بلدي - سكري ٣ كيلو', 44.99, PROD, '٣ كيلو', 'عرض مطبوع: ٣ كيلو', None, None, False),
    (8, 2, 3, 'ابو فروة الكيلو', 174.99, PROD, '١ كيلو', None, None, None, False),
    (9, 2, 4, 'فاصوليا خضراء الكيلو', 39.99, PROD, '١ كيلو', None, None, None, False),
    (10, 2, 5, 'بطاطس تحمير الكيلو', 24.99, PROD, '١ كيلو', None, None, None, False),
    (11, 3, 1, 'برقوق مستورد الكيلو', 99.99, PROD, '١ كيلو', None, None, None, False),
    (12, 3, 2, 'برتقال بصرا ٣ كيلو', 54.99, PROD, '٣ كيلو', 'عرض مطبوع: ٣ كيلو', None, None, False),
    (13, 3, 3, 'فلفل الوان الكيلو', 39.99, PROD, '١ كيلو', None, None, None, False),
    (14, 3, 4, 'بطاطس طهي الكيلو', 49.99, PROD, '١ كيلو', 'عرض مطبوع: ٣ كيلو', None, None, False),
    (15, 3, 5, 'جزر الكيلو', 9.99, PROD, '١ كيلو', None, None, None, False),
    (16, 4, 1, 'تفاح ايطالي سكري الكيلو', 59.99, PROD, '١ كيلو', None, None, None, False),
    (17, 4, 2, 'يوسفي بلدي الكيلو', 24.99, PROD, '١ كيلو', None, None, None, False),
    (18, 4, 3, 'مشروم طبق', 29.99, PROD, '', 'سعر الطبق', None, None, True),
    (19, 4, 4, 'باذنجان الكيلو اسود - رومي - ابيض - مخلد', 14.99, PROD, '١ كيلو', 'أصناف مطبوعة: أسود - رومي - أبيض - مخلد', None, None, False),
    (20, 4, 5, 'بصل احمر ٢ كيلو', 44.99, PROD, '٢ كيلو', 'عرض مطبوع: ٢ كيلو', None, None, False),
    (21, 5, 1, 'تفاح احمر ايطالي الكيلو', 59.99, PROD, '١ كيلو', None, None, None, False),
    (22, 5, 2, 'فراولة الكيلو', 34.99, PROD, '١ كيلو', None, None, None, False),
    (23, 5, 3, 'بطاطا الكيلو', 21.99, PROD, '١ كيلو', None, None, None, False),
    (24, 5, 4, 'ليمون بلدي الكيلو', 29.99, PROD, '١ كيلو', None, None, None, False),
    (25, 5, 5, 'بسلة الكيلو', 44.99, PROD, '١ كيلو', None, None, None, False),
    (26, 6, 1, 'افوكادو الكيلو', 174.99, PROD, '١ كيلو', None, None, None, False),
    (27, 6, 2, 'جوافة الكيلو', 19.99, PROD, '١ كيلو', None, None, None, False),
    (28, 6, 3, 'قرنبيط / كرنب القطعة', 54.99, PROD, '', 'عرض مطبوع: ٢ قطعة', 2, None, True),
    (29, 6, 4, 'قلقاس الكيلو', 24.99, PROD, '١ كيلو', None, None, None, False),
    (30, 6, 5, 'كابوتشا قطعة', 9.99, PROD, '', 'سعر القطعة', None, None, True),
]
for (idx, row, col, nm, pr, cat, sz, note, pack, pdisc, nounit) in _p7:
    P[(7, idx)] = dict(name=nm, price=pr, cat=cat, size=sz, note=note, pack=pack,
                       box=bx(7, col, row), pdisc=pdisc, nounit=nounit)

GRID[8] = dict(cx=[2.8, 26.9, 51.0, 75.2], cw=[24.1, 24.1, 24.2, 24.1], ry=[12.5, 24.7, 37.3, 49.2, 61.7, 74.2], rh=[12.2, 12.6, 11.8, 12.5, 12.5, 12.2])
_p8 = [
    (1, 1, 1, 'جمبري قشر ٥٠/٦٠ الكيلو', 399.99, FISH, '١ كيلو', 'نسبة القشر ٥٠/٦٠ مطبوعة', None, None, False),
    (2, 1, 2, 'سمك قاروص الكيلو', 449.99, FISH, '١ كيلو', None, None, None, False),
    (3, 1, 3, 'سمك سالمون الكيلو', 574.99, FISH, '١ كيلو', None, None, None, False),
    (4, 1, 4, 'سمك بلطي كبير الكيلو', 74.99, FISH, '١ كيلو', None, None, None, False),
    (5, 2, 1, 'جمبري قشر ٣٠/٤٠ الكيلو', 459.99, FISH, '١ كيلو', 'نسبة القشر ٣٠/٤٠ مطبوعة', None, None, False),
    (6, 2, 2, 'سمك مرجان الكيلو', 174.99, FISH, '١ كيلو', None, None, None, False),
    (7, 2, 3, 'سبيط اسماكيلاوي الكيلو', 449.99, FISH, '١ كيلو', None, None, None, False),
    (8, 2, 4, 'سمك ماكريل عادي الكيلو', 139.99, FISH, '١ كيلو', None, None, None, False),
    (9, 3, 1, 'كابوريا ذكر سويسي الكيلو', 149.99, FISH, '١ كيلو', None, None, None, False),
    (10, 3, 2, 'سمك بياض بلدي الكيلو', 174.99, FISH, '١ كيلو', None, None, None, False),
    (11, 3, 3, 'سمك ناجل الكيلو', 449.99, FISH, '١ كيلو', None, None, None, False),
    (12, 3, 4, 'سمك بوري الكيلو', 174.99, FISH, '١ كيلو', None, None, None, False),
    (13, 4, 1, 'جاندوفي الكيلو', 84.99, FISH, '١ كيلو', None, None, None, False),
    (14, 4, 2, 'فيليه بلطي الكيلو', 199.99, FISH, '١ كيلو', None, None, None, False),
    (15, 4, 3, 'سمك دينيس الكيلو', 449.99, FISH, '١ كيلو', None, None, None, False),
    (16, 4, 4, 'سمك سردين مجمد الكيلو', 74.99, FISH, '١ كيلو', None, None, None, False),
    (17, 5, 1, 'ساندوتش جمبري', 24.99, FISH, '', 'سعر الساندوتش', None, None, True),
    (18, 5, 2, 'سمك قشر بياض سليم الكيلو', 174.99, FISH, '١ كيلو', None, None, None, False),
    (19, 5, 3, 'سمك سهليه الكيلو', 129.99, FISH, '١ كيلو', None, None, None, False),
    (20, 5, 4, 'سمك مكرونة سويسي الكيلو', 174.99, FISH, '١ كيلو', None, None, None, False),
    (21, 6, 1, 'ساندوتش فيليه', 19.99, FISH, '', 'سعر الساندوتش', None, None, True),
    (22, 6, 2, 'شوربة سي فود الكيلو', 74.99, FISH, '١ كيلو', None, None, None, False),
    (23, 6, 3, 'سمك بيفيان الكيلو', 174.99, FISH, '١ كيلو', None, None, None, False),
    (24, 6, 4, 'سمك لوت الكيلو', 319.99, FISH, '١ كيلو', None, None, None, False),
]
for (idx, row, col, nm, pr, cat, sz, note, pack, pdisc, nounit) in _p8:
    P[(8, idx)] = dict(name=nm, price=pr, cat=cat, size=sz, note=note, pack=pack,
                       box=bx(8, col, row), pdisc=pdisc, nounit=nounit)

AR_DIGITS = str.maketrans('٠١٢٣٤٥٦٧٨٩', '0123456789')


def unit_calc(size, price):
    if not size: return None, None, None, None, None
    t = size.translate(AR_DIGITS).replace('٫', '.').strip()
    m = re.match(r'^([0-9.]+)\s*(كجم|كيلو|جرام|جم|لتر|مل)$', t)
    if not m: return None, None, None, None, None
    v = float(m.group(1)); u = m.group(2)
    if u in ('كجم', 'كيلو'): val, su, basis, ut = v, 'kg', 'كجم', 'وزن'
    elif u in ('جم', 'جرام'): val, su, basis, ut = v, 'g', 'كجم', 'وزن'
    elif u == 'لتر': val, su, basis, ut = v, 'l', 'لتر', 'حجم'
    else: val, su, basis, ut = v, 'ml', 'لتر', 'حجم'
    base = val / 1000.0 if su in ('g', 'ml') else val
    return v, su, basis, ut, round(price / base, 2)


def build():
    out = []
    for (page, idx) in sorted(P):
        d = P[(page, idx)]
        r = OrderedDict()
        r['store'] = STORE; r['name'] = d['name']
        r['price'] = float(d['price']); r['oldPrice'] = None
        r['startDate'] = START; r['endDate'] = END; r['dateText'] = DATE_TEXT
        r['endType'] = 'date'; r['category'] = d['cat']; r['image'] = ''
        r['size'] = d.get('size', ''); r['alsoAt'] = []
        r['srcPage'] = '%s/p%02d' % (DIR, page); r['flyerFile'] = '%s/p%02d.jpg' % (DIR, page)
        r['srcBox'] = d['box']; r['pageNo'] = page; r['srcWeb'] = URL
        r['id'] = 'mahlawy-nys-p%02d-%02d' % (page, idx)
        r['flyer'] = 'new-year-offers-el-mahlawy-mart-ville'; r['namePrinted'] = ''
        r['printedDiscount'] = d.get('pdisc')
        r['printedSavings'] = None
        r['sizeNote'] = d.get('note')
        r['packCount'] = d.get('pack')
        sv, su, ub, ut, up = unit_calc(d.get('size', ''), d['price'])
        r['sizeValue'] = sv; r['sizeUnit'] = su; r['unitBasis'] = ub; r['unitType'] = ut
        r['unitPrice'] = up
        if d.get('nounit'):
            r['sizeValue'] = None; r['sizeUnit'] = None; r['unitBasis'] = None
            r['unitType'] = None; r['unitPrice'] = None
        r['discountCalc'] = None
        out.append(r)
    return out


if __name__ == '__main__':
    rows = build()
    if '--apply' in sys.argv:
        p = os.path.join(HERE, 'offers.json'); data = json.load(open(p, encoding='utf-8'))
        data = [o for o in data if not str(o.get('id', '')).startswith('mahlawy-nys-')] + rows
        open(p, 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied', len(rows), 'total', len(data))
    else:
        print('rows', len(rows))
        for r in rows: print(r['id'], r['name'], r['price'], r['size'], r['unitPrice'], r['category'])
