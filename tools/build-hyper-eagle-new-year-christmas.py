#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""هايبر إيجل — عروض رأس السنة والكريسماس (new-year-christmas-offers) — ١ ← ١٣ يناير ٢٠٢٧ — ٢٠ صفحة.
ص١ غلاف. ص٢←٢٠ شبكة كروت: سعر أحمر + سعر قديم مشطوب تحته + صورة + الاسم تحت.
الأسماء بتنتهي بـ«وزن» = بيتوزن، مفيش مقاس مطبوع."""
import json, os, sys
from collections import OrderedDict
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'هايبر إيجل'
DIR = 'magazines/hyper-eagle/new-year-christmas-offers'
URL = 'https://www.wowdeals.me/eg/hyper-eagle/catalogs/new-year-christmas-offers'
START, END = '2027-01-01', '2027-01-13'
DATE_TEXT = '١ يناير ٢٠٢٧ — ١٣ يناير ٢٠٢٧'
DAIRY = 'ألبان وأجبان'; SWEET = 'سكر وحلويات'; COLD = 'لحوم باردة'; PANTRY = 'معلبات وعطارة'; MEAT = 'لحوم ودواجن وأسماك'; FROZ = 'مجمدات'; FISH = 'أسماك'; GROC = 'بقالة'; OIL = 'زيوت وسمن'; DRINK = 'مشروبات'

# (name, price, oldPrice, category, size, printedDiscount%)
P = {
 (2,1): ('ريانه جبنة ملح خفيف طبيعي وزن', 169.99, 195.00, DAIRY, '', None),
 (2,2): ('تشيزا جبنة ملح خفيف وزن', 124.99, 140.00, DAIRY, '', None),
 (2,3): ('تشيزا جبنة فيتا/براميلي/اسطنبولي وزن', 109.99, 120.00, DAIRY, '', None),
 (2,4): ('جبنة براميلي فلفل وزن', 159.99, 180.00, DAIRY, '', None),
 (2,5): ('ضيفافه شيدر مصري وزن', 69.99, 80.00, DAIRY, '', None),
 (2,6): ('لندن جبنة طعوم ٥٠٪ دسم', 69.99, 80.00, DAIRY, '', None),
 (2,7): ('فارم تشيز جوده/فلمنك ٥٠٪ دسم', 94.99, 110.00, DAIRY, '', None),
 (2,8): ('شيدر ايرلاندي مستورد ٥٠٪ دسم', 99.99, 112.50, DAIRY, '', None),
 (2,9): ('الافخاد حلاوه وزن ساده/سوداني/شيكولاته', 84.99, 100.00, SWEET, '', None),
 (2,10): ('امي حلاوه وزن ساده/سوداني/شيكولاته', 119.99, 140.00, SWEET, '', None),
 (2,11): ('اللحيم لانشون وزن بالبسطرمة/قطع اللحمه', 224.99, 250.00, COLD, '', None),
 (2,12): ('اللحيم وستو رومي وزن', 299.99, 350.00, COLD, '', None),
 (3,1): ('تشيزا جبنة طعوم وزن', 239.99, 260.00, DAIRY, '', None),
 (3,2): ('ريانه قشطة بالعسل وزن', 114.99, 135.00, DAIRY, '', None),
 (3,3): ('اهل قشطة وزن', 109.99, 120.00, DAIRY, '', None),
 (3,4): ('جبنة قريش عمرو وزن', 89.99, 100.00, DAIRY, '', None),
 (3,5): ('اللحيم روز بيف وزن', 324.99, 360.00, COLD, '', None),
 (3,6): ('اللحيم لانشون وزن ساده/زيتون/فلفل', 199.99, 240.00, COLD, '', None),
 (3,7): ('فورك لانشون وزن ساده/زيتون/فلفل/فراخ', 184.99, 200.00, COLD, '', None),
 (3,8): ('كيري جبنة شيدر وزن', 89.99, 100.00, DAIRY, '', None),
 (3,9): ('زيتون شرائح اسود/اخضر وزن', 69.99, 120.00, PANTRY, '', None),
 (3,10): ('ليمون مخلل بالعصفر وزن', 34.99, 40.00, PANTRY, '', None),
 (3,11): ('بيور تيل شيكولاته سبريد وزن', 87.99, 100.00, SWEET, '', None),
 (3,12): ('الافخاد حلاوه مكسرات وزن لوز/بندق', 169.99, 200.00, SWEET, '', None),
 (4,1): ('ميكس حلويات العيد ٥٠٠ جم', 69.99, 75.00, SWEET, '', None),
 (4,2): ('بلح واحات وزن', 59.99, 70.00, PANTRY, '', None),
 (4,3): ('ميكس مكسرات ٥٠٠ جم', 174.99, 200.00, PANTRY, '', None),
 (4,4): ('عسل اسود وزن', 39.99, 45.00, PANTRY, '', None),
 (4,5): ('طحينة خام وزن', 109.99, 160.00, PANTRY, '', None),
 (4,6): ('عدس اصفر وزن', 49.99, 55.00, PANTRY, '', None),
 (4,7): ('عدس بجبة وزن', 44.99, 50.00, PANTRY, '', None),
 (5,1): ('جولدن شيف سجق وزن', 134.99, 160.00, MEAT, '', None),
 (5,2): ('لحمة مفروم وزن احمر', 269.99, 290.00, MEAT, '', None),
 (5,3): ('لحمة مفروم وزن دسم عالي', 219.99, 235.00, MEAT, '', None),
 (5,4): ('لحمة وزن قطع', 289.99, 315.00, MEAT, '', None),
 (5,5): ('لحمة وزن روز بيف', 294.99, 320.00, MEAT, '', None),
 (5,6): ('اللحيم برجر كاتيرنج', 109.99, 125.00, FROZ, '', None),
 (5,7): ('المراعي برجر', 114.99, 130.00, FROZ, '', None),
 (5,8): ('ميزة بانية فاخر', 104.99, 115.00, FROZ, '', None),
 (6,1): ('الاماكن كفتة مشوية ع الفحم وزن', 199.99, 220.00, MEAT, '', None),
 (6,2): ('جولدن شيف سوسيس وزن', 114.99, 130.00, MEAT, '', None),
 (6,3): ('جولدن شيف برجر ٩٠٠ جم', 69.99, 95.00, FROZ, '', None),
 (6,4): ('فورك استربس ٩٠٠ جم', 179.99, 220.00, FROZ, '', None),
 (7,1): ('فوديكو بامية ممتازه ٤٠٠ جم', 20.99, 25.00, FROZ, '', None),
 (8,1): ('سمك باسا احمر', 129.99, 140.00, FISH, '', None),
 (8,2): ('سمك باسا ابيض', 114.99, 125.00, FISH, '', None),
 (8,3): ('جولدن شيف كفتة', 74.99, 95.00, FROZ, '', None),
 (8,4): ('ميزة برجر بقري', 189.99, 205.00, FROZ, '', None),
 (8,5): ('المراعي جلاش ٣٠٠ جم', 15.99, 20.00, FROZ, '', None),
 (8,6): ('الاماكن طرب وزن', 234.99, 250.00, MEAT, '', None),
 (8,7): ('فوديكو ملوخيه ٤٠٠ جم', 14.99, 17.00, FROZ, '', None),
 (8,8): ('بشرا ميني استربس ٩٠٠ جم', 99.99, 120.00, FROZ, '', None),
 (8,9): ('بشرا جناح ٦٠٠ جم + بشرا برجر فراخ ٩٠٠ جم', 129.99, 150.00, FROZ, '', None),
 (8,10): ('سوجوردجوس استربيس', 119.99, 135.00, FROZ, '', None),
 (9,1): ('النعيم ارز ٥ كيلو', 159.99, 175.00, GROC, '٥ كيلو', None),
 (9,2): ('النعيم ارز', 32.50, 40.00, GROC, '', None),
 (9,3): ('افندي ارز', 27.99, 30.00, GROC, '', None),
 (9,4): ('افندي ارز ٥ كيلو', 134.99, 150.00, GROC, '٥ كيلو', None),
 (9,5): ('ريما مكرونة ٣٥٠ جم', 9.99, 12.00, GROC, '٣٥٠ جم', None),
 (9,6): ('رويال مكرونة ٣٠٠ جم', 13.99, 15.00, GROC, '٣٠٠ جم', None),
 (9,7): ('رويال مكرونة', 31.99, 35.00, GROC, '', None),
 (9,8): ('الاصيل دقيق', 24.99, 28.00, GROC, '', None),
 (9,9): ('حكايه كاتشب', 34.99, 40.00, PANTRY, '', None),
 (9,10): ('ملاذي كاتشب', 34.99, 40.00, PANTRY, '', None),
 (9,11): ('جاردنيو خل ١ لتر', 14.99, 18.00, PANTRY, '١ لتر', None),
 (9,12): ('ملاذي صلصة ٣٠٠ جم', 27.99, 35.00, PANTRY, '٣٠٠ جم', None),
 (9,13): ('توليدو فول ٤٠٠ جم × ٣', 39.99, 60.00, PANTRY, '٤٠٠ جم × ٣', None),
 (9,14): ('ملاذي فول مدمس ٤٠٠ جم', 13.99, 16.00, PANTRY, '٤٠٠ جم', None),
 (10,1): ('سعادة دقيق حبة كاملة', 29.99, 35.00, GROC, '', None),
 (10,2): ('سعادة فريك مغربل ٥٠٠ جم', 44.99, 55.00, GROC, '٥٠٠ جم', None),
 (10,3): ('سعادة ارز رفيع', 29.50, 35.00, GROC, '', None),
 (10,4): ('سعادة زيت زيتون ٥٠٠ مل', 174.99, 250.00, OIL, '٥٠٠ مل', None),
 (10,5): ('سعادة زيت زيتون ٩٠٠ مل', 274.99, 310.00, OIL, '٩٠٠ مل', None),
 (10,6): ('سعادة زرة فشار ٥٠٠ جم', 34.99, 40.00, GROC, '٥٠٠ جم', None),
 (10,7): ('سعادة حمص ٥٠٠ جم', 52.99, 60.00, GROC, '٥٠٠ جم', None),
 (11,1): ('سهر زيت ١ لتر', 84.99, 100.00, OIL, '١ لتر', None),
 (11,2): ('شانه دبس الرمان ٣٥٠ جم', 46.99, 50.00, PANTRY, '٣٥٠ جم', None),
 (12,1): ('شانه ارز بسمتي ذهبي', 94.99, 100.00, GROC, '', None),
 (12,2): ('الفخيم ارز ٥ كيلو', 174.99, 185.00, GROC, '٥ كيلو', None),
 (12,3): ('الفخيم ارز', 34.99, 40.00, GROC, '', None),
 (12,4): ('المطبخ ارز', 30.99, 35.00, GROC, '', None),
 (12,5): ('ملاذي خل ٩٠٠ مل', 11.99, 15.00, PANTRY, '٩٠٠ مل', None),
 (12,6): ('توليدو خل ١ لتر × ٣', 39.99, 45.00, PANTRY, '١ لتر × ٣', None),
 (12,7): ('ناردينو صلصة ديوباك ٣٠٠ جم × ٣', 39.99, 45.00, PANTRY, '٣٠٠ جم × ٣', None),
 (12,8): ('المطبخ مكرونة ٣٠٠ جم', 12.50, 15.00, GROC, '٣٠٠ جم', None),
 (12,9): ('المطبخ مكرونة', 29.99, 35.00, GROC, '', None),
 (12,10): ('جاردنيو كاتشب ٣٢٠ جم حار', 29.99, 35.00, PANTRY, '٣٢٠ جم', None),
 (12,11): ('جاردنيو كاتشب سكور ٥٠٠ جم', 34.99, 40.00, PANTRY, '٥٠٠ جم', None),
 (12,12): ('حكايه مسطرده', 39.99, 45.00, PANTRY, '', None),
 (12,13): ('حكايه مايونيز/باربيكيو', 49.99, 60.00, PANTRY, '', None),
 (12,14): ('دريا تونة مفتته قطع ٤٠٠ جم', 44.99, 50.00, PANTRY, '٤٠٠ جم', None),
 (12,15): ('دريا تونة مفتته', 25.99, 30.00, PANTRY, '', None),
 (12,16): ('توليدو تونة مفتته ٢٠٠ جم × ٣', 74.99, 90.00, PANTRY, '٢٠٠ جم × ٣', None),
 (12,17): ('توليدو تونة مفتته ٤٠٠ جم', 24.99, 28.00, PANTRY, '٤٠٠ جم', None),
 (12,18): ('توليدو تونة قطعة واحدة ١٨٠ جم', 69.99, 75.00, PANTRY, '١٨٠ جم', None),
 (13,1): ('ماي بيكر بيتي فور ٥٠٠ جم', 84.99, 170.00, SWEET, '٥٠٠ جم', None),
 (13,2): ('ماي بيكر بسكويت ٥٠٠ جم', 59.99, 120.00, SWEET, '٥٠٠ جم', None),
 (13,3): ('ماي بيكر كحك ٥٠٠ جم', 64.99, 130.00, SWEET, '٥٠٠ جم', None),
 (13,4): ('ماي بيكر مشكل', 149.99, 300.00, SWEET, '', None),
 (13,5): ('لامي عسل اسود ٤٠٠ جم', 23.50, 25.00, PANTRY, '٤٠٠ جم', None),
 (13,6): ('لامي عسل اسود ٥٥٠ جم', 37.50, 45.00, PANTRY, '٥٥٠ جم', None),
 (13,7): ('شانه مختوم فلفل فلسطيني ٤٠٠ جم', 154.99, 170.00, PANTRY, '٤٠٠ جم', None),
 (13,8): ('شانة عسل نحل نوارة البرسيم ٤٠٠ جم', 164.99, 180.00, PANTRY, '٤٠٠ جم', None),
 (13,9): ('لاتريا سحلب ١٠٠ جم', 10.99, 15.00, DRINK, '١٠٠ جم', None),
 (13,10): ('لاتريا سحلب ٥٠٠ جم', 24.99, 30.00, DRINK, '٥٠٠ جم', None),
 (13,11): ('تازمي شيكولاتة ٤٠٠ جم', 59.99, 65.00, SWEET, '٤٠٠ جم', None),
 (13,12): ('تازمي شيكولاتة ٩٠٠ جم', 104.99, 120.00, SWEET, '٩٠٠ جم', None),
 (13,13): ('ايفان شيكولاتة ٥٥٠ جم', 74.99, 90.00, SWEET, '٥٥٠ جم', None),
 (13,14): ('ايزيس عسل نحل ٥٠٠ جم + ٢٥٠ جم هدية', 189.99, 200.00, PANTRY, '٥٠٠ جم + ٢٥٠ جم هدية', None),
 (13,15): ('لامي طحينه ٥٠٠ جم + ٢٥٠ جم', 74.99, 85.00, PANTRY, '٥٠٠ جم + ٢٥٠ جم', None),
 (13,16): ('ايزيس شاي كرك ١٥ فلتر', 69.99, 125.00, DRINK, '', None),
 (13,17): ('مصر كافية قهوة ١٩٠ جم', 264.99, 280.00, DRINK, '١٩٠ جم', None),
 (13,18): ('الكبوس شاي ناعم ٢٠٠ جم', 64.99, 75.00, DRINK, '٢٠٠ جم', None),
 (13,19): ('الفالج نسكافيه بلاك ١٠ جم × ٢٥ ظرف', 59.99, 70.00, DRINK, '', None),
 (14,1): ('فايف مينتس بسكويت ٣٠٠ جم', 18.50, 23.00, SWEET, '٣٠٠ جم', None),
 (14,2): ('فايف مينتس ايس كريم فانيليا/كراميلا ٤٠٠ جم', 19.99, 25.00, SWEET, '٤٠٠ جم', None),
 (14,3): ('فايف مينتس ايس كريم افستق/فراوله ٥٠٠ جم', 9.99, 15.00, SWEET, '٥٠٠ جم', None),
 (14,4): ('لاتريا جيلي ٧٠ جم انواع', 9.99, 15.00, SWEET, '٧٠ جم', None),
 (14,5): ('الاحفاد طحينه ٩٠٠ جم', 124.99, 140.00, PANTRY, '٩٠٠ جم', None),
 (14,6): ('لامي حلاوه ٥٠٠ جم + ٥٠٠ جم', 104.99, 125.00, SWEET, '٥٠٠ جم + ٥٠٠ جم', None),
 (14,7): ('الاحفاد حلاوه', 84.99, 100.00, SWEET, '', None),
 (14,8): ('الفالج نسكافيه ٣*١ علبة ١٠ ظرف', 49.99, 55.00, DRINK, '١٠ ظرف', None),
 (14,9): ('كوفي بريك نسكافيه ٢*١ علبة ١٠ ظرف', 59.99, 65.00, DRINK, '١٠ ظرف', None),
 (14,10): ('لاتريا نسكافيه ٢*١ علبة ١٠ ظرف', 44.99, 60.00, DRINK, '١٠ ظرف', None),
 (14,11): ('ايزيس اعشاب ٢٠ فلتر', 13.99, 15.00, DRINK, '', None),
 (14,12): ('ايزيس اعشاب ٥٠ فلتر', 22.99, 25.00, DRINK, '', None),
 (14,13): ('ايزيس اعشاب (ينسون/نعناع/كركديه) ١٠٠ فلتر', 84.99, 100.00, DRINK, '', None),
 (14,14): ('نوريكا اعشاب قرفه تفاح ٢٠ فلتر', 32.50, 35.00, DRINK, '', None),
 (14,15): ('نوريكا اعشاب جنزبيل ٢٠ فلتر', 32.50, 35.00, DRINK, '', None),
 (14,16): ('نوريكا اعشاب ينسون ٢٠ فلتر', 28.50, 30.00, DRINK, '', None),
}

# ص٤ تخطيط مبعتر (٧ كروت) — بوكسات مقاسة بالعين على الصفحة
OVR = {
 (4,1): dict(srcBox=[0.5,0.5,33.0,46.5], size='٥٠٠ جم', sizeValue=500.0, sizeUnit='g',
             unitPrice=139.98, unitBasis='كجم', unitType='وزن'),
 (4,2): dict(srcBox=[34.0,0.5,30.0,46.5]),
 (4,3): dict(srcBox=[67.0,0.5,32.0,46.5], size='٥٠٠ جم', sizeValue=500.0, sizeUnit='g',
             unitPrice=349.98, unitBasis='كجم', unitType='وزن'),
 (4,4): dict(srcBox=[0.5,48.0,32.5,51.0]),
 (4,5): dict(srcBox=[33.5,48.0,31.5,51.0]),
 (4,6): dict(srcBox=[65.5,48.0,17.5,51.0]),
 (4,7): dict(srcBox=[83.0,48.0,16.5,51.0]),
 (5,1): dict(srcBox=[0.5,0.5,32.0,46.5]),
 (5,2): dict(srcBox=[34.0,0.5,16.0,46.5]),
 (5,3): dict(srcBox=[50.0,0.5,15.5,46.5]),
 (5,4): dict(srcBox=[80.5,0.5,19.0,46.5]),
 (5,5): dict(srcBox=[66.0,0.5,14.5,46.5]),
 (5,6): dict(srcBox=[0.5,47.0,32.5,52.5], size='١ كجم', sizeValue=1.0, sizeUnit='kg',
             unitPrice=109.99, unitBasis='كجم', unitType='وزن'),
 (5,7): dict(srcBox=[33.0,47.0,33.5,52.5]),
 (5,8): dict(srcBox=[66.5,47.0,33.0,52.5]),
 (6,1): dict(srcBox=[0.5,0.5,48.5,47.5]),
 (6,2): dict(srcBox=[50.0,0.5,49.5,47.5]),
 (6,3): dict(srcBox=[0.5,49.0,48.5,50.5], size='٩٠٠ جم', sizeValue=900.0, sizeUnit='g',
             unitPrice=77.77, unitBasis='كجم', unitType='وزن'),
 (6,4): dict(srcBox=[50.0,49.0,49.5,50.5], size='٩٠٠ جم', sizeValue=900.0, sizeUnit='g',
             unitPrice=199.99, unitBasis='كجم', unitType='وزن'),
 (7,1): dict(srcBox=[1.0,1.0,98.0,97.0], size='٤٠٠ جم', sizeValue=400.0, sizeUnit='g',
             unitPrice=52.48, unitBasis='كجم', unitType='وزن'),
 (8,1): dict(srcBox=[0.5,0.5,16.0,34.5]),
 (8,2): dict(srcBox=[16.5,0.5,16.5,34.5]),
 (8,3): dict(srcBox=[33.5,0.5,33.0,34.5]),
 (8,4): dict(srcBox=[0.5,35.0,33.0,31.5]),
 (8,5): dict(srcBox=[33.5,35.0,33.0,31.5], size='٣٠٠ جم', sizeValue=300.0, sizeUnit='g',
             unitPrice=53.30, unitBasis='كجم', unitType='وزن'),
 (8,6): dict(srcBox=[66.8,35.0,33.0,31.5]),
 (8,7): dict(srcBox=[0.5,67.0,33.0,32.5], size='٤٠٠ جم', sizeValue=400.0, sizeUnit='g',
             unitPrice=37.48, unitBasis='كجم', unitType='وزن'),
 (8,8): dict(srcBox=[33.5,67.0,33.0,32.5], size='٩٠٠ جم', sizeValue=900.0, sizeUnit='g',
             unitPrice=111.10, unitBasis='كجم', unitType='وزن'),
 (8,9): dict(srcBox=[66.8,67.0,33.0,32.5]),
 (8,10): dict(srcBox=[66.8,0.5,33.0,34.5]),
 # ص٩ تخطيط ٣×٤ (١٢ كارت، اثنين منهم بديلين) — بوكسات مقاسة بالعين
 (9,1): dict(srcBox=[1.0,0.2,31.5,23.8], size='٥ كيلو', sizeValue=5.0, sizeUnit='kg',
             unitPrice=32.00, unitBasis='كجم', unitType='وزن'),
 (9,2): dict(srcBox=[33.6,0.2,31.7,23.8]),
 (9,3): dict(srcBox=[66.3,0.2,31.7,11.3]),
 (9,4): dict(srcBox=[66.3,11.5,31.7,12.5]),
 (9,5): dict(srcBox=[1.0,24.2,31.5,23.6], size='٣٥٠ جم', sizeValue=350.0, sizeUnit='g',
             unitPrice=28.54, unitBasis='كجم', unitType='وزن'),
 (9,6): dict(srcBox=[33.6,24.2,31.7,11.7], size='٣٠٠ جم'),
 (9,7): dict(srcBox=[33.6,35.9,31.7,11.9]),
 (9,8): dict(srcBox=[66.3,24.2,31.7,23.6]),
 (9,9): dict(srcBox=[1.0,47.9,31.5,24.4]),
 (9,10): dict(srcBox=[33.6,47.9,31.7,24.4]),
 (9,11): dict(srcBox=[66.3,47.9,31.7,24.4], size='١ لتر', sizeValue=1.0, sizeUnit='l',
             unitPrice=14.99, unitBasis='لتر', unitType='حجم'),
 (9,12): dict(srcBox=[1.0,72.6,31.5,26.4], size='٣٠٠ جم', sizeValue=300.0, sizeUnit='g',
             unitPrice=93.30, unitBasis='كجم', unitType='وزن'),
 (9,13): dict(srcBox=[33.6,72.6,31.7,26.4], packCount=3),
 (9,14): dict(srcBox=[66.3,72.6,31.7,26.4], size='٤٠٠ جم', sizeValue=400.0, sizeUnit='g',
             unitPrice=34.98, unitBasis='كجم', unitType='وزن'),
 # ص١٠ تخطيط ٣×٢ (٦ كروت، كارت الزيت ببديلين) — بوكسات مقاسة بالعين
 (10,1): dict(srcBox=[0.8,0.8,31.7,45.2]),
 (10,2): dict(srcBox=[34.2,0.8,31.6,45.2], size='٥٠٠ جم', sizeValue=500.0, sizeUnit='g',
              unitPrice=89.98, unitBasis='كجم', unitType='وزن'),
 (10,3): dict(srcBox=[66.7,0.8,32.9,45.2]),
 (10,4): dict(srcBox=[0.8,47.5,31.7,23.5]),
 (10,5): dict(srcBox=[0.8,71.5,31.7,23.5]),
 (10,6): dict(srcBox=[34.2,47.5,31.6,47.5], size='٥٠٠ جم', sizeValue=500.0, sizeUnit='g',
              unitPrice=69.98, unitBasis='كجم', unitType='وزن'),
 (10,7): dict(srcBox=[66.7,47.5,32.9,47.5], size='٥٠٠ جم', sizeValue=500.0, sizeUnit='g',
              unitPrice=105.98, unitBasis='كجم', unitType='وزن'),
 # ص١١ صفحة ضيقة (كارت فوق كارت) — بوكسات مقاسة بالعين
 (11,1): dict(srcBox=[1.0,0.3,98.0,47.0], size='١ لتر', sizeValue=1.0, sizeUnit='l',
              unitPrice=84.99, unitBasis='لتر', unitType='حجم'),
 (11,2): dict(srcBox=[1.0,48.0,98.0,50.5], size='٣٥٠ جم', sizeValue=350.0, sizeUnit='g',
              unitPrice=134.26, unitBasis='كجم', unitType='وزن'),
 # ص١٢ تخطيط ٤×٤ (١٦ كارت، اتنين ببديلين) — بوكسات مقاسة بالعين
 (12,1): dict(srcBox=[0.5,0.3,24.2,24.2]),
 (12,2): dict(srcBox=[25.3,0.3,24.7,24.2], size='٥ كيلو', sizeValue=5.0, sizeUnit='kg',
              unitPrice=35.00, unitBasis='كجم', unitType='وزن'),
 (12,3): dict(srcBox=[50.7,0.3,24.6,24.2]),
 (12,4): dict(srcBox=[76.0,0.3,23.8,24.2]),
 (12,5): dict(srcBox=[0.5,26.0,24.2,22.3], size='٩٠٠ مل', sizeValue=900.0, sizeUnit='ml',
              unitPrice=13.32, unitBasis='لتر', unitType='حجم'),
 (12,6): dict(srcBox=[25.3,26.0,24.7,22.3], packCount=3),
 (12,7): dict(srcBox=[50.7,26.0,24.6,22.3], packCount=3),
 (12,8): dict(srcBox=[76.0,26.0,23.8,11.0]),
 (12,9): dict(srcBox=[76.0,37.2,23.8,11.1]),
 (12,10): dict(srcBox=[0.5,50.2,24.2,22.7], size='٣٢٠ جم', sizeValue=320.0, sizeUnit='g',
               unitPrice=93.72, unitBasis='كجم', unitType='وزن'),
 (12,11): dict(srcBox=[25.3,50.2,24.7,22.7], size='٥٠٠ جم', sizeValue=500.0, sizeUnit='g',
               unitPrice=69.98, unitBasis='كجم', unitType='وزن'),
 (12,12): dict(srcBox=[50.7,50.2,24.6,22.7]),
 (12,13): dict(srcBox=[76.0,50.2,23.8,22.7]),
 (12,14): dict(srcBox=[0.5,75.8,12.1,23.5]),
 (12,15): dict(srcBox=[12.8,75.8,11.9,23.5]),
 (12,16): dict(srcBox=[25.3,75.8,24.7,23.5], packCount=3),
 (12,17): dict(srcBox=[50.7,75.8,24.6,23.5], size='٤٠٠ جم', sizeValue=400.0, sizeUnit='g',
               unitPrice=62.48, unitBasis='كجم', unitType='وزن'),
 (12,18): dict(srcBox=[76.0,75.8,23.8,23.5], size='١٨٠ جم', sizeValue=180.0, sizeUnit='g',
               unitPrice=388.83, unitBasis='كجم', unitType='وزن'),
 # ص١٣ تخطيط ٤×٤ (١٦ كارت، ٣ كروت ببديلين) — بوكسات مقاسة بالعين
 (13,1): dict(srcBox=[0.5,0.5,24.5,24.0], size='٥٠٠ جم', sizeValue=500.0, sizeUnit='g',
              unitPrice=169.98, unitBasis='كجم', unitType='وزن'),
 (13,2): dict(srcBox=[25.0,0.5,25.1,24.0], size='٥٠٠ جم', sizeValue=500.0, sizeUnit='g',
              unitPrice=119.98, unitBasis='كجم', unitType='وزن'),
 (13,3): dict(srcBox=[50.1,0.5,25.0,24.0], size='٥٠٠ جم', sizeValue=500.0, sizeUnit='g',
              unitPrice=129.98, unitBasis='كجم', unitType='وزن'),
 (13,4): dict(srcBox=[75.1,0.5,24.6,24.0]),
 (13,5): dict(srcBox=[0.5,24.6,24.5,12.4], size='٤٠٠ جم', sizeValue=400.0, sizeUnit='g',
              unitPrice=58.75, unitBasis='كجم', unitType='وزن'),
 (13,6): dict(srcBox=[0.5,37.1,24.5,12.9], size='٥٥٠ جم', sizeValue=550.0, sizeUnit='g',
              unitPrice=68.18, unitBasis='كجم', unitType='وزن'),
 (13,7): dict(srcBox=[25.0,24.6,25.1,25.4], size='٤٠٠ جم', sizeValue=400.0, sizeUnit='g',
              unitPrice=387.48, unitBasis='كجم', unitType='وزن'),
 (13,8): dict(srcBox=[50.1,24.6,25.0,25.4], size='٤٠٠ جم', sizeValue=400.0, sizeUnit='g',
              unitPrice=412.48, unitBasis='كجم', unitType='وزن'),
 (13,9): dict(srcBox=[75.1,24.6,24.6,12.4], size='١٠٠ جم', sizeValue=100.0, sizeUnit='g',
              unitPrice=109.90, unitBasis='كجم', unitType='وزن'),
 (13,10): dict(srcBox=[75.1,37.1,24.6,12.9], size='٥٠٠ جم', sizeValue=500.0, sizeUnit='g',
               unitPrice=49.98, unitBasis='كجم', unitType='وزن'),
 (13,11): dict(srcBox=[0.5,50.0,24.5,12.5], size='٤٠٠ جم', sizeValue=400.0, sizeUnit='g',
               unitPrice=149.98, unitBasis='كجم', unitType='وزن'),
 (13,12): dict(srcBox=[0.5,62.6,24.5,12.4], size='٩٠٠ جم', sizeValue=900.0, sizeUnit='g',
               unitPrice=116.66, unitBasis='كجم', unitType='وزن'),
 (13,13): dict(srcBox=[25.0,50.0,25.1,25.0], size='٥٥٠ جم', sizeValue=550.0, sizeUnit='g',
               unitPrice=136.35, unitBasis='كجم', unitType='وزن'),
 (13,14): dict(srcBox=[50.1,50.0,25.0,25.0]),
 (13,15): dict(srcBox=[75.1,50.0,24.6,25.0]),
 (13,16): dict(srcBox=[0.5,75.0,24.5,24.8], packCount=15),
 (13,17): dict(srcBox=[25.0,75.0,25.1,24.8], size='١٩٠ جم', sizeValue=190.0, sizeUnit='g',
               unitPrice=1394.68, unitBasis='كجم', unitType='وزن'),
 (13,18): dict(srcBox=[50.1,75.0,25.0,24.8], size='٢٠٠ جم', sizeValue=200.0, sizeUnit='g',
               unitPrice=324.95, unitBasis='كجم', unitType='وزن'),
 (13,19): dict(srcBox=[75.1,75.0,24.6,24.8], packCount=25),
 # ص١٤ تخطيط ٣×٤ (١٢ كارت، ٣ كروت ببديلين) — بوكسات مقاسة بالعين
 (14,1): dict(srcBox=[0.5,0.5,32.7,20.0], size='٣٠٠ جم', sizeValue=300.0, sizeUnit='g',
              unitPrice=61.67, unitBasis='كجم', unitType='وزن'),
 (14,2): dict(srcBox=[33.6,0.5,16.5,20.0]),
 (14,3): dict(srcBox=[50.3,0.5,16.4,20.0]),
 (14,4): dict(srcBox=[67.0,0.5,32.5,20.0], size='٧٠ جم', sizeValue=70.0, sizeUnit='g',
              unitPrice=142.71, unitBasis='كجم', unitType='وزن'),
 (14,5): dict(srcBox=[0.5,20.8,32.7,20.2], size='٩٠٠ جم', sizeValue=900.0, sizeUnit='g',
              unitPrice=138.88, unitBasis='كجم', unitType='وزن'),
 (14,6): dict(srcBox=[33.6,20.8,32.7,20.2]),
 (14,7): dict(srcBox=[67.0,20.8,32.5,20.2]),
 (14,8): dict(srcBox=[0.5,41.4,32.7,21.4], packCount=10),
 (14,9): dict(srcBox=[33.6,41.4,32.7,21.4], packCount=10),
 (14,10): dict(srcBox=[67.0,41.4,32.5,21.4], packCount=10),
 (14,11): dict(srcBox=[0.5,70.8,32.7,8.5], packCount=20),
 (14,12): dict(srcBox=[0.5,79.5,32.7,7.4], packCount=50),
 (14,13): dict(srcBox=[0.5,86.9,32.7,8.7], packCount=100),
 (14,14): dict(srcBox=[33.6,70.8,32.7,8.5], packCount=20),
 (14,15): dict(srcBox=[33.6,82.4,32.7,8.2], packCount=20),
 (14,16): dict(srcBox=[67.0,63.2,32.5,32.4], packCount=20),
}

COLS = [(0.5, 23.8), (24.6, 24.5), (49.8, 24.3), (74.6, 24.8)]
ROWS = [(0.5, 31.8), (33.0, 32.5), (66.0, 33.5)]

def box(page, idx):
    if 'srcBox' in OVR.get((page, idx), {}):
        return OVR[(page, idx)]['srcBox']
    c = (idx - 1) % 4; r = (idx - 1) // 4
    if r >= len(ROWS) or c >= len(COLS):
        return None
    x, w = COLS[c]; y, h = ROWS[r]
    return [x, y, w, h]

def build():
    out = []
    for (page, idx) in sorted(P):
        name, price, old, cat, size, pdisc = P[(page, idx)]
        r = OrderedDict()
        r['store'] = STORE; r['name'] = name
        r['price'] = float(price); r['oldPrice'] = float(old) if old else None
        r['startDate'] = START; r['endDate'] = END; r['dateText'] = DATE_TEXT
        r['endType'] = 'date'; r['category'] = cat; r['image'] = ''
        r['size'] = size; r['alsoAt'] = []
        r['srcPage'] = '%s/p%02d' % (DIR, page); r['flyerFile'] = '%s/p%02d.jpg' % (DIR, page)
        r['srcBox'] = box(page, idx); r['pageNo'] = page; r['srcWeb'] = URL
        r['id'] = 'he-xmas-p%02d-%02d' % (page, idx)
        r['flyer'] = 'new-year-christmas-offers'
        r['namePrinted'] = ''
        r['printedDiscount'] = pdisc
        r['printedSavings'] = None
        r['packCount'] = None; r['unitPrice'] = None
        r['discountCalc'] = round((old - price) * 100.0 / old, 1) if old else None
        for k, v in OVR.get((page, idx), {}).items():
            r[k] = v
        out.append(r)
    return out

if __name__ == '__main__':
    rows = build()
    if '--apply' in sys.argv:
        p = os.path.join(HERE, 'offers.json'); data = json.load(open(p, encoding='utf-8'))
        data = [o for o in data if not str(o.get('id', '')).startswith('he-xmas-')] + rows
        open(p, 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied', len(rows), 'total', len(data))
    else:
        print('rows', len(rows))
        for r in rows: print(r['id'], r['name'], r['price'], r['oldPrice'], r['discountCalc'], r['srcBox'])
