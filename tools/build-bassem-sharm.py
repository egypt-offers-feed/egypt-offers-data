#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""باسم ماركت — عروض شرم الشيخ (٣٤ صفحة) ٣١ ديسمبر ٢٠٢٦ → ١٧ يناير ٢٠٢٧.
ص١–ص٢ غلاف. من ص٣: شبكة ٣ أعمدة × ٢ صفوف = ٦ كروت، السعر في تاج أزرق فوق شمال الكارت
والاسم الإنجليزي في شريط أحمر تحته. مفيش سعر قديم ولا بادج نسبة مطبوع.
--apply يضيف الجديد بس (مفيش full replacement)."""
import json, sys

DIR = 'magazines/bassem-market/sharm-el-sheikh-offers'
WEB = 'https://www.wowdeals.me/eg/bassem-market/catalogs/sharm-el-sheikh-offers'
START, END = '2026-12-31', '2027-01-17'
DATETEXT = 'من ٣١ ديسمبر ٢٠٢٦ حتى ١٧ يناير ٢٠٢٧'
FLYER = 'عروض شرم الشيخ — باسم ماركت'
CAT = 'بقالة'

# (page, idx, name, namePrinted, size, sizeValue, sizeUnit, unitBasis, unitType, pack,
#  price, old, badge, box[x,y,w,h], note)
P = [
 # ص٣ — ورقيات (٦ صفوف)
 (3, 1, 'ألويز بروتكت بلس فوط إكسترا لونج ١٦ فوطة', 'Always Protect Plus Extra Long Pads (16 pads)', '١٦ فوطة', None, None, None, None, 16,
  49.90, None, None, [1, 31, 32, 29], 'الطباعة: Always Protect Plus Extra Long Pads (16 pads) — العلبة مكتوب عليها «+١ فوطة مجانًا» — بدون سعر قديم مطبوع'),
 (3, 2, 'ألويز ماكسي فوط ١٦ فوطة', 'Always Maxi Pads (16 pads)', '١٦ فوطة', None, None, None, None, 16,
  45.90, None, None, [34, 31, 32, 29], 'الطباعة: Always Maxi Pads (16 pads) — Value Pack 3in1'),
 (3, 3, 'ألويز بروتكت بلس فوط إكسترا لونج ١٤ فوطة', 'Always Protect Plus Extra Long Pads (14 pads)', '١٤ فوطة', None, None, None, None, 14,
  45.90, None, None, [67, 31, 32, 29], 'الطباعة: Always Protect Plus Extra Long Pads (14 pads)'),
 (3, 4, 'ألويز إكسترا لونج إكسترا بروتكت ٧ فوط', 'Always Extra Long Extra Protect Pads (7 pads)', '٧ فوط', None, None, None, None, 7,
  34.90, None, None, [1, 60, 32, 29], 'الطباعة: Always Extra Long Extra Protect Pads (7 pads)'),
 (3, 5, 'ألويز ألترا ثين لونج ١٦ فوطة', 'Always Ultra Thin Long Paads (16 pads)', '١٦ فوطة', None, None, None, None, 16,
  45.90, None, None, [34, 60, 32, 29], 'الطباعة: Always Ultra Thin Long Paads (16 pads) — العلبة مكتوب عليها «2+ FREE PADS» — العدّاد المطبوع ١٦'),
 (3, 6, 'ألويز جامبو لونج ٢٤ فوطة', 'Always Jumbo Long Pads (24 pads)', '٢٤ فوطة', None, None, None, None, 24,
  77.90, None, None, [67, 60, 32, 29], 'الطباعة: Always Jumbo Long Pads (24 pads)'), (4, 1, 'لوكر ويفر ١٢٥ جم', 'Loacker Wafer 125 gm', '١٢٥ جم', 125, 'g', 'كجم', 'وزن', 1,
  164.9, None, None, [1, 22, 30, 24], 'الطباعة: Loacker Wafer 125 gm — الكارت فيه ٣ عبوات (كوادراتيني) — بدون سعر قديم مطبوع'),
 (4, 2, 'لوكر ويفر ١٠٠ جم', 'Loacker Wafer 100 gm', '١٠٠ جم', 100, 'g', 'كجم', 'وزن', 1,
  229.9, None, None, [33, 22, 30, 24], 'الطباعة: Loacker Wafer 100 gm — السعر المطبوع ٢٢٩٫٩٠ على ١٠٠ جم (أعلى من الـ١٧٥ جم على نفس الصفحة) — مسجل زي ما هو مطبوع'),
 (4, 3, 'لوكر ويفر ١٧٥ جم', 'Loacker Wafer 175 gm', '١٧٥ جم', 175, 'g', 'كجم', 'وزن', 1,
  189.9, None, None, [65, 22, 30, 24], 'الطباعة: Loacker Wafer 175 gm — الكارت فيه نابوليتانر + فانيلا (اختيار)'),
 (4, 4, 'باهلسن هيت كاكاو بسكويت ٢٢٠ جم', 'Bahlsen Hit Cocoa Biscuits 220 gm', '٢٢٠ جم', 220, 'g', 'كجم', 'وزن', 1,
  171.9, None, None, [1, 49, 30, 24], 'الطباعة: Bahlsen Hit Cocoa Biscuits 220 gm'),
 (4, 5, 'تورن ويفر ٥٥ جم', 'Toren Wafers 55 gm', '٥٥ جم', 55, 'g', 'كجم', 'وزن', 1,
  14.9, None, None, [33, 49, 30, 24], 'الطباعة: Toren Wafers 55 gm — الكارت فيه نوعين (فانيليا/شيكولاتة)'),
 (4, 6, 'باهلسن لايبنيز زو بسكويت ١٠٠ جم', 'Bahlsen Leibniz Zoo Biscuits 100 gm', '١٠٠ جم', 100, 'g', 'كجم', 'وزن', 1,
  129.9, None, None, [65, 49, 30, 24], 'الطباعة: Bahlsen Leibniz Zoo Biscuits 100 gm'),
 (4, 7, 'بيسكاتو جولي بسكويت ١٢٠ جم', 'Biscato Jolly Biscuits 120 gm', '١٢٠ جم', 120, 'g', 'كجم', 'وزن', 1,
  23.9, None, None, [1, 75, 30, 24], 'الطباعة: Biscato Jolly Biscuits 120 gm'),
 (4, 8, 'ديمة ديجستيف شوفان بسكويت ١٣٠ جم', 'Deemah Digestive Oat Biscuits 130 gm', '١٣٠ جم', 130, 'g', 'كجم', 'وزن', 1,
  27.9, None, None, [33, 75, 30, 24], 'الطباعة: Deemah Digestive Oat Biscuits 130 gm'),
 (4, 9, 'ماكفيتيز ديجستيف ثينز بسكويت ١٥٠ جم', "McVitie's Digestive Thins Biscuits 150 gm", '١٥٠ جم', 150, 'g', 'كجم', 'وزن', 1,
  79.9, None, None, [65, 75, 30, 24], "الطباعة: McVitie's Digestive Thins Biscuits 150 gm — الكارت فيه نوعين (شيكولاتة/بالشيكولاتة)"),
 (5, 1, 'سانت دالفور مربى ٢٨٤ جم (نكهات مشكلة)', 'St Dalfour Jam 284 gm (Assorted Flavors)', '٢٨٤ جم', 284, 'g', 'كجم', 'وزن', 1,
  239.9, None, None, [1, 22, 30, 24], 'الطباعة: St Dalfour Jam 284 gm (Assorted Flavors) — الكارت فيه ٣ نكهات (اختيار)'),
 (5, 2, 'هيرو ديليشيا لايت مربى ٣٢٠ جم', 'Hero Delicia Lite Jam 320 gm', '٣٢٠ جم', 320, 'g', 'كجم', 'وزن', 1,
  93.9, None, None, [33, 22, 30, 24], 'الطباعة: Hero Delicia Lite Jam 320 gm — الكارت فيه نوعين (فراولة/مشمش)'),
 (5, 3, 'فيتراك مربى ٤٣٠ جم', 'Vitrac Jam 430 gm (Black Cherries - Raspberries - Blueberries)', '٤٣٠ جم', 430, 'g', 'كجم', 'وزن', 1,
  56.9, None, None, [65, 22, 30, 24], 'الطباعة: Vitrac Jam 430 gm — كرز أسود/توت/بلوبيري (اختيار)'),
 (5, 4, 'حلواني إخوان حلاوة بالفستق ٢٥٠ جم', 'Halwani Bros Halva W/ Pistachios 250 gm', '٢٥٠ جم', 250, 'g', 'كجم', 'وزن', 1,
  89.9, None, None, [1, 49, 30, 24], 'الطباعة: Halwani Bros Halva W/ Pistachios 250 gm'),
 (5, 5, 'لولا سويتس الأحفاد حلاوة سادة ٥٠٠ جم', 'Lola Sweets Al Ahfad Premium Plain Halva 500 gm', '٥٠٠ جم', 500, 'g', 'كجم', 'وزن', 1,
  61.9, None, None, [33, 49, 30, 24], 'الطباعة: Lola Sweets Al Ahfad Premium Plain Halva 500 gm'),
 (5, 6, 'البوادي حلاوة شيكولاتة ٣٤٥ جم', 'El Bawadi Chocolate Halva 345 gm', '٣٤٥ جم', 345, 'g', 'كجم', 'وزن', 1,
  54.9, None, None, [65, 49, 30, 24], 'الطباعة: El Bawadi Chocolate Halva 345 gm'),
 (5, 7, 'أمعق عسل بالشمع ٥٠٠ جم', 'Aamaq Honey Comb 500 gm', '٥٠٠ جم', 500, 'g', 'كجم', 'وزن', 1,
  123.9, None, None, [1, 75, 30, 24], 'الطباعة: Aamaq Honey Comb 500 gm'),
 (5, 8, 'امتنان عسل نوارة البرسيم ٢٥٠ جم', 'Imtenan Honey 250 gm', '٢٥٠ جم', 250, 'g', 'كجم', 'وزن', 1,
  71.9, None, None, [33, 75, 30, 24], 'الطباعة: Imtenan Honey 250 gm'),
 (5, 9, 'البدوان عسل أسود ٤٥٠ جم', 'Al Badran Molasses 450 gm', '٤٥٠ جم', 450, 'g', 'كجم', 'وزن', 1,
  28.9, None, None, [65, 75, 30, 24], 'الطباعة: Al Badran Molasses 450 gm'), (6, 1, 'تاميما سردين (خفيف/حار) ١٢٥ جم', 'Tamima Sardines (Mild / Spicy) 125 gm', '١٢٥ جم', 125, 'g', 'كجم', 'وزن', 1,
  53.9, None, None, [1, 22, 30, 24], 'الطباعة: Tamima Sardines (Mild / Spicy) 125 gm'),
 (6, 2, 'فيشرمان سلمون مقطع ١٧٠ جم', 'Fisherman Sliced Salmon 170 gm', '١٧٠ جم', 170, 'g', 'كجم', 'وزن', 1,
  179.9, None, None, [33, 22, 30, 24], 'الطباعة: Fisherman Sliced Salmon 170 gm'),
 (6, 3, 'ستورمور كرات سلمون ٢١٠ جم', 'Stormur Salmon Fish Balls 210 gm', '٢١٠ جم', 210, 'g', 'كجم', 'وزن', 1,
  111.9, None, None, [65, 22, 30, 24], 'الطباعة: Stormur Salmon Fish Balls 210 gm'),
 (6, 4, 'كاليفورنيا جاردنز حمص بالطحينة ٣٣٠ جم', 'California Gardens Chickpeas W/ Tahini Sauce 330 gm', '٣٣٠ جم', 330, 'g', 'كجم', 'وزن', 1,
  42.9, None, None, [1, 49, 30, 24], 'الطباعة: California Gardens Chickpeas W/ Tahini Sauce 330 gm'),
 (6, 5, 'كوين بيبي كورن في محلول ملح ٤٢٥ جم', 'Queen Baby Corn In Brine 425 gm', '٤٢٥ جم', 425, 'g', 'كجم', 'وزن', 1,
  83.9, None, None, [33, 49, 30, 24], 'الطباعة: Queen Baby Corn In Brine 425 gm'),
 (6, 6, 'التحية ذرة حلوة', 'Altahya Sweet Corn', '', None, None, None, None, 1,
  74.9, None, None, [65, 49, 30, 24], 'الطباعة: Altahya Sweet Corn — الوزن مش مطبوع على الكارت ولا على العلبة → مقاس فاضي'),
 (6, 7, 'كاليفورنيا جاردنز فول سادة ٤٠٠ جم', 'California Gardens Plain Fava Beans 400 gm', '٤٠٠ جم', 400, 'g', 'كجم', 'وزن', 1,
  22.9, None, None, [1, 75, 30, 24], 'الطباعة: California Gardens Plain Fava Beans 400 gm'),
 (6, 8, 'كاليفورنيا جاردنز فول ٤٠٠ جم (وصفات متنوعة)', 'California Gardens Fava Beans 400 gm (Assorted Recipes)', '٤٠٠ جم', 400, 'g', 'كجم', 'وزن', 1,
  29.9, None, None, [33, 75, 30, 24], 'الطباعة: California Gardens Fava Beans 400 gm (Assorted Recipes) — الكارت فيه نوعين (مصري/لبناني)'),
 (6, 9, 'داريا فاصوليا حمراء ٤٠٠ جم', 'Daria Red Kidney Beans 400 gm', '٤٠٠ جم', 400, 'g', 'كجم', 'وزن', 1,
  33.9, None, None, [65, 75, 30, 24], 'الطباعة: Daria Red Kidney Beans 400 gm'),
 (7, 1, 'داريا أرز بسمتي ١ كجم (بني/أبيض/جولد)', 'Daria Basmati Rice (Brown - White - Gold) 1 Kg', '١ كجم', 1000, 'g', 'كجم', 'وزن', 1,
  114.9, None, None, [1, 22, 30, 24], 'الطباعة: Daria Basmati Rice (Brown - White - Gold) 1 Kg — الكارت فيه ٣ أنواع (اختيار)'),
 (7, 2, 'الدوحة أرز ياسمين ١ كجم', 'Al Doha Jasmine Rice 1 Kg', '١ كجم', 1000, 'g', 'كجم', 'وزن', 1,
  149.9, None, None, [33, 22, 30, 24], 'الطباعة: Al Doha Jasmine Rice 1 Kg'),
 (7, 3, 'ريتش لاند أرز مصري ١ كجم', 'Rich Land Egyptian Rice 1 Kg', '١ كجم', 1000, 'g', 'كجم', 'وزن', 1,
  34.9, None, None, [65, 22, 30, 24], 'الطباعة: Rich Land Egyptian Rice 1 Kg'),
 (7, 4, 'جرانورو مكرونة ٤٠٠ جم (سباجيتي/تالياتيلي)', 'Granoro Pasta 400 gm ( Spaghetti - Tagliatelle)', '٤٠٠ جم', 400, 'g', 'كجم', 'وزن', 1,
  78.9, None, None, [1, 49, 30, 24], 'الطباعة: Granoro Pasta 400 gm (Spaghetti - Tagliatelle) — الكارت فيه نوعين (اختيار)'),
 (7, 5, 'ريجينا مكرونة ٤٠٠ جم', 'Regina Pasta 400 gm', '٤٠٠ جم', 400, 'g', 'كجم', 'وزن', 1,
  24.9, None, None, [33, 49, 30, 24], 'الطباعة: Regina Pasta 400 gm — الكارت فيه ٤ أشكال (اختيار)'),
 (7, 6, 'اندومي جمبو ١٠٠ جم (نكهات مشكلة)', 'Indomie Jumbo 100 gm (Assorted Flavors)', '١٠٠ جم', 100, 'g', 'كجم', 'وزن', 1,
  8.9, None, None, [65, 49, 30, 24], 'الطباعة: Indomie Jumbo 100 gm (Assorted Flavors) — الكارت فيه أكتر من نكهة (اختيار)'),
 (7, 7, 'عزيمة عدس بني ٤٠٠ جم', 'Azima Brown Lentils 400 gm', '٤٠٠ جم', 400, 'g', 'كجم', 'وزن', 1,
  34.9, None, None, [1, 75, 30, 24], 'الطباعة: Azima Brown Lentils 400 gm'),
 (7, 8, 'رينا فاصوليا بيضاء ٥٠٠ جم', 'Rina Navy Beans 500 gm', '٥٠٠ جم', 500, 'g', 'كجم', 'وزن', 1,
  83.9, None, None, [33, 75, 30, 24], 'الطباعة: Rina Navy Beans 500 gm'),
 (7, 9, 'الأدهم فريكة ٥٠٠ جم', 'Al Adham Freekah 500 gm', '٥٠٠ جم', 500, 'g', 'كجم', 'وزن', 1,
  19.9, None, None, [65, 75, 30, 24], 'الطباعة: Al Adham Freekah 500 gm'), (8, 1, 'بيتي كروكر خليط كيك ٣٦٠ جم (نكهات مشكلة)', 'Betty Crocker Cake Mix 360 gm (Assorted Flavors)', '٣٦٠ جم', 360, 'g', 'كجم', 'وزن', 1,
  128.9, None, None, [1, 22, 30, 24], 'الطباعة: Betty Crocker Cake Mix 360 gm (Assorted Flavors) — الكارت فيه أكتر من نكهة (اختيار)'),
 (8, 2, 'دريم خليط كيك مولتن ٤٠٠ جم', 'Dreem Molten Cake Mix 400 gm', '٤٠٠ جم', 400, 'g', 'كجم', 'وزن', 1,
  89.9, None, None, [33, 22, 30, 24], 'الطباعة: Dreem Molten Cake Mix 400 gm'),
 (8, 3, 'دريم خليط كيك فانيلا سفنج ٤٠٠ جم', 'Dreem Vanilla Sponge Cake Mix 400 gm', '٤٠٠ جم', 400, 'g', 'كجم', 'وزن', 1,
  62.9, None, None, [65, 22, 30, 24], 'الطباعة: Dreem Vanilla Sponge Cake Mix 400 gm'),
 (8, 4, 'دريم خليط كيك مافن ٤٠٠ جم', 'Dreem Muffin Cake Mix 400 gm', '٤٠٠ جم', 400, 'g', 'كجم', 'وزن', 1,
  81.9, None, None, [1, 49, 30, 24], 'الطباعة: Dreem Muffin Cake Mix 400 gm'),
 (8, 5, 'كوكس جيلي بنكهات ٧٠ جم (نكهات مشكلة)', "Cook's Flavored Jelly 70 gm (Assorted Flavors)", '٧٠ جم', 70, 'g', 'كجم', 'وزن', 1,
  12.9, None, None, [33, 49, 30, 24], "الطباعة: Cook's Flavored Jelly 70 gm (Assorted Flavors) — الكارت فيه أكتر من نكهة (اختيار)"),
 (8, 6, 'الذوق نشا ذرة ٤٠٠ جم', 'Al Zawak Corn Starch 400 gm', '٤٠٠ جم', 400, 'g', 'كجم', 'وزن', 1,
  28.9, None, None, [65, 49, 30, 24], 'الطباعة: Al Zawak Corn Starch 400 gm'),
 (8, 7, 'سولي دقيق سمولينا ١ كجم', 'Solie Semolina Flour 1 Kg', '١ كجم', 1000, 'g', 'كجم', 'وزن', 1,
  38.9, None, None, [1, 75, 30, 24], 'الطباعة: Solie Semolina Flour 1 Kg'),
 (8, 8, 'سولي دقيق ذرة أصفر ١ كجم', 'Solie Yellow Corn Flour 1 Kg', '١ كجم', 1000, 'g', 'كجم', 'وزن', 1,
  38.9, None, None, [33, 75, 30, 24], 'الطباعة: Solie Yellow Corn Flour 1 Kg'),
 (8, 9, 'عزيمة دقيق ١ كجم', 'Azima Flour 1 Kg', '١ كجم', 1000, 'g', 'كجم', 'وزن', 1,
  25.9, None, None, [65, 75, 30, 24], 'الطباعة: Azima Flour 1 Kg'), (9, 1, 'كيري جبنة قابلة للدهن ٥٠٠ جم', 'Kiri Spreadable Cheese 500 gm', '٥٠٠ جم', 500, 'g', 'كجم', 'وزن', 1,
  284.9, None, None, [1, 22, 30, 24], 'الطباعة: Kiri Spreadable Cheese 500 gm'),
 (9, 2, 'كيري جبنة يوناني قابلة للدهن ٣٥٠ جم', 'Kiri Greek Spreadable Cheese 350 gm', '٣٥٠ جم', 350, 'g', 'كجم', 'وزن', 1,
  222.9, None, None, [33, 22, 30, 24], 'الطباعة: Kiri Greek Spreadable Cheese 350 gm'),
 (9, 3, 'دومتي جبنة كريمي قابلة للدهن ٢٢٠ جم', 'Domty Creamy Spreadable Cheese 220 gm', '٢٢٠ جم', 220, 'g', 'كجم', 'وزن', 1,
  66.9, None, None, [65, 22, 30, 24], 'الطباعة: Domty Creamy Spreadable Cheese 220 gm — الكارت فيه أكتر من عبوة/نوع (اختيار)'),
 (9, 4, 'كاتيلو جبنة دمياط ٢٥٠ جم', 'Katilo Domiat Chesse 250 gm', '٢٥٠ جم', 250, 'g', 'كجم', 'وزن', 1,
  85.9, None, None, [1, 49, 30, 24], 'الطباعة: Katilo Domiat Chesse 250 gm'),
 (9, 5, 'بريزيدنت جبنة قابلة للدهن ٢٤٠ جم', 'President Spreadable Cheese 240 gm', '٢٤٠ جم', 240, 'g', 'كجم', 'وزن', 1,
  167.9, None, None, [33, 49, 30, 24], 'الطباعة: President Spreadable Cheese 240 gm — الكارت فيه نوعين (اختيار)'),
 (9, 6, 'كيري جبنة مربعات ١٢ قطعة', 'Kiri Spreadable Cheese Squares (12 pieces)', '١٢ قطعة', None, None, None, None, 12,
  146.9, None, None, [65, 49, 30, 24], 'الطباعة: Kiri Spreadable Cheese Squares (12 pieces) — الوزن مش مطبوع'),
 (9, 7, 'لافاش كي ري جبنة مثلثات ١٦ قطعة', 'La Vache Qui Rit Spreadable Cheese Triangles (16 pieces)', '١٦ قطعة', None, None, None, None, 16,
  116.9, None, None, [1, 75, 30, 24], 'الطباعة: La Vache Qui Rit Spreadable Cheese Triangles (16 pieces) — الوزن مش مطبوع'),
 (9, 8, 'دومتي جبنة فيتا ٥٠٠ جم (نكهات مشكلة)', 'Domty Feta Cheese 500 gm (Assorted Flavors)', '٥٠٠ جم', 500, 'g', 'كجم', 'وزن', 1,
  34.9, None, None, [33, 75, 30, 24], 'الطباعة: Domty Feta Cheese 500 gm (Assorted Flavors) — الكارت فيه أكتر من نكهة (اختيار)'),
 (9, 9, 'عبور لاند جبنة فيتا ٢٥٠ جم (نكهات مشكلة)', 'Obour Land Feta Cheese 250 gm (Assorted Flavors)', '٢٥٠ جم', 250, 'g', 'كجم', 'وزن', 1,
  26.9, None, None, [65, 75, 30, 24], 'الطباعة: Obour Land Feta Cheese 250 gm (Assorted Flavors)'),
 (10, 1, 'شيدر جبنة ٢٠٠ جم', 'Cheddar Cheese 200 gm', '٢٠٠ جم', 200, 'g', 'كجم', 'وزن', 1,
  79.9, None, None, [1, 22, 30, 24], 'الطباعة: Cheddar Cheese 200 gm'),
 (10, 2, 'شيدر أمريكان ريد جبنة ٢٠٠ جم', 'Cheddar American Red Cheese 200 gm', '٢٠٠ جم', 200, 'g', 'كجم', 'وزن', 1,
  75.9, None, None, [33, 22, 30, 24], 'الطباعة: Cheddar American Red Cheese 200 gm'),
 (10, 3, 'إيدام جبنة بالثوم والأعشاب', 'Edam Cheese 200 gm W/ Garlic & Herbs 225 gm', '', None, None, None, None, 1,
  81.9, None, None, [65, 22, 30, 24], 'الطباعة: Edam Cheese 200 gm W/ Garlic & Herbs 225 gm — مقاسين مطبوعين على نفس الكارت (٢٠٠ جم و٢٢٥ جم) → غامض → مقاس فاضي وبدون سعر وحدة'),
 (10, 4, 'إيمنتال هولندي جبنة ٢٠٠ جم', 'Emmental Holland Cheese 200 gm', '٢٠٠ جم', 200, 'g', 'كجم', 'وزن', 1,
  111.9, None, None, [1, 49, 30, 24], 'الطباعة: Emmental Holland Cheese 200 gm'),
 (10, 5, 'جودة جبنة بالكمون ٢٠٠ جم', 'Gouda Cheese W/ Cumin 200 gm', '٢٠٠ جم', 200, 'g', 'كجم', 'وزن', 1,
  89.9, None, None, [33, 49, 30, 24], 'الطباعة: Gouda Cheese W/ Cumin 200 gm'),
 (10, 6, 'كاتيلو جبنة رومي ٢٠٠ جم', 'Katilo Roumy Cheese 200 gm', '٢٠٠ جم', 200, 'g', 'كجم', 'وزن', 1,
  87.9, None, None, [65, 49, 30, 24], 'الطباعة: Katilo Roumy Cheese 200 gm'),
 (10, 7, 'كاتيلو جبنة بيضاء قليلة الملح ٢٠٠ جم', 'Katilo Low Salt White Cheese 200 gm', '٢٠٠ جم', 200, 'g', 'كجم', 'وزن', 1,
  33.9, None, None, [1, 75, 30, 24], 'الطباعة: Katilo Low Salt White Cheese 200 gm'),
 (10, 8, 'جبنة قريش ٢٠٠ جم', 'Cottage Cheese 200 gm', '٢٠٠ جم', 200, 'g', 'كجم', 'وزن', 1,
  25.9, None, None, [33, 75, 30, 24], 'الطباعة: Cottage Cheese 200 gm'),
 (10, 9, 'براميلي جبنة بيضاء ٢٠٠ جم', 'Baramily White Cheese 200 gm', '٢٠٠ جم', 200, 'g', 'كجم', 'وزن', 1,
  39.9, None, None, [65, 75, 30, 24], 'الطباعة: Baramily White Cheese 200 gm'), (11, 1, 'كاجو محمص ١٧٥ جم', 'Roasted Cashews 175 gm', '١٧٥ جم', 175, 'g', 'كجم', 'وزن', 1,
  185.9, None, None, [1, 22, 30, 24], 'الطباعة: «…Jo Roasted Cashews 175 gm» — أول كلمة في الاسم مقطوعة عند حرف الكارت فاتشالت، الباقي مقروء'),
 (11, 2, 'رويال ميكس مكسرات ١٥٠ جم', 'Royal Mixed Nuts 150 gm', '١٥٠ جم', 150, 'g', 'كجم', 'وزن', 1,
  139.9, None, None, [33, 22, 30, 24], 'الطباعة: Royal Mixed Nuts 150 gm'),
 (11, 3, 'ستار فستق ١٥٠ جم', 'Star Pistachio 150 gm', '١٥٠ جم', 150, 'g', 'كجم', 'وزن', 1,
  185.9, None, None, [65, 22, 30, 24], 'الطباعة: Star Pistachio 150 gm'),
 (11, 4, 'برينجلز شيبس ١٦٥ جم (نكهات مشكلة)', 'Pringles 165 gm (Assorted Flavors)', '١٦٥ جم', 165, 'g', 'كجم', 'وزن', 1,
  129.9, None, None, [1, 49, 30, 24], 'الطباعة: Pringles 165 gm (Assorted Flavors) — الكارت فيه ٤ علب نكهات (اختيار)'),
 (11, 5, 'فريما سناكس ٧٥ جم', "Freyma's Snacks 75 gm", '٧٥ جم', 75, 'g', 'كجم', 'وزن', 1,
  53.9, None, None, [33, 49, 30, 24], "الطباعة: Freyma's Snacks 75 gm — الكارت فيه أكتر من كيس (اختيار)"),
 (11, 6, 'بونكي رينجز ٦٠ جم (نكهات مشكلة)', 'Ponky Rings 60 gm (Assorted Flavors)', '٦٠ جم', 60, 'g', 'كجم', 'وزن', 1,
  14.9, None, None, [65, 49, 30, 24], 'الطباعة: Ponky Rings 60 gm (Assorted Flavors)'),
 (11, 7, 'بينتس أوريجينال سولتد فول سوداني ٣٢٠ جم', 'Peanuts Original Salted Peanuts 320 gm', '٣٢٠ جم', 320, 'g', 'كجم', 'وزن', 1,
  73.9, None, None, [1, 75, 30, 24], 'الطباعة: Peanuts Original Salted Peanuts 320 gm'),
 (11, 8, 'تايجر إكسيلانس شيبس بطاطس ٥٥ جم', 'Tiger Excellence Potato Chips 55 gm', '٥٥ جم', 55, 'g', 'كجم', 'وزن', 1,
  14.9, None, None, [33, 75, 30, 24], 'الطباعة: Tiger Excellence Potato Chips 55 gm — الكارت فيه ٣ نكهات (اختيار)'),
 (11, 9, 'راو كيتل كوكد شيبس بطاطس ٦٠ جم (نكهات مشكلة)', 'Raw Kettle Cooked Potato Chips 60 gm (Assorted Flavors)', '٦٠ جم', 60, 'g', 'كجم', 'وزن', 1,
  15.9, None, None, [65, 75, 30, 24], 'الطباعة: Raw Kettle Cooked Potato Chips 60 gm (Assorted Flavors)'),
 (12, 1, 'إكسترا علكة ٦٠ قطعة', 'Extra Gum 60 pcs', '٦٠ قطعة', None, None, None, None, 60,
  98.9, None, None, [1, 41, 32, 22], 'الطباعة: Extra Gum 60 pcs — العدّاد المطبوع ٦٠ قطعة'),
 (12, 2, 'مينتوس علكة ٨٧٫٥ جم', 'Mentos Gum 87.5 gm', '٨٧٫٥ جم', 87.5, 'g', 'كجم', 'وزن', 1,
  139.9, None, None, [34, 41, 32, 22], 'الطباعة: Mentos Gum 87.5 gm — الكارت فيه نوعين (اختيار)'),
 (12, 3, 'ترايدنت علكة ٦٠ قطعة', 'Trident Gum 60 pcs', '٦٠ قطعة', None, None, None, None, 60,
  95.9, None, None, [66, 41, 32, 22], 'الطباعة: Trident Gum 60 pcs — الكارت فيه علبتين (٦٠ و٥٠ قطعة) والسعر واحد، العدّاد المطبوع في الاسم ٦٠'),
 (12, 4, 'هاريبو جيلي ٦٥ جم (نكهات مشكلة)', 'Haribo Jelly 65 gm (Assorted Flavors)', '٦٥ جم', 65, 'g', 'كجم', 'وزن', 1,
  39.9, None, None, [1, 68, 32, 23], 'الطباعة: Haribo Jelly 65 gm (Assorted Flavors)'),
 (12, 5, 'بيبيه تو جيلي ٨٠ جم', 'Bebeto Jelly 80 gm', '٨٠ جم', 80, 'g', 'كجم', 'وزن', 1,
  29.9, None, None, [34, 68, 32, 23], 'الطباعة: Bebeto Jelly 80 gm — الكارت فيه نوعين (اختيار)'),
 (12, 6, 'هاريبو مارشميلو ٧٠ جم', 'Haribo Marshmallows 70 gm', '٧٠ جم', 70, 'g', 'كجم', 'وزن', 1,
  52.9, None, None, [66, 68, 32, 23], 'الطباعة: Haribo Marshmallows 70 gm'), (13, 1, 'تفاح أصفر ١ كجم', 'Yellow Apples 1 Kg', '١ كجم', 1000, 'g', 'كجم', 'وزن', 1,
  99.0, None, None, [1, 41, 32, 22], 'الطباعة: Yellow Apples 1 Kg'),
 (13, 2, 'كيوي ١ كجم', 'Kiwis 1 Kg', '١ كجم', 1000, 'g', 'كجم', 'وزن', 1,
  139.0, None, None, [34, 41, 32, 22], 'الطباعة: Kiwis 1 Kg'),
 (13, 3, 'برقوق ١ كجم', 'Plums 1 Kg', '١ كجم', 1000, 'g', 'كجم', 'وزن', 1,
  99.0, None, None, [66, 41, 32, 22], 'الطباعة: Plums 1 Kg'),
 (13, 4, 'فلفل ألوان ١ كجم', 'Colored Peppers 1 Kg', '١ كجم', 1000, 'g', 'كجم', 'وزن', 1,
  59.0, None, None, [1, 68, 32, 23], 'الطباعة: Colored Peppers 1 Kg'),
 (13, 5, 'كوسة ١ كجم', 'Zucchinis 1 Kg', '١ كجم', 1000, 'g', 'كجم', 'وزن', 1,
  39.0, None, None, [34, 68, 32, 23], 'الطباعة: Zucchinis 1 Kg'),
 (13, 6, 'ليمون ١ كجم', 'Lemons 1 Kg', '١ كجم', 1000, 'g', 'كجم', 'وزن', 1,
  79.0, None, None, [66, 68, 32, 23], 'الطباعة: Lemons 1 Kg'),
 (14, 1, 'قوت القلوب سمن نباتي ١٫٥ كجم', 'Kout El Kolob Vegetable Ghee 1.5 Kg', '١٫٥ كجم', 1500, 'g', 'كجم', 'وزن', 1,
  168.9, None, None, [1, 22, 30, 24], 'الطباعة: Kout El Kolob Vegetable Ghee 1.5 Kg'),
 (14, 2, 'كاو براند سمن بقري ٨٥٠ جم', 'Cow Brand Butter Ghee 850 gm', '٨٥٠ جم', 850, 'g', 'كجم', 'وزن', 1,
  408.9, None, None, [33, 22, 30, 24], 'الطباعة: Cow Brand Butter Ghee 850 gm'),
 (14, 3, 'كريستال سمن نباتي ٧٠٠ جم', 'Crystal Vegetable Ghee 700 gm', '٧٠٠ جم', 700, 'g', 'كجم', 'وزن', 1,
  98.9, None, None, [65, 22, 30, 24], 'الطباعة: Crystal Vegetable Ghee 700 gm — الكارت فيه علبتين (اختيار)'),
 (14, 4, 'كريستال زيت ذرة ١ لتر', 'Crystal Corn Oil 1 L', '١ لتر', 1000, 'ml', 'لتر', 'حجم', 1,
  145.9, None, None, [1, 49, 30, 24], 'الطباعة: Crystal Corn Oil 1 L'),
 (14, 5, 'هلا زيت عباد الشمس ١٫٥ لتر', "H'La Sunflower Oil 1.5 L", '١٫٥ لتر', 1500, 'ml', 'لتر', 'حجم', 1,
  173.9, None, None, [33, 49, 30, 24], "الطباعة: H'La Sunflower Oil 1.5 L"),
 (14, 6, 'قالية زيت طهي ١ لتر', 'Qaleya Cooking Oil 1 L', '١ لتر', 1000, 'ml', 'لتر', 'حجم', 1,
  93.9, None, None, [65, 49, 30, 24], 'الطباعة: Qaleya Cooking Oil 1 L'),
 (14, 7, 'أوليتاليا زيت زيتون بكر ١ لتر', 'Olitalia Pure Olive Oil 1 L', '١ لتر', 1000, 'ml', 'لتر', 'حجم', 1,
  652.9, None, None, [1, 75, 30, 24], 'الطباعة: Olitalia Pure Olive Oil 1 L'),
 (14, 8, 'بيدريزا زيت زيتون بكر ٥٠٠ مل', 'Pedriza Virgin Olive Oil 500 ml', '٥٠٠ مل', 500, 'ml', 'لتر', 'حجم', 1,
  376.9, None, None, [33, 75, 30, 24], 'الطباعة: Pedriza Virgin Olive Oil 500 ml'),
 (14, 9, 'أمعق زيت بذر الكتان ٣٥٠ مل', 'Aamaq Flaxseed Oil 350 ml', '٣٥٠ مل', 350, 'ml', 'لتر', 'حجم', 1,
  73.9, None, None, [65, 75, 30, 24], 'الطباعة: Aamaq Flaxseed Oil 350 ml'),
]
def unit_price(price, sv, su):
    if not sv or not su:
        return None
    q = sv / 1000.0 if su in ('g', 'ml') else float(sv)
    return round(price / q, 2) if q else None


def row(page, idx, name, printed, size, sv, su, basis, utype, pack, price, old, badge, box, note):
    return {
        'store': 'باسم ماركت', 'name': name, 'price': price, 'oldPrice': old,
        'startDate': START, 'endDate': END, 'dateText': DATETEXT, 'endType': 'date',
        'category': CAT, 'image': '', 'size': size, 'alsoAt': [],
        'srcPage': '%s/p%02d' % (DIR, page), 'flyerFile': '%s/p%02d.jpg' % (DIR, page),
        'srcBox': box, 'pageNo': page, 'srcWeb': WEB,
        'id': 'bassem-sharm-p%02d-%02d' % (page, idx), 'flyer': FLYER,
        'namePrinted': printed, 'printedDiscount': badge, 'printedSavings': None,
        'sizeNote': note, 'packCount': pack,
        'sizeValue': sv, 'sizeUnit': su, 'unitBasis': basis, 'unitType': utype,
        'unitPrice': unit_price(price, sv, su),
        'discountCalc': (round((old - price) / old * 100, 1) if old else None),
    }


def rows():
    return [row(*p) for p in P]


if __name__ == '__main__':
    new = rows()
    if '--apply' in sys.argv:
        data = json.load(open('offers.json', encoding='utf-8'))
        offers = data['offers'] if isinstance(data, dict) else data
        have = {str(r.get('id', '')) for r in offers}
        fresh = [r for r in new if r['id'] not in have]
        print('skipped', len(new) - len(fresh), 'already present')
        offers.extend(fresh)
        if isinstance(data, dict):
            data['offers'] = offers
            payload = data
        else:
            payload = offers
        open('offers.json', 'w', encoding='utf-8').write(json.dumps(payload, ensure_ascii=False, separators=(',', ':')))
        print('appended', len(fresh), 'total', len(offers))
    else:
        for r in new:
            print(r['id'], r['name'], r['price'], '/', r['oldPrice'], '| disc', r['discountCalc'],
                  '| badge', r['printedDiscount'], '| unit', r['unitPrice'], r['unitBasis'])
