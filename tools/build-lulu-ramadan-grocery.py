#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""لولو — Ahlan Ramadan Savers (بقالة) — ٣٠ ديسمبر ٢٠٢٦ ← ٥ يناير ٢٠٢٧ — ٢٧ صفحة، شبكة ٣×٣."""
import json, os, sys
from collections import OrderedDict
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'لولو'
SLUG = 'lulu/ahlan-ramadan-savers-food-grocery'
DIR = 'magazines/' + SLUG
URL = 'https://www.wowdeals.me/eg/lulu/catalogs/ahlan-ramadan-savers-food-grocery'
START, END = '2026-12-30', '2027-01-05'
DATE_TEXT = '٣٠ ديسمبر ٢٠٢٦ — ٥ يناير ٢٠٢٧'
XS = [0.008, 0.336, 0.664]; WS = 0.328
YS = [0.080, 0.385, 0.685]; HS = [0.305, 0.300, 0.300]
OIL = 'زيوت وسمن'; SUG = 'سكر ودقيق'; RICE = 'أرز ومكرونة'; CAN = 'معلبات وصلصات'
SPICE = 'بهارات'; TEA = 'قهوة وشاي'; JAM = 'مربى وعسل'; SNK = 'سناكس'
FRZ = 'مجمدات'; NUT = 'مكسرات'; DRK = 'مشروبات'; WTR = 'مياه'

P = {
 (2,1): ('رافيتا زيت خليط ١ لتر', 'Ravita Pure Blended Oil 1 Liter', 81.95, 100.00, 18, OIL, '١ لتر', None),
 (2,2): ('الضحى ارز مصرى ٥ كجم', 'Al Doha Egyptian Rice 5kg', 169.95, 209.95, 19, RICE, '٥ كجم', None),
 (2,3): ('ملوخي بانيه الدجاج ١ كيلو بار / حار', 'Melody Chicken Pane/Hot 1kg PO', 129.95, 156.00, 17, FRZ, '١ كجم', None),
 (2,4): ('فستق محمص مملح مجروش ٢٥٠ جم', 'Roasted S/Pistachio W/S 250 gm', 299.95, 375.00, 20, NUT, '٢٥٠ جم', None),
 (2,5): ('عين جمل أنصاف مجروش ٢٥٠ جم', 'Walnuts Halves/Pieces 250 gm', 144.99, 162.50, 11, NUT, '٢٥٠ جم', None),
 (2,6): ('قراصيا مخملية ٢٥٠ جم', 'Prunes Pitted 250 gm', 124.99, 150.00, 16, NUT, '٢٥٠ جم', None),
 (3,1): ('لولو أرز مصرى ١ كجم', 'Lulu Egyptian Rice 1kg', 39.95, None, None, RICE, '١ كجم', None),
 (3,2): ('لولو دقيق لجميع الأغراض ١ كجم', 'Lulu All Purpose Flour 1kg', 34.95, None, None, SUG, '١ كجم', None),
 (3,3): ('لولو دقيق قمح ١ كجم', 'Lulu Wheat Flour 1kg', 44.95, None, None, SUG, '١ كجم', None),
 (3,4): ('لولو زيت زيتون بكر ٢٥٠ مل', 'Lulu Virgin Olive Oil 250ml', 214.95, None, None, OIL, '٢٥٠ مل', None),
 (3,5): ('لولو مربى متنوعة ٤٥٠ جم', 'Lulu Jam Assorted 450g 1pc', 36.95, None, None, JAM, '٤٥٠ جم', 1),
 (3,6): ('لولو ملوخية مقطعة ٤٠٠ جم', 'Lulu Molokhia Chopped 400g', 17.95, None, None, FRZ, '٤٠٠ جم', None),
 (3,7): ('لولو بامية ممتازة مجمدة ٤٠٠ جم × ٢', 'Lulu Okra Fine Frozen 400gm 2s', 54.95, None, None, FRZ, '٤٠٠ جم × ٢', 2),
 (3,8): ('شوكولاتة بالكافئة وكريمة الفستق ١٨٠ جم', 'L/MilkChoc Kunfa Psta Bag180g', 129.95, None, None, JAM, '١٨٠ جم', None),
 (3,9): ('سبريد فستق ٣٠٠ جم', 'C/L Pistachio Spread 300g', 224.95, None, None, JAM, '٣٠٠ جم', None),
 (4,1): ('الباشا ارز مصرى ١ كجم', 'Al Basha Egyptian Rice 1kg', 27.95, 31.50, 11, RICE, '١ كجم', None),
 (4,2): ('تريد / جواهر مكرونة متنوعة ٣٥٠ جم', 'Tazeed/Gawahr Assorted Pasta 350g', 11.95, 15.00, 20, RICE, '٣٥٠ جم', None),
 (4,3): ('الفندي / سندة فول ٢٥٠ جم', 'Afandi/Sanda Fava Beans 250gm', 12.95, 15.95, 19, CAN, '٢٥٠ جم', None),
 (4,4): ('الفندي / سندة عدس أصفر ٢٥٠ جم', 'Afandi/Sanda Yellow Lentils 250gm', 16.95, 19.95, None, CAN, '٢٥٠ جم', None),
 (4,5): ('سكر ابيض لقطة ١ كجم', 'Looqah White Sugar 1kg', 29.50, 33.95, 13, SUG, '١ كجم', None),
 (4,6): ('رافيتا زيت خليط ٦٥٠ مل', 'Ravita Pure Blended Oil 650ml', 54.95, 65.00, None, OIL, '٦٥٠ مل', None),
 (4,7): ('حبوبية سمنة قليلة الكولسترول ٣٠٠ جم', 'Haboba Vegetable Ghee Pouch300g', 35.95, 45.00, 20, OIL, '٣٠٠ جم', None),
 (4,8): ('شاي بريك بوند ٤٠ فتلة', 'B/Bond Red Label Tea 40g', 5.95, 9.50, 37, TEA, '٤٠ فتلة', None),
 (4,9): ('ميرو صلصة طماطم ٢٨٠ جم', 'Miro Tomato Paste Pouch 280gm', 15.95, 20.00, 20, CAN, '٢٨٠ جم', None),
 (5,1): ('ريحانة زيت عباد الشمس ٢٫٢ لتر', 'Rehana Sunflower OIL 2.2Lt', 236.50, 269.95, 12, OIL, '٢٫٢ لتر', None),
 (5,2): ('عافية بيور زيت ذرة ٢٫٢٥ لتر', 'Afia Pure Corn Oil 2.25Lt', 289.95, 335.00, 13, OIL, '٢٫٢٥ لتر', None),
 (5,3): ('حلوة زيت خليط ٤٫٥ لتر', 'Helwa Mixed Oil 4.5Lt', 389.95, 435.00, 10, OIL, '٤٫٥ لتر', None),
 (5,4): ('المرومة زيت زيتون ممتاز بكر ١ لتر', 'Elmwra Extra Virgin Olive Oil 1L', 399.95, 499.95, 20, OIL, '١ لتر', None),
 (5,5): ('حبوبية سمن نباتي ٣٠٠ جم', 'Haboba Vegetable Ghee Pouch300g', 35.95, 45.00, 20, OIL, '٣٠٠ جم', None),
 (5,6): ('ايديال جرين سمن نبات ٧٠٠ جم', 'Ideal Grn Pure Vgtable Ghee 700g', 79.95, 94.95, 16, OIL, '٧٠٠ جم', None),
 (5,7): ('ريحانة سكر ابيض فاخر ١ كجم', 'Rehana White Sugar 1kg', 31.95, 41.75, 23, SUG, '١ كجم', None),
 (5,8): ('ريحانة دقيق ابيض فاخر ١ كجم', 'Rehana Fine Flour White 1kg', 31.95, 41.95, 24, SUG, '١ كجم', None),
 (5,9): ('هاينز خل ابيض طبيعي ١ لتر', 'Hnz Natural Vinegar 1Lt', 21.95, 26.00, 16, CAN, '١ لتر', None),
 (6,1): ('ريحانة ارز مصري ١ كجم', 'Rehana Egyptian White Rice 1kg', 32.95, 41.95, 21, RICE, '١ كجم', None),
 (6,2): ('المطبخ ارز مصري ١ كجم', 'Elmatbakh Egy.Calrose Rice 1kg', 28.95, 36.50, 21, RICE, '١ كجم', None),
 (6,3): ('زمزم سيلا بسمتي ١ كجم', 'Z/Zam Sella Basmati Rice 1kg', 74.95, 100.00, 25, RICE, '١ كجم', None),
 (6,4): ('ايطالينو مكرونة انواع ٤٠٠ جم', 'Italian Pasta assorted 400g', 23.45, 27.00, 13, RICE, '٤٠٠ جم', None),
 (6,5): ('رويال مكرونة انواع ١ كجم', 'Royal Pasta assorted 1kg', 30.95, 37.00, 16, RICE, '١ كجم', None),
 (6,6): ('كيلوج نودلز ترياكي لحم / بي بي كيو فراخ / سويت شيلي / ليمون ٨٠ جم', 'Intl Ndl Teriyaki Beef/Japn Chicken BBQ/Swe Chili/Lemo 80g', 38.95, 50.00, None, CAN, '٨٠ جم', None),
 (6,7): ('كنانة صلصة طماطم ٣٠٠ جم', 'Kenana Tomato Sauce 300gm', 20.95, 29.95, 30, CAN, '٣٠٠ جم', None),
 (6,8): ('هاينز بندل كاتشب + مايونيز ٢٨٥ جم × ٢', 'Tmtoktchp Pch285g + Mynse Pch285g', 83.95, 94.00, 11, CAN, '٢٨٥ جم × ٢', 2),
 (6,9): ('توليدو مشروم شرائح ٤٠٠ جم', 'Tolido P6S Mushrooms 400g', 41.95, 50.00, 16, CAN, '٤٠٠ جم', None),
 (7,1): ('إيه إم آر فول مدمس سادة ٤٠٠ جم', 'AMR Fava Beans Plain 400g', 17.50, 21.95, 20, CAN, '٤٠٠ جم', None),
 (7,2): ('هاينز تونة سوليد في زيت عباد الشمس ١٨٥ جم', 'Heinz Tuna Solid in SFO 185g', 79.95, 91.00, 12, CAN, '١٨٥ جم', None),
 (7,3): ('زمزم فاصوليا بيضاء ٥٠٠ جم', 'Z/Zam White Beans 500g', 57.95, 72.00, 20, CAN, '٥٠٠ جم', None),
 (7,4): ('زمزم عدس بني ٥٠٠ جم', 'Z/Zam Brown Lentil Whole 500g', 47.95, 59.95, None, CAN, '٥٠٠ جم', None),
 (7,5): ('ريحانة خلطة بهارات ٧٠ جم', 'Rehana Mixed Spices 70gm', 72.00, 85.00, 15, SPICE, '٧٠ جم', None),
 (7,6): ('ريحانة فلفل أسود مطحون ٧٠ جم', 'Rehana Black Pepper Powder 70g', 81.00, 100.00, 19, SPICE, '٧٠ جم', None),
 (7,7): ('ماجي مرقة مكعبات فراخ ١٠٨ جم ١٢ مكعب', 'Maggi Chicken Stock 12s 108g', 18.45, 21.00, 12, SPICE, '١٠٨ جم', 12),
 (7,8): ('ماجي شوربة كريمة المشروم ٦٨ جم', 'Maggi Soup Crm Of Mushroom 68g', 33.50, 40.00, 16, SPICE, '٦٨ جم', None),
 (7,9): ('نور ملح طعام ٧٠٠ جم', 'Nour Iod.Table Salt Bttl 700g', 16.95, 20.00, 15, SPICE, '٧٠٠ جم', None),
 (7,10): ('هاينز تونة تشنكس في زيت عباد الشمس ١٨٥ جم', 'Heinz Tuna Chunks in SFO 185g', 76.50, 87.00, 12, CAN, '١٨٥ جم', None),
 (7,11): ('زمزم عدس أصفر مجروش ٥٠٠ جم', 'Z/Zam Red Lentil Split 500g', 47.95, 59.95, None, CAN, '٥٠٠ جم', None),
 (7,12): ('ماجي مرقة مكعبات خضار ١٠٨ جم ١٢ مكعب', 'Maggi Vegetbl Stock 12s 108g', 18.45, 21.00, 12, SPICE, '١٠٨ جم', 12),
 (8,1): ('نسكافيه قهوة سريعة التحضير كلاسيك ٩٥ جم', 'Nescafe Clasic Ins.Cofe Pch95g', 134.95, 154.00, 12, TEA, '٩٥ جم', None),
 (8,2): ('ابو عوف قهوة محوج فاتح / وسط / غامق ٢٠٠ جم', 'AbuAuf Plain/medplain/ plain dark Cofe Bag200g', 259.95, 325.00, 20, TEA, '٢٠٠ جم', None),
 (8,3): ('ليبتون شاي ناعم اسود ٥٠٠ جم', 'Lipton Tea Dust 500g', 99.95, 129.00, 23, TEA, '٥٠٠ جم', None),
 (8,4): ('رويال شاي فواكه ١٠٠ فتلة', 'Royal H/Tea Bag Peach 100s', 99.95, 125.00, 20, TEA, '١٠٠ فتلة', None),
 (8,5): ('فيتراك مربى مشمش ٨٨٠ جم', 'Vitrac Apricot Preserve 880gm', 82.95, 99.95, 17, JAM, '٨٨٠ جم', None),
 (8,6): ('عسل امتنان زهور الربيع ٨٠٠ جم + أعشاب ١٢٥ جم', 'Imt.Hony Sprng800g+MedHrbs125g', 242.00, 262.00, 8, JAM, '٩٢٥ جم', None),
 (8,7): ('الرشيدي الميزان طحينة ٤٦٠ جم', 'R/Mizan Tahina 460gm', 127.95, 145.00, 12, CAN, '٤٦٠ جم', None),
 (8,8): ('برينجلز شيبس اوريجينال ١٦٥ جم', 'Pringles Chips Original 165g', 137.95, 165.00, 16, SNK, '١٦٥ جم', None),
 (8,9): ('توفيلا تيكا كورن فليكس انواع ٢٥٠ جم', 'Twelv Teva Corn Flakes asorated 250gm', 42.95, 52.50, 18, SNK, '٢٥٠ جم', None),
 (8,10): ('رويال شاي بابونج ١٠٠ فتلة', 'Royal H/Tea Bag Chamomile 100s', 99.95, 125.00, 20, TEA, '١٠٠ فتلة', None),
 (8,11): ('رويال شاي كركديه ١٠٠ فتلة', 'Royal H/Tea Bag Hibiscus 100s', 99.95, 125.00, 20, TEA, '١٠٠ فتلة', None),
 (8,12): ('رويال شاي نعناع ١٠٠ فتلة', 'Royal H/Tea Bag Peppermint 100s', 99.95, 125.00, 20, TEA, '١٠٠ فتلة', None),
 (8,13): ('رويال شاي ينسون ١٠٠ فتلة', 'Royal H/Tea Bag Anise 100s', 99.95, 125.00, 20, TEA, '١٠٠ فتلة', None),
 (8,14): ('فيتراك مربى تين / فراولة ٨٥٠ جم', 'Vitrac Jam Fig / straberry 850g', 71.95, 88.95, 19, JAM, '٨٥٠ جم', None),
 (8,15): ('عسل امتنان نوارة البرسيم ٨٠٠ جم + حبة البركة ١٢٥ جم', 'Imt.Honey Clover800g+BlkSd125g', 242.00, 262.00, 8, JAM, '٩٢٥ جم', None),
 (8,16): ('برينجلز شيبس بابريكا ١٦٥ جم', 'Pringles Chips Paprika 165g', 137.95, 165.00, 16, SNK, '١٦٥ جم', None),
 (8,17): ('برينجلز شيبس باربيكيو ١٦٥ جم', 'Pringles Chips BBQ 165g', 137.95, 165.00, 16, SNK, '١٦٥ جم', None),
 (8,18): ('برينجلز شيبس كريمة حامض وبصل ١٦٥ جم', 'Pringles Chips Sour Cream & Onion 165g', 137.95, 165.00, 16, SNK, '١٦٥ جم', None),
 (8,19): ('ابو عوف قهوة سادة / وسط / غامق ٢٠٠ جم', 'AbuAuf Plain/medplain/ plain dark Cofe Bag200g', 199.95, 249.95, 20, TEA, '٢٠٠ جم', None),
 (11,1): ('جهينة مشروب زبادي بالفاكهة انواع ٤٤٠ جم', 'Zabado Yoghurt assorted 440g', 25.95, 32.00, 19, 'ألبان وأجبان', '٤٤٠ جم', None),
 (11,2): ('يوبوليس جبنة كريمي بالطماطم المجففة ٢٢٥ جم', 'Yopolis Cream Cheese Dried Tomato225g', 69.95, 116.00, 40, 'ألبان وأجبان', '٢٢٥ جم', None),
 (11,3): ('المراعي جبنة بيضاء انواع ٢٥٠ جم', 'Almarai Feta Cheese 250gm', 25.95, 31.00, 16, 'ألبان وأجبان', '٢٥٠ جم', None),
 (11,4): ('كوكي برجر بقري ٢٠ قطعة ١ كجم', 'Koki Beef Burger 20s 1kg', 239.95, 275.00, 13, FRZ, '١ كجم', 20),
 (11,5): ('ميتكو لحم مفروم بقري ٩٠٠ جم', 'Mitco Minced Beef 900g', 349.95, 395.00, 11, FRZ, '٩٠٠ جم', None),
 (11,6): ('كوكي ستريبس دجاج ١ كجم', 'Koki Chicken Strips /Hot 1kg PO', 284.95, 330.00, 14, FRZ, '١ كجم', None),
 (11,7): ('كوكي وجبة الفراخ المقلي ١٢ قطعة + بطاطس', 'Koki Fried Chicken Crunchy 12s+Fries', 239.95, 292.00, 18, FRZ, '', 12),
 (11,8): ('ملوكي شيش طاووق ١ كجم', 'Meloky sheesh Tawook 1kg', 249.95, 298.00, 16, FRZ, '١ كجم', None),
 (12,1): ('عربيلا كفتة حاتي فاخر ٩٠٠ جم', 'Arabella Haty Kofta 900g', 354.95, 395.00, None, FRZ, '٩٠٠ جم', None),
 (12,2): ('عربيلا كفتة حاتي فاخر ٤٥٠ جم', 'Arabella Haty Kofta 450g', 179.95, 201.00, None, FRZ, '٤٥٠ جم', None),
 (12,3): ('عربيلا برجر جامبو فاخر ٤٦٠ جم', 'Arabella Jumbo Burger 460g', 179.95, 201.00, None, FRZ, '٤٦٠ جم', None),
 (12,4): ('عربيلا برجر جامبو فاخر ٩٢٠ جم', 'Arabella Jumbo Burger 920g', 354.95, 395.00, None, FRZ, '٩٢٠ جم', None),
 (12,5): ('عربيلا تشيكن بانيه فاخر ٤٥٠ جم', 'Arabella Breaded Chicken Pane 450g', 159.95, 177.00, None, FRZ, '٤٥٠ جم', None),
 (12,6): ('عربيلا تشيكن استريبس فاخر ٤٥٠ جم', 'Arabella Chicken Crispy Strips 450g', 164.95, 185.00, None, FRZ, '٤٥٠ جم', None),
 (12,7): ('عربيلا سجق شرقي فاخر ٩٠٠ جم', 'Arabella Oriental Sausage 900g', 354.95, 395.00, None, FRZ, '٩٠٠ جم', None),
 (12,8): ('عربيلا سجق شرقي فاخر ٤٥٠ جم', 'Arabella Oriental Sausage 450g', 179.95, 201.00, None, FRZ, '٤٥٠ جم', None),
 (14,1): ('شهد دجاج فيليه أوريجينال / سبايسي ٨٠٠ جم', 'Shahd Chicken Fillet Original-Spicy 800g', 344.95, 405.00, None, FRZ, '٨٠٠ جم', None),
 (14,2): ('شهد دجاج ناجتس ٤٠٠ جم', 'Shahd Chicken Nuggets 400g', 112.95, 127.00, None, FRZ, '٤٠٠ جم', None),
 (14,3): ('شهد دجاج تمبورة سناك بوكس ١٢٠ جم', 'Shahd Chicken Tempura Snack Box 120g', 299.95, 385.00, None, FRZ, '١٢٠ جم', None),
 (14,4): ('شهد دجاج ستربس أوريجينال / سبايسي ٧٠٠ جم', 'Shahd Chicken Strips Original-Spicy 700g', 294.95, 335.00, None, FRZ, '٧٠٠ جم', None),
 (14,5): ('شهد دجاج فيليه ٤٠٠ جم', 'Shahd Chicken Fillet 400g', 174.95, 205.00, None, FRZ, '٤٠٠ جم', None),
 (14,6): ('شهد داينو ناجتس ٣٠٠ جم', 'Shahd Dino Nuggets 300g', 159.95, 190.00, None, FRZ, '٣٠٠ جم', None),
 (14,7): ('شهد دجاج بانيه أوريجينال / سبايسي ٢٠ قطعة', 'Shahd Chicken Pane Original-Spicy 20pcs', 239.95, 273.00, None, FRZ, '', 20),
 (15,1): ('جرانا بادانو ايطالي ٢٥٠ جم', 'Italian Grana Padano Parmesan 250 gm', 250.00, 300.00, 17, 'ألبان وأجبان', '٢٥٠ جم', None),
 (15,2): ('جبنة رومي مصري قديمة ٢٥٠ جم', 'Egyptian Old Rummy Cheese 250 gm', 79.95, 102.50, 22, 'ألبان وأجبان', '٢٥٠ جم', None),
 (15,3): ('بارميزان ايطالي ٢٥٠ جم', 'Italian Parmesan 250gm', 194.95, 250.00, 22, 'ألبان وأجبان', '٢٥٠ جم', None),
 (15,4): ('جبنة هولندي جودة معتدل ٢٥٠ جم', 'Dutch Mild Gouda Cheese 250gm', 99.95, 125.00, 20, 'ألبان وأجبان', '٢٥٠ جم', None),
 (15,5): ('جبنة امنتال هولندي ٢٥٠ جم', 'Frico Emmental Cheese 250 gm', 135.95, 187.50, 27, 'ألبان وأجبان', '٢٥٠ جم', None),
 (15,6): ('جبنة فلمنك هولندي ٢٥٠ جم', 'Dutch Edam Ball Cheese 250gm', 125.95, 150.00, 16, 'ألبان وأجبان', '٢٥٠ جم', None),
 (15,7): ('جبنة ريكفورد دانمركي ٢٥٠ جم', 'Danish Blue Cheese 250gm', 139.95, 173.75, 19, 'ألبان وأجبان', '٢٥٠ جم', None),
 (15,8): ('جبنة براميلي بلدي سادة ٢٥٠ جم', 'Old Baramily Cheese Plain 250gm', 42.95, 50.00, 14, 'ألبان وأجبان', '٢٥٠ جم', None),
 (15,9): ('عمارة جبنة دبل كريم سادة براميلي / اسكندراني / فيتا ٢٥٠ جم', 'Omarah Double Cream/Baramily/Alexandria/Feta 250gm', 26.95, 31.50, 14, 'ألبان وأجبان', '٢٥٠ جم', None),
 (16,1): ('جبن ملح خفيف طبيعي علبة ٥٠٠ جرام', 'Katilo Natural Light Salt Cheese 500g', 214.95, 245.00, None, 'ألبان وأجبان', '٥٠٠ جم', None),
 (16,2): ('جبن ملح خفيف وزن ٢٥٠ جرام', 'Katilo Light Salt Cheese 250g', 49.95, 58.75, None, 'ألبان وأجبان', '٢٥٠ جم', None),
 (16,3): ('سمن طبيعي برطمان ٩٠٠ جرام', 'Katilo Natural Ghee Jar 900g', 170.00, 200.00, None, OIL, '٩٠٠ جم', None),
 (16,4): ('جبن بيور سبيكة ٣٠٠ جرام', 'Katilo Pure Cheese Slab 300g', 214.95, 240.00, None, 'ألبان وأجبان', '٣٠٠ جم', None),
 (16,5): ('جبن ملح خفيف طبيعي وزن ٢٥٠ جرام', 'Katilo Natural Light Salt Cheese 250g', 65.95, 75.50, None, 'ألبان وأجبان', '٢٥٠ جم', None),
 (16,6): ('جبن رومي كلاسيك شمع وزن ٢٥٠ جرام', 'Katilo Classic Romi Wax 250g', 139.95, 155.00, None, 'ألبان وأجبان', '٢٥٠ جم', None),
 (16,7): ('جبن استامبولي طبيعي باللفلفل علبة ٩٠٠ جرام', 'Katilo Natural Istanbul Pepper 900g', 329.95, 370.00, None, 'ألبان وأجبان', '٩٠٠ جم', None),
 (16,8): ('جبن براميلي طبيعي باللفلفل علبة ٩٠٠ جرام', 'Katilo Natural Baramily Pepper 900g', 329.95, 370.00, None, 'ألبان وأجبان', '٩٠٠ جم', None),
 (16,9): ('فايدة بسطرمة فاكيوم ٢٥٠ جم', 'Fayda Pastirma Vacuum 250g', 240.00, 275.00, 13, 'لحوم باردة', '٢٥٠ جم', None),
 (16,10): ('فايدة روست بيف متبل عرق تريبيانكو ٢٥٠ جم', 'Fayda Roasted Beef Tenderloin 250g', 249.95, 267.50, None, 'لحوم باردة', '٢٥٠ جم', None),
 (16,11): ('فايدة قدور رومي مدخنة ٢٥٠ جم', 'Fayda Smoked Romi Cans 250g', 105.95, 116.25, 9, 'لحوم باردة', '٢٥٠ جم', None),
 (16,12): ('فايدة قدور دجاج مدخنة قشطة ٢٥٠ جم', 'Fayda Smoked Chicken Qashta 250g', 105.95, 116.25, 9, 'لحوم باردة', '٢٥٠ جم', None),
 (16,13): ('فايدة لحم بقري مدخن ٢٥٠ جم', 'Fayda Smoked Beef 250g', 105.95, 116.25, 9, 'لحوم باردة', '٢٥٠ جم', None),
 (16,14): ('فايدة لانشون بقري انواع ٢٥٠ جم', 'Fayda Beef Luncheon 250g', 67.95, 75.00, 9, 'لحوم باردة', '٢٥٠ جم', None),
 (16,15): ('فايدة لانشون دجاج انواع ٢٥٠ جم', 'Fayda Chicken Luncheon 250g', 67.95, 75.00, 9, 'لحوم باردة', '٢٥٠ جم', None),
 (17,1): ('سلطة لانشون بالمايونيز ٢٥٠ جم', 'Mixed Luncheon W/Mayonnaise 250gm', 52.95, 67.50, 22, 'لحوم باردة', '٢٥٠ جم', None),
 (17,2): ('سلطة حارة لحوم باردة متبلة مع الزيتون ٢٥٠ جم', 'Marinated Mixed Cold Cuts With Olive Spicy 250gm', 49.95, 59.95, None, 'لحوم باردة', '٢٥٠ جم', None),
 (17,3): ('سلطة جبنة قريش بالبخار مع خضار ٢٥٠ جم', 'Cottage Cheese W/Mixed Vegetable 250gm', 25.95, 29.95, 13, 'ألبان وأجبان', '٢٥٠ جم', None),
 (17,4): ('زيتون دولسي ٢٥٠ جم', 'Whole Olives Dolce 250gm', 19.95, 25.00, 20, CAN, '٢٥٠ جم', None),
 (17,5): ('زيتون صحيح مصري ٢٥٠ جم', 'Egyptian Whole Olives Dolce 250 gm', 19.95, 25.00, 20, CAN, '٢٥٠ جم', None),
 (17,6): ('زيتون أخضر مشوي مصري ٢٥٠ جم', 'Egyptian Grilled Green Olives 250 gm', 49.95, 62.50, 20, CAN, '٢٥٠ جم', None),
 (17,7): ('اسبانى زيتون اسود ٢٥٠ جم', 'Spanish Black Olives 250 gm', 39.95, 50.00, 20, CAN, '٢٥٠ جم', None),
 (17,8): ('بصل مصري مخلل بمجون احمر ٢٥٠ جم', 'Egypt Onion W/Red Paste 250 gm', 21.95, 27.50, 20, CAN, '٢٥٠ جم', None),
 (17,9): ('شرائح هالبينو حار / كانون ٢٥٠ جم', 'Slice Jalapeno 250 gm', 13.95, 17.50, 20, CAN, '٢٥٠ جم', None),
 (18,1): ('بلاك فورست كيك صغير', 'Black Forest Cake Small', 119.95, 195.00, None, 'مخبوزات', '', None),
 (18,2): ('ميني دونتس متنوع ١٠ قطع', 'Mini Donuts Assorted 10pc', 89.95, 120.00, None, 'مخبوزات', '', 10),
 (18,3): ('حلويات شرقية متنوعة ١ كجم', 'Arabic Sweets Astd 1kg', 179.95, 220.00, None, 'مخبوزات', '١ كجم', None),
 (18,4): ('ريد فيلفت كيك وسط', 'Red Velvet Cake Medium', 299.00, 395.00, 24, 'مخبوزات', '', None),
 (18,5): ('سويس رول انواع ١ قطعة', 'Swiss Roll Assorted 1pc', 195.00, 249.00, 22, 'مخبوزات', '', 1),
 (18,6): ('لولو توست ابيض وسط ١ قطعة', 'Lulu White Toast Medium 1pc', 39.95, 50.00, 20, 'مخبوزات', '', 1),
 (18,7): ('وجبة ربع فرخة مشوي وسط كومبو', 'Quarter Grilled Chicken Combo Meal', 94.95, 149.95, None, 'لحوم ودواجن', '', None),
 (18,8): ('كفتة مشوية ٢٥٠ جم', 'Grilled Beef Kofta 250gm', 110.00, 145.00, 24, 'لحوم ودواجن', '٢٥٠ جم', None),
 (18,9): ('فراخ مشوية بالليمون والاعشاب', 'Grilled Chicken Garlic, Lemon&Herbs', 229.95, 299.00, 23, 'لحوم ودواجن', '', None),
 (19,1): ('مكعبات لحم بقري بالدسم بلدي ١ كجم', 'Baladi Beef Cubes With Fat 1kg', 409.95, 489.95, 16, 'لحوم ودواجن', '١ كجم', None),
 (19,2): ('مفروم لحم بقري بالدسم بلدي ١ كجم', 'Baladi Beef Mince With Fat 1kg', 399.95, 449.95, 11, 'لحوم ودواجن', '١ كجم', None),
 (19,3): ('عرق تريبيانكو بلدي ١ كجم', 'Baladi Beef Eye Round 1kg', 540.00, 599.95, None, 'لحوم ودواجن', '١ كجم', None),
 (19,4): ('شهد دجاجة فريش ١٠٠٠-١١٠٠ جم', 'Shahd Fresh Chicken 1000-1100g', 195.00, 220.00, 11, 'لحوم ودواجن', '١٠٠٠-١١٠٠ جم', None),
 (19,5): ('بط فريش ١ كجم', 'Fresh Duck 1kg', 119.95, 135.00, 11, 'لحوم ودواجن', '١ كجم', None),
 (19,6): ('اوراك ديك رومي ١ كجم', 'Fresh Turkey Leg 1kg', 164.95, 179.00, None, 'لحوم ودواجن', '١ كجم', None),
 (19,7): ('سمك بوري فريش ١ كجم', 'Fresh Mullet 1kg', 169.95, 189.95, None, 'أسماك', '١ كجم', None),
 (19,8): ('جمبري مجمد ٢٠/٣٠ ١ كجم', 'Frozen Shrimps 20/30 1kg', 649.00, 894.95, None, 'أسماك', '١ كجم', None),
 (19,9): ('جمبري مجمد ٣٠/٤٠ ١ كجم', 'Frozen Shrimps 30/40 1kg', 495.00, 695.95, None, 'أسماك', '١ كجم', None),
 (19,10): ('جمبري مجمد ٤٠/٥٠ ١ كجم', 'Frozen Shrimps 40/50 1kg', 459.00, 629.95, None, 'أسماك', '١ كجم', None),
 (19,11): ('ستيك سلمون ٢٥٠ جم', 'Salmon Steak 250 gm', 179.95, 209.95, 14, 'أسماك', '٢٥٠ جم', None),
 (20,1): ('برتقال بسرا اكيلو', 'Orange Navel Egypt 1kg', 16.95, 24.95, None, 'خضروات وفاكهة', '١ كجم', None),
 (20,2): ('يوسفي مرياف اكيلو', 'Mandarin Egypt 1kg', 17.95, 22.95, 22, 'خضروات وفاكهة', '١ كجم', None),
 (20,3): ('برقوق احمر اكيلو', 'Plums Red 1kg', 99.95, 120.00, 17, 'خضروات وفاكهة', '١ كجم', None),
 (20,4): ('فراولة اكيلو', 'Strawberry 1kg', 39.95, 49.95, 20, 'خضروات وفاكهة', '١ كجم', None),
 (20,5): ('فراولة قلب ٣٠٠ جم', 'Pico Strawberry Heart Shp 300g', 55.95, 69.90, 20, 'خضروات وفاكهة', '٣٠٠ جم', None),
 (20,6): ('تفاح احمر مستورد اكيلو', 'Apple Red Imported 1kg', 74.95, 95.00, 21, 'خضروات وفاكهة', '١ كجم', None),
 (20,7): ('بطاطس للقلي اكيلو', 'Potato for frying 1kg', 19.95, 29.95, None, 'خضروات وفاكهة', '١ كجم', None),
 (20,8): ('بطاطا اكيلو', 'Sweet Potato Egypt 1kg', 14.95, 18.95, 21, 'خضروات وفاكهة', '١ كجم', None),
 (20,9): ('كاوتش ايسبرج بالقطعة', 'Iceberg Lettuce Pc', 9.95, 15.00, 34, 'خضروات وفاكهة', '', None),
 (21,1): ('لونا غسول فم متنوع ٢٥٠ مل ١ قطعة', 'Luma MouthWash Assorted 250ml 1pc', 49.95, 98.00, 49, 'العناية الشخصية', '٢٥٠ مل', None),
 (21,2): ('ايفا هير كيراتين شامبو ٢٣٠ مل', 'Eva Hair Clinic Keratin Revitalizing Shampoo 230ML', 89.95, 122.00, 26, 'العناية الشخصية', '٢٣٠ مل', None),
 (21,3): ('لوريال الفيف شامبو ٤٠٠ مل + بلسم ٢٠٠ مل', 'Loreal Elvive Shampoo 400ml + Conditioner 200ml', 244.95, 299.00, 18, 'العناية الشخصية', '٦٠٠ مل', None),
 (21,4): ('لوكس صابون متنوع ٤×١٦٥ جم', 'Lux Soap Assorted 4x165gm', 127.95, 150.00, 15, 'العناية الشخصية', '٦٦٠ جم', 4),
 (21,5): ('دوش صابون سائل لليدين متنوع ٤٥٠ مل ١ قطعة', 'Dosh Liquid Hand Wash Assorted 450ml 1pc', 37.95, 49.00, 23, 'العناية الشخصية', '٤٥٠ مل', None),
 (21,6): ('ريفيون شاور جل متنوع ٢ لتر ١ قطعة', 'Rivoli Shower Gel Assorted 2 lt 1pc', 164.95, 198.00, 17, 'العناية الشخصية', '٢ لتر', None),
 (21,7): ('لونا مرطب شفايف بانثينول ٦ وفيتامين E ٣٫٥ جم', 'Luna LipBalm Panthenol 6 Vitamin E 3.5 Gm', 22.95, 46.00, 50, 'العناية الشخصية', '٣٫٥ جم', None),
 (21,8): ('ايفا كريم شعر بالو فيرا ١٨٥ جم', 'Eva HairCream AloeVera 185g', 62.95, 82.00, 23, 'العناية الشخصية', '١٨٥ جم', None),
 (21,9): ('ايفا غسول مزيل مكياج متنوع ١٥٠ مل ١ قطعة', 'Eva Facial Wash&MakeUp Remover Assorted 150ml 1pc', 59.95, 77.00, 22, 'العناية الشخصية', '١٥٠ مل', None),
 (21,10): ('ايفا هير كيراتين بلسم ٢٣٠ مل', 'Eva Hair Clinic Keratin Revitalizing Conditioner 230ML', 89.95, 122.00, 26, 'العناية الشخصية', '٢٣٠ مل', None),
 (21,11): ('لونا مرطب شفايف هيالورونيك ٣٫٥ جم', 'Luna LipBalm Hyaluronic 3.5 Gm', 22.95, 46.00, 50, 'العناية الشخصية', '٣٫٥ جم', None),
 (22,1): ('كال برفان سبراي رجالي متنوع ٢+١ ١٥٠ مل', 'Kal PerfumSpray (M) Assorted 150ml 2+1', 239.95, 387.00, 38, 'العناية الشخصية', '٤٥٠ مل', 3),
 (22,2): ('فوج برفان رجالي متنوع ١٠٠ مل ١ قطعة', 'Fogg EDP(M) Assorted 100ml 1pc', 329.95, 499.00, 34, 'العناية الشخصية', '١٠٠ مل', None),
 (22,3): ('فوج برفان ست انتنس متنوع ٥٠ مل ١ قطعة', 'Fogg EDP Scent Intense Assorted 50ml 1pc', 207.95, 315.00, 34, 'العناية الشخصية', '٥٠ مل', None),
 (22,4): ('ريل مان برفان متنوع ١٠٠ مل ١ قطعة', 'Real Man EDP Assorted 100ml pc', 239.95, 499.00, 52, 'العناية الشخصية', '١٠٠ مل', None),
 (22,5): ('فيانس بودي سبلاش متنوع ٢٤٠ مل ١ قطعة', 'FINCEE Fragrance Body Splash Assorted 240ml 1pc', 139.95, 195.00, 28, 'العناية الشخصية', '٢٤٠ مل', None),
 (22,6): ('فيتا بودي سبلاش متنوع ٢٤٠ مل ١ قطعة', 'Vita Body Splash Assorted 240ml', 124.95, 199.00, 37, 'العناية الشخصية', '٢٤٠ مل', None),
 (22,7): ('ريفولي بودي سبلاش متنوع ٩٥ مل ١ قطعة', 'Rivoli Body Splash Assorted 95 ml 1pc', 66.95, 75.00, 11, 'العناية الشخصية', '٩٥ مل', None),
 (22,8): ('بوبانا لوشن جسم تروبيكال فروتس ٢٤٠ مل', 'Bobana Body Lotion Tropical fruits 240ml', 69.95, 165.00, 58, 'العناية الشخصية', '٢٤٠ مل', None),
 (22,9): ('بوبانا شامبو او بلسم متنوع ٤٠٠ مل ١ قطعة', 'Bobana Shampoo OR Conditioner Assorted 400ml 1pc', 79.95, 163.00, 51, 'العناية الشخصية', '٤٠٠ مل', None),
 (22,10): ('بوبانا لوشن جسم جوز الهند ٢٤٠ مل', 'Bobana Body Lotion Coconut 240ml', 69.95, 165.00, 58, 'العناية الشخصية', '٢٤٠ مل', None),
 (23,1): ('برسيل مسحوق غسيل أوتوماتيك متنوع ٥ كجم', 'Persil Washing Powder Automatic Deep Clean Front Loading Assorted 5kg', 299.95, 516.00, 42, 'منزل وأجهزة', '٥ كجم', None),
 (23,2): ('اكسترا مسحوق غسيل أوتوماتيك متنوع ٨ كجم', 'Xtra Washing Powder Front Load Automatic Assorted 8kg', 389.95, 521.00, 25, 'منزل وأجهزة', '٨ كجم', None),
 (23,3): ('تايد جل غسيل ملابس ٢٫٣ كجم', 'TIDE Detergent Liquid Power Gel Downy 2.3kg', 164.95, 200.00, 18, 'منزل وأجهزة', '٢٫٣ كجم', None),
 (23,4): ('فيلفيتا جل متنوع ٣ لتر', 'Velveta Detergent Gel concentrated Assorted 3L', 179.95, 340.00, 47, 'منزل وأجهزة', '٣ لتر', None),
 (23,5): ('فيبا سائل غسيل اطباق متنوع ٤ كجم', 'Feba dish wash liquid Assorted 4kg', 199.95, 225.00, 11, 'منزل وأجهزة', '٤ كجم', None),
 (23,6): ('بليدج ملمع اثاث ٤٠٠ مل', 'Pledge Furniture Polish 400ml PO', 69.95, 106.00, 34, 'منزل وأجهزة', '٤٠٠ مل', None),
 (23,7): ('بامبرز حفاضات اطفال بريميوم كير مقاس ٢،٤،٥،٦ متنوع', 'pampers premium care Assorted Size 2,4,5,6 70s,58s,50s,38s', 409.95, 459.00, 11, 'منزل وأجهزة', '', None),
 (23,8): ('زينة مناديل ورق وجه كلاسيك ٦ علب', 'Zeina Soft Facial Tissue Classic 2Ply 480sx6/3Ply 500x6', 159.95, 227.95, 30, 'منزل وأجهزة', '', 6),
 (23,9): ('وايت رول تواليت مضغوط ٣ طبقات ٦ قطع', 'White Bubbles Toilet Roll Compressed 3Ply 6pcs', 59.95, 117.95, 49, 'منزل وأجهزة', '', 6),
 (9,1): ('كادبوري ديري ميلك شوكولاتة ميني باج ١٥٦ جم', 'Cadbury Dairymilk Minis bag 156g', 174.95, 225.00, 22, JAM, '١٥٦ جم', None),
 (9,2): ('كادبوري شوكولاتة مينيتشرز ٢٠٠ جم', 'Cadbury Miniature Choco 200g', 259.95, 350.00, 26, JAM, '٢٠٠ جم', None),
 (9,3): ('سليبريشن شوكولاتة ٥٥٠ جم × ٨', 'Celebration 8 X 550 g Tub MEA', 689.95, 850.00, 19, JAM, '٥٥٠ جم × ٨', 8),
 (9,4): ('سنيكرز شوكولاتة بالفول السوداني ٤٠ جم × ٣', 'Snickers Choc Ngt.Crml.Pnut 40g3s PO', 99.95, 125.00, 20, JAM, '٤٠ جم × ٣', 3),
 (9,5): ('جالاكس شوكولاتة بالحليب ٣٠ جم × ٤ + ١ مجانًا', 'Galaxy Smooth Milk Choc 30g4+1', 148.95, 180.00, 17, JAM, '٣٠ جم', 5),
 (9,6): ('ابو عوف معمول بالتمر سادة / بالقرفة ٣ قطع', 'A/auf Mamol W/ Mdjl Date5Cnmn1s', 72.00, 96.00, 25, JAM, '', 3),
 (9,7): ('اولكر بسكوت شاي ٦٠ جم ١٦ قطعة', 'Ulker Tea Biscuits 60g 16s', 47.95, 60.00, 20, SNK, '٦٠ جم', 16),
 (9,8): ('مكفيتيز ديجستيف عادي / لايت ٣٨٤ جم', 'McVities Digestive Orig light 384gm', 55.00, 70.00, 21, SNK, '٣٨٤ جم', None),
 (9,9): ('بسكريم بسكويت بالشيكولاتة عادي ٤٠ جم ١٢ قطعة', 'Mcvt Blskrm Duo W/Cocoa Crm45g', 94.95, 119.95, 21, SNK, '٤٠ جم', 12),
 (10,1): ('ماكس كولا مشروب غازي انواع ٣٠٠ مل', 'Maxi C.Soda Drink Can asorated 300m', 12.00, 15.00, 20, DRK, '٣٠٠ مل', None),
 (10,2): ('شويبس مشروب غازي انواع زجاجة ٩٥٠ مل', 'Schw Prm.Spkl asorated PET 950m', 29.95, 35.00, 14, DRK, '٩٥٠ مل', None),
 (10,3): ('كوكاكولا عادي / زيرو / فانتا برتقال / ليمون / سبرايت ٣٠٠ مل', 'Coca Cola /Zero/orang/lemon/sprite/ PET 300mL', 10.95, 13.00, 16, DRK, '٣٠٠ مل', None),
 (10,4): ('ماكس كولا مشروب غازي انواع ٢ لتر', 'Maxi C.Soda Drink asorated 2L', 32.95, 38.95, 15, DRK, '٢ لتر', None),
 (10,5): ('جوريلا مشروب طاقة التيميت مانجو / جوز هند ٢٥٠ مل', 'Gorilla ultimate/mango coconut En Drink 250ml', 19.95, 25.00, 20, DRK, '٢٥٠ مل', None),
 (10,6): ('لامار لين محلي انواع فراولة / موز / شوكولاتة ٢٠٠ مل', 'Lml Lamo Flav.Milk Choco strawberry/banana 200ml', 11.95, 14.50, 18, DRK, '٢٠٠ مل', None),
 (10,7): ('لامار لين كامل / خالي الدسم ١ لتر', 'Lamr Milk Full Cream skimmed 1Lt', 47.95, 57.00, 16, DRK, '١ لتر', None),
 (10,8): ('اوه مياه معدنية ١٢ قطعة', 'EAU Natural Drink.Water 600ml/1.5lt', 94.95, 125.00, 24, WTR, '', 12),
 (10,9): ('ايلانو مياه معدنية ١٨٫٩ لتر', 'Elano Nat. Drinking Water 18.9L', 110.95, 148.00, 26, WTR, '١٨٫٩ لتر', None),
}

BOXES = {
 (22,10):[33.6,68.5,32.8,30.0],
 (21,10):[33.6,8.0,32.8,30.5],(21,11):[0.8,68.5,32.8,30.0],
 (19,11):[66.4,68.5,32.8,30.0],(19,8):[33.6,68.5,32.8,30.0],(19,9):[33.6,68.5,32.8,30.0],(19,10):[33.6,68.5,32.8,30.0],
 (16,1):[6.0,17.5,25.0,17.0],(16,2):[30.0,17.5,25.0,17.0],(16,3):[53.0,17.5,24.0,17.0],(16,4):[78.0,17.5,21.0,17.0],
 (16,5):[6.0,34.0,26.0,11.0],(16,6):[35.0,34.0,23.0,11.0],(16,7):[60.0,34.0,38.0,11.0],(16,8):[60.0,34.0,38.0,11.0],
 (16,9):[2.0,77.5,18.0,17.5],(16,10):[21.0,77.5,17.0,17.5],(16,11):[39.0,77.5,17.0,17.5],(16,12):[39.0,77.5,17.0,17.5],
 (16,13):[57.0,77.5,18.0,17.5],(16,14):[76.0,77.5,19.0,17.5],(16,15):[76.0,77.5,19.0,17.5],
 (14,1):[5.0,17.0,42.0,16.0],(14,2):[52.0,17.0,43.0,16.0],(14,3):[5.0,36.0,42.0,15.0],(14,4):[52.0,36.0,43.0,15.0],
 (14,5):[5.0,55.0,42.0,15.0],(14,6):[52.0,55.0,43.0,15.0],(14,7):[30.0,74.0,40.0,19.0],
 (12,1):[1.0,52.0,24.0,23.0],(12,2):[26.0,52.0,24.0,23.0],(12,3):[52.0,52.0,24.0,23.0],(12,4):[75.0,52.0,24.0,23.0],
 (12,5):[1.0,77.0,24.0,22.0],(12,6):[26.0,77.0,24.0,22.0],(12,7):[52.0,77.0,24.0,22.0],(12,8):[75.0,77.0,24.0,22.0],
 (8,19):[33.6,8.0,32.8,30.5],(8,10):[0.8,38.5,32.8,30.0],(8,11):[0.8,38.5,32.8,30.0],(8,12):[0.8,38.5,32.8,30.0],(8,13):[0.8,38.5,32.8,30.0],
 (8,14):[33.6,38.5,32.8,30.0],(8,15):[66.4,38.5,32.8,30.0],
 (8,16):[33.6,68.5,32.8,30.0],(8,17):[33.6,68.5,32.8,30.0],(8,18):[33.6,68.5,32.8,30.0],
 (7,10):[33.6,8.0,32.8,30.5],(7,11):[0.8,38.5,32.8,30.0],(7,12):[0.8,68.5,32.8,30.0],
 (2,1):[0.5,31.5,32.0,31.5],(2,2):[33.3,31.5,32.0,31.5],(2,3):[66.3,31.5,33.0,31.5],
 (2,4):[0.5,64.5,32.0,29.5],(2,5):[33.3,64.5,32.0,29.5],(2,6):[66.3,64.5,33.0,29.5],
}

PAGE_GRID = {4: ([0.128, 0.503, 0.778], [0.370, 0.272, 0.215])}

def box(idx, page=None):
    if (page, idx) in BOXES:
        return BOXES[(page, idx)]
    ys, hs = PAGE_GRID.get(page, (YS, HS))
    r, c = divmod(idx - 1, 3)
    return [round(XS[c]*100, 1), round(ys[r]*100, 1), round(WS*100, 1), round(hs[r]*100, 1)]

def build():
    out = []
    for (page, idx) in sorted(P):
        name, name_en, price, old, disc, cat, size, pack = P[(page, idx)]
        r = OrderedDict()
        r['store'] = STORE; r['name'] = name
        r['price'] = float(price); r['oldPrice'] = float(old) if old else None
        r['startDate'] = START; r['endDate'] = END; r['dateText'] = DATE_TEXT
        r['endType'] = 'date'; r['category'] = cat; r['image'] = ''
        r['size'] = size; r['alsoAt'] = []
        r['srcPage'] = '%s/p%02d' % (DIR, page); r['flyerFile'] = '%s/p%02d.jpg' % (DIR, page)
        r['srcBox'] = box(idx, page); r['pageNo'] = page; r['srcWeb'] = URL
        r['id'] = 'lulu-grc-p%02d-%02d' % (page, idx); r['flyer'] = 'lulu-ahlan-ramadan-savers-food-grocery'
        r['namePrinted'] = name_en
        calc = round((old - price) * 100.0 / old, 1) if old else None
        r['printedDiscount'] = disc
        r['packCount'] = pack; r['unitPrice'] = None; r['discountCalc'] = calc
        if size == '١ كجم':
            r['unitPrice'] = float(price); r['unitBasis'] = 'كجم'; r['unitType'] = 'وزن'
            r['sizeUnit'] = 'g'; r['sizeValue'] = 1000.0
        elif size == '١٠٠٠-١١٠٠ جم':
            r['unitPrice'] = round(float(price) * 1000.0 / 1000.0, 2); r['unitBasis'] = 'كجم'; r['unitType'] = 'وزن'
            r['sizeUnit'] = 'g'; r['sizeValue'] = 1000.0
        elif size == '١ لتر':
            r['unitPrice'] = float(price); r['unitBasis'] = 'لتر'; r['unitType'] = 'حجم'
            r['sizeUnit'] = 'ml'; r['sizeValue'] = 1000.0
        out.append(r)
    return out

if __name__ == '__main__':
    rows = build()
    if '--apply' in sys.argv:
        p = os.path.join(HERE, 'offers.json'); data = json.load(open(p, encoding='utf-8'))
        data = [o for o in data if not str(o.get('id', '')).startswith('lulu-grc-')] + rows
        open(p, 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied', len(rows), 'total', len(data))
    else:
        print('rows', len(rows))
