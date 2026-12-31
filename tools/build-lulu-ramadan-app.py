#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""لولو — Ahlan Ramadan Savers (أجهزة ومنزل) — ٣٠ ديسمبر ٢٠٢٦ ← ٥ يناير ٢٠٢٧ — ٣٠ صفحة، شبكة ٣×٣."""
import json, os, sys
from collections import OrderedDict
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'لولو'
SLUG = 'lulu/ahlan-ramadan-savers-appliances-home'
DIR = 'magazines/' + SLUG
URL = 'https://www.wowdeals.me/eg/lulu/catalogs/ahlan-ramadan-savers-appliances-home'
START, END = '2026-12-30', '2027-01-05'
DATE_TEXT = '٣٠ ديسمبر ٢٠٢٦ — ٥ يناير ٢٠٢٧'
XS = [0.004, 0.334, 0.664]; WS = 0.328
XS2 = [0.020, 0.512]; WS2 = 0.478
TWO_COL = {16, 17, 18, 19, 20, 21, 22, 23, 24, 25}
YS = [0.082, 0.390, 0.686]; HS = [0.306, 0.294, 0.288]
HOME = 'منزل وأجهزة'; ELEC = 'إلكترونيات'; FURN = 'مفروشات'; CARE = 'العناية الشخصية'
# (page, idx): (name_ar, name_en, price, old, discount_printed, category, size, pack)
P = {
 (2,1): ('طبق تقديم روزا سيزون ٣٣ سم', 'Rosa Srvce.Plate Season 33cm', 329, 399, 18, HOME, '٣٣ سم', None),
 (2,2): ('صينية تقديم روزا سيزون مستطيلة', 'Rosa Oven Tray Season Rectangular', 589, 659, 11, HOME, '', None),
 (2,3): ('وعاء روز مزود بغطاء', 'Rosa Prc.Bowl with Lid', 449, 599, 25, HOME, '', None),
 (2,4): ('طبق تقديم روزا على شكل هلال', 'Rosa Srvce.Plate Season', 569, 649, 12, HOME, '', None),
 (2,5): ('طقم شاي روزا ٦ قطع', 'Rosa Tea Set 6Pc Season', 489, 549, 11, HOME, '', 6),
 (2,6): ('وعاء روز مع غطاء طقم مكون من قطعتين', 'Rosa Prc.TmryBowl W/Lid 2p', 289, 369, 22, HOME, '', 2),
 (2,7): ('كوب روزا', 'Rosa Porcln.Mug Season', 119, 149, 20, HOME, '', None),
 (2,9): ('مبخرة وسط رمضان', 'Medium Ramadan Incense Burner', 99, 149, 34, HOME, '', None),
 (3,1): ('فانوس رمضان كرم ٩٩٣', 'Karam Ramadan Fanous Lantern 993', 329, 399, 18, HOME, '', None),
 (3,2): ('فانوس رمضان ٩٧٩', 'Karam Ramadan Fanous Lantern 979', 1569, 1899, 17, HOME, '', None),
 (3,3): ('فانوس رمضان ٩٣١', 'Karam Ramadan Fanous Lantern 931', 1179, 1499, 21, HOME, '', None),
 (3,4): ('فانوس رمضان ٨٣٢', 'Karam Ramadan Fanous Lantern 832', 639, 999, 36, HOME, '', None),
 (3,5): ('فانوس رمضان ١٨٦٢', 'Karam Ramadan Fanous Lantern 1862', 319, 449, 29, HOME, '', None),
 (3,6): ('فانوس رمضان ٦٠٢٨', 'Karam Ramadan Fanous Lantern 6028', 189, 219, 14, HOME, '', None),
 (3,7): ('فانوس رمضان قطار ٠٤٢', 'Karam Ramadan Fanous Lantern 042', 279, 299, 7, HOME, '', None),
 (3,8): ('فانوس رمضان شخصيات ٥٦٧', 'Karam Ramadan Fanous Lantern 567', 429, 499, 14, HOME, '', None),
 (3,9): ('فانوس رمضان أشكال ٠٩٢', 'Karam Ramadan Fanous Lantern 092', 409, 479, 15, HOME, '', None),
 (4,1): ('شلتة قطن ٤٥×٤٥', 'Cotton Cushion 45*45', 139, 199, 30, FURN, '٤٥×٤٥', None),
 (4,2): ('مسند كرسي ٣ سم', 'Chair Cushion 3cm', 259, 299, 13, FURN, '٣ سم', None),
 (4,3): ('بوف اسطوانى', 'Penguin round Pouf', 229, 299, 23, FURN, '', None),
 (4,4): ('مفارش سفرة نقشة رمضان ٢٥×١٤٠', 'Runner Ramadan Style 25*140', 119, 199, 40, FURN, '٢٥×١٤٠', None),
 (4,5): ('سجادة صلاة كبيرة ٦٦×١١٦ سم ألوان متعددة', 'Penguin Prayer Mat - large 66*116 cm - Multi Colors', 199, 249, 20, FURN, '٦٦×١١٦ سم', None),
 (4,6): ('مفارش طاولة بلاستيك ١٠٠×١٣٥ نقشة رمضان', 'Ramadan Plastic Tablecloth 100*135', 149, 199, 25, FURN, '١٠٠×١٣٥', None),
 (4,7): ('بيج ام اطفال وتر بروف', 'Water proof - kids Beanbag', 219, 289, 24, FURN, '', None),
 (4,8): ('فانوس عروسة رمضان ٦١٧', 'Karam Ramadan Fanous Lantern 617', 359, 399, 10, HOME, '', None),
 (4,9): ('فانوس رمضان أشكال ٢٤٢', 'Karam Ramadan Fanous Lantern 242', 369, 419, 12, HOME, '', None),
 (5,1): ('طبلية رمضان نغم', 'Light-Up Ramadan Drum', 49, 79, 38, HOME, '', None),
 (5,2): ('أشكال رمضانية', 'Ramadan Decorative Shapes 1', 59, 79, 25, HOME, '', None),
 (5,3): ('ميدالية رمضان', 'Karam Keychain', 19, 25, 24, HOME, '', None),
 (5,4): ('بلورة اشكال رمضان', 'Karam Ramadan Fanous Lantern-517', 599, 699, None, HOME, '', None),
 (5,5): ('سريا فانوس', 'Karam Decorative lights-192', 129, 159, 19, HOME, '', None),
 (5,6): ('دامسة الدهان', 'Eldhn Beans Cooking Pot 219/01', 419, 499, 16, HOME, '', None),
 (5,7): ('زجاجة مياه زجاجية ١ لتر', 'Znia Gls.Wter Bottl G/Drc tionL', 69, 99, 30, HOME, '١ لتر', None),
 (5,8): ('إبريق زجاجي باشابانتشى مع غطاء بلاستيك ١٠٠٠ مل', 'Psb Jug W/Acrylic Lid 1650CC', 279, 319, 13, HOME, '١٠٠٠ مل', None),
 (5,9): ('ايبريق وينر سعة ١.٧٥ لتر', 'Winner Glass Jug 1.75Ltr-239', 69, 99, 30, HOME, '١.٧٥ لتر', None),
 (6,1): ('إبريق ماء كرافنيا مع ٤ أكواب ٢٠٠٠ مل', 'Karfima Water Jug 1pc 2000mc/red', 169, 199, 15, HOME, '٢٠٠٠ مل', None),
 (6,2): ('دورق ماء كاميل بلاستيك ٢ لتر', 'Kamill Plstc.Water Jug 2lt', 89, 99, 10, HOME, '٢ لتر', None),
 (6,3): ('إبريق بلاستيكي وينر ٢ لتر', 'Winner Plastic Jug 2Ltr-945', 49, 79, 38, HOME, '٢ لتر', None),
 (6,4): ('إبريق وينر مزود بصنبور ٦.٥ لتر', 'Winner Jug W/Faucet 6.5 Lt 876', 249, 299, 17, HOME, '٦.٥ لتر', None),
 (6,5): ('صينية تقديم ستانلس ستيل قطر ٦٢ سم', 'S/S plain 62cm D/Tray', 679, 769, 12, HOME, '٦٢ سم', None),
 (6,6): ('طقم صواني تقديم خشب ٣ قطع', 'Life ServingTray 3pc 628', 259, 299, 13, HOME, '', 3),
 (6,7): ('صينية فرن بيضاوية باريكس ٤٠ سم', 'Pyrex Ovel Roaster 40cm', 1469, 1599, 8, HOME, '٤٠ سم', None),
 (6,8): ('طقم زجاج كريستالي دريم ٧ قطع', 'Dream Crystal Glass 7pc', 249, 299, 17, HOME, '', 7),
 (7,1): ('طقم عشاء دريم من اوكال ٥٨ قطعة أشكال متنوعة', 'Louts Arc.Dinner Set 58Pc', 6500, 8999, 28, HOME, '', 58),
 (7,2): ('رينامورا طقم عشاء ارت فانوس اربع رسومات ٢٤ قطعة', 'rienamora art fashion Dinner set 24pcs', 1499, 3249, 54, HOME, '', 24),
 (7,3): ('طقم عشاء بورسلين ١٦ قطعة أشكال متنوعة', 'Dream Porcelaine Dinner Set 16', 999, 1499, 33, HOME, '', 16),
 (7,4): ('طقم اكواب زجاجية ٦ قطع أشكال متنوعة', 'galaxy Glass Cup 6pc', 149, 199, 25, HOME, '', 6),
 (7,5): ('طقم مج شفاف ٦ قطع', 'Tea Mug 6pc', 99, 159, 38, HOME, '', 6),
 (7,6): ('كوب زجاجي', 'Glass Mug', 19, 29, 34, HOME, '', None),
 (7,7): ('طقم أكواب بورسلين ٣ قطع', 'lotus Porcelain Mug Set 3Pc', 99, 169, 41, HOME, '', 3),
 (7,8): ('طبق فاكهة كريستال أشكال متنوعة', 'Galaxy Serving Tray', 149, 199, 25, HOME, '', None),
 (7,9): ('وعاء تقديم سكر أشكال متنوعة', 'Galaxy Sugar Bowl', 49, 99, 51, HOME, '', None),
 (8,1): ('طقم أواني طهي كوكين عبود ١٦ قطعة', 'cookin aboud granite Cookware 16pc', 12149, 13499, 10, HOME, '', 16),
 (8,2): ('طقم أواني طهي كوكين عبود ٩ قطع', 'Cooking Aboud B/Granite Cookware 9pc', 6659, 7999, 17, HOME, '', 9),
 (8,3): ('طقم أواني طهي كوكين عبود ٢٢ قطعة', 'Pyrex Grant.Cookware 22PcN/B-78', 11399, 16299, 30, HOME, '', 22),
 (8,4): ('طقم أواني طهي من الجرانيت ١٠ قطع', 'Granite Cookware Set 10Pc', 5555, 8299, None, HOME, '', 10),
 (8,5): ('طقم أواني طهي ألفا ٧ قطع ألوان متنوعة', 'Alfa Cook Ware Granite 7Pc', 1999, 2999, 33, HOME, '', 7),
 (8,6): ('طقم صواني فرن ألفا ٣ قطع', 'Alfa OvenTray Season 3pc', 1499, 1999, 25, HOME, '', 3),
 (8,7): ('شوايه مقاس ٣٦ سم', 'Alfa Grill Pan 36cm', 999, 1199, 17, HOME, '٣٦ سم', None),
 (8,8): ('طقم مقالي ٣ قطع', 'Alfa Granite Fryjing Pan 3Pc', 999, 1799, 44, HOME, '', 3),
 (8,9): ('قدر ضغط يدوي ١٢ لتر', 'lines Pressure Cooker Quattro 12lt', 2499, 4999, 50, HOME, '١٢ لتر', None),
 (9,1): ('طقم أوعية طعام ٢٤ قطعة', 'Hoda Food Container 24pc', 199, 299, 33, HOME, '', 24),
 (9,2): ('لوح تقطيع بلاستيكي ٢٤×٣٤ سم', 'Hoda Cutting Board Green', 49, 89, 45, HOME, '٢٤×٣٤ سم', None),
 (9,3): ('طقم أطباق بلاستيكية ٣ قطع', 'Hoda Plastic Dish 3pc', 79, 99, 20, HOME, '', 3),
 (9,4): ('طقم سكاكين دريم ٦ قطع', 'Dream Knife Set 6pc', 999, 1499, None, HOME, '', 6),
 (9,5): ('وعاء فشار واتانيا', 'Watania Pop Corn Container', 39, 59, 34, HOME, '', None),
 (9,6): ('لوتش دريم طقم توابل ٦ قطع', 'Dream Spice Set 6pc', 99, 129, 23, HOME, '', 6),
 (9,7): ('ملعقة تقديم استانلس أشكال متنوعة', 'Stainless Steel Serving Spoon 1Pc', 130, 149, 13, HOME, '', None),
 (9,8): ('ملعقة تقديم المخرقة', 'Tel Serving Spoons', 99, 149, 34, HOME, '', None),
 (9,9): ('قالب كيك من السيليكون', 'Silicone Cake Mould', 49, 89, 45, HOME, '', None),
 (10,1): ('طاولة كي الملابس شاركيا لوكس', 'Sharkia Ironing Board Spr.Lux', 1329, 1499, 11, HOME, '', None),
 (10,2): ('مجفف الملابس شاركيا لون', 'Sharkia Cloth Dryer Color', 1599, 1899, 16, HOME, '', None),
 (10,3): ('منشر غسيل بلاستيك', 'Plastic Cloth Dryer', 799, 899, 11, HOME, '', None),
 (10,4): ('سلة غسيل ألوان متنوعة', 'Laundry Basket Assorted colors', 350, 499, 30, HOME, '', None),
 (10,5): ('علاقات ملابس ٦ قطع', 'Hoda Clothes Hanger 6pc', 100, 149, 33, HOME, '', 6),
 (10,6): ('رف أحذية من الخيزران من الوطنية ٤ أدوار', 'Watania Shoe Rack Ratan 4Tier', 479, 499, 4, HOME, '', None),
 (10,7): ('مساحة بلاط فلاتش برو', 'Elhelal Flash Pro Squeegee', 199, 250, 20, HOME, '', None),
 (10,8): ('مساحة ودلو مسحوق ٥٨٣', 'Mop Bucket W/Strainer 583', 525, 839, 37, HOME, '', None),
 (10,9): ('طقم جاروف وفرشة YB4201', 'Dust Pan Set with Rubber YB4201', 59, 89, 34, HOME, '', None),
 (11,1): ('مخدة الفتال ٨٠٠ جم ٥٠×٧٠ سم', 'AL Fattal Pillow 800g 50x70cm', 150, 199, 25, FURN, '٥٠×٧٠ سم', None),
 (11,2): ('عرض ملاية + ٢ كيس مخدة ألوان متنوعة ١٨٠×٢٤٠', 'AL FATTAL Bed Sheet 180x240', 299, 399, 25, FURN, '١٨٠×٢٤٠ سم', None),
 (11,3): ('طبقة علوية للمرتبة ١٢٠×٢٠٠ سم', 'FB Mattres Topper 120x200cm', 959, 1199, 20, FURN, '١٢٠×٢٠٠ سم', None),
 (11,4): ('مرتبة أوميجا ١٢٠×١٩٥ سم', 'FB Mattres Omega 120x195cm', 6540, 6999, 7, FURN, '١٢٠×١٩٥ سم', None),
 (11,5): ('لحاف ميكرو فايبر مطبوع ديل فوربيد ٢٢٥×٢٣٥ سم', 'Forbed Comforter Plain 225x235cm', 649, 999, 35, FURN, '٢٢٥×٢٣٥ سم', None),
 (11,6): ('بطانية مرانو بنقوش بارزة ٢٢٠×٢٤٠ سم', 'Mrano Blanket Engraved 220x240', 1349, 1599, 16, FURN, '٢٢٠×٢٤٠ سم', None),
 (11,7): ('دقاية جاكار ١٨٠×٢٢٠ سم', 'Al Fattal Fleece Blanket Jakar 180x220', 385, 499, 23, FURN, '١٨٠×٢٢٠ سم', None),
 (11,8): ('طقم مناشف مطبخ ٥٠×٨٠ سم قطعتين', 'A/F Kitchen Towel 50x80 2PC-268', 149, 250, 40, FURN, '٥٠×٨٠ سم', 2),
 (11,9): ('عرض ٣ فوط مطبخ ٥٠×٩٠ سم', 'Kitchen Towel 50x90 3PC', 199, 299, 33, FURN, '٥٠×٩٠ سم', 3),
 (12,1): ('أشكال دبدوب مقاس وسط', 'Assorted Plushies Medium Size', 150, 199, 25, HOME, '', None),
 (12,2): ('سكوتر معدني 441', 'Karam Metal Scooter 441', 549, 799, 31, HOME, '', None),
 (12,3): ('جيتار', 'Guitar', 289, 329, 12, HOME, '', None),
 (12,4): ('مجموعة سيارات سباق معدنية للأطفال ١٠ قطع', 'Race cars for kids', 425, 499, 15, HOME, '', 10),
 (12,5): ('حذاء تزلج بعجلات (باتيناج) أزرق-أحمر-أسود', 'Skating Shoes', 825, 999, 17, HOME, '', None),
 (12,6): ('مجموعة لصنع الأوشحة والمجوهرات للبنات', 'Girls Accessory Set', 185, 250, 26, HOME, '', None),
 (12,7): ('لعبة شنطة خرز واكسوار بناتي', 'Accessories Bag', 350, 399, 12, HOME, '', None),
 (12,8): ('دمية للبنات قطعة واحدة أشكال متنوعة', 'Baby Doll', 150, 169, 12, HOME, '', None),
 (12,9): ('كرة قدم', 'Football Play', 149, 189, 21, HOME, '', None),
 (13,1): ('سائل تبريد المحرك ٥ لتر أحمر أو أخضر', 'CGS Engine Coolant 5L Red', 199, 299, 33, HOME, '٥ لتر', None),
 (13,2): ('شامبو للسيارات وسائل غسل الزجاج الأمامي', 'E/House Car Shampoo + Car Wash', 250, 289, 13, HOME, '', None),
 (13,3): ('سائل غسيل السيارات ١ لتر', 'CGS Car Wash 1L', 69, 99, 30, HOME, '١ لتر', None),
 (13,4): ('منظف وملمع إطارات ٢×١٣٠٠ مل', 'TDR TireFoam Cleaner 2pc 1300ml', 319, 399, 20, HOME, '١٣٠٠ مل', 2),
 (13,5): ('معطر جو للسيارات تشكيلة متنوعة', 'CGS Car Air Freshener 1pc', 69, 85, 19, HOME, '', None),
 (13,6): ('مكنسة كهربائية للسيارة', 'CGS Car Vacuum Cleaner MC', 3459, 4569, 24, HOME, '', None),
 (13,7): ('ريشة مساحة زجاج أمامي للسيارة', 'Car Windshield Wiper', 199, 249, 20, HOME, '', None),
 (13,8): ('فلتر أكوا تريكس ٣ مراحل قاعدة واحدة', 'Aqua Trew Filter 3 Stage 1 Base Box', 799, 999, 20, HOME, '', None),
 (13,9): ('فلتر تانك ٧ مراحل', 'TANK FILTER 7STAGE', 3479, 4729, 26, HOME, '', None),
 (14,1): ('مشاية النساجون ٨٠×٥٠ سم', 'Nasagon Door Mat 80 x 50', 50, 99, 49, FURN, '٨٠×٥٠ سم', None),
 (14,2): ('سجادة النساجون ١٢٠×٦٥ سم', 'OrnCarpet Rerse 120x65', 350, 995, None, FURN, '١٢٠×٦٥ سم', None),
 (14,3): ('سجادة النساجون ١٦٠×٤٠ سم', 'Oriental Weavers Carpet Goblan Lawes 40x160', 95, 155, 39, FURN, '١٦٠×٤٠ سم', None),
 (14,4): ('كليم مقاس ١٠٠×١٥٠', 'Mac Carpet Kilim Dots 100x150', 619, 799, 23, FURN, '١٠٠×١٥٠', None),
 (14,5): ('كوشن ٤٥×٤٥ سم', 'ForBed Cushion 45x45cm', 199, 250, 20, FURN, '٤٥×٤٥ سم', None),
 (14,6): ('ستارة من الكتان مقاس ١٣٥×٢٥٠ أشكال متنوعة', 'NghW/Curtain linen 135x250-172', 399, 569, 30, FURN, '١٣٥×٢٥٠ سم', None),
 (14,7): ('بطانية منتر فليس مقاس ١٨٠×٢٢٠ أشكال متنوعة', 'Mntr Fleec.Blanket 180x220', 319, 399, 20, FURN, '١٨٠×٢٢٠ سم', None),
 (14,8): ('طقم سجادة حمام ٣ قطع أشكال متنوعة', 'Bath Mat Set Digital 3Pc', 249, 299, 17, FURN, '', 3),
 (14,9): ('ستارة استحمام ١٨٠×٢٠٠ سم', 'Shower Curtain 180x200cm', 269, 359, 25, FURN, '١٨٠×٢٠٠ سم', None),
 (15,1): ('ليستر حقيبة سفر صغيرة', 'Lester Hard Trolley Small', 1399, 1599, 13, HOME, '', None),
 (15,2): ('ليستر حقيبة سفر وسط', 'Lester Hard Trolley Medium', 2049, 2499, 18, HOME, '', None),
 (15,3): ('ليستر حقيبة سفر كبيرة', 'Lester Hard Trolley Large', 2759, 3499, None, HOME, '', None),
 (15,4): ('ليستر طقم شنط سفر ٣ قطع S.M.L', 'Lester Trolley Bag Set 3Pc S.M.L', 4999, 5499, 9, HOME, '', 3),
 (15,5): ('شواية بورسلين من لوتش ٢٧ سم', 'Louts Porcelain Grill 27cm', 499, 899, 44, HOME, '٢٧ سم', None),
 (15,6): ('فحم ايكو ١ كجم', 'BBQ Charcoal 1Kg', 129, 165, 22, HOME, '١ كجم', None),
 (15,7): ('عيدان شواء خشب وسط ٧٥', 'Ahly BBQ Kabab Sticks Medium 75', 9, 19, 53, HOME, '', None),
 (15,8): ('عرض شواية ٤ قطع', 'Grill bundle 4pc', 499, 599, 17, HOME, '', 4),
 (15,9): ('ترابيزة + ٢ كرسي', 'Safer Rttn 2Chair +Table Set', 1869, 2099, 11, FURN, '', None),
 (16,1): ('غلاية مياه كهربائية استانلس ١.٨ لتر ١٥٠٠ وات فضي وأسود', 'Star Tech Electric Water Kettle 1.8 Liters 1500 Watt Silver and Black', 299, 399, 25, ELEC, '١.٨ لتر', None),
 (16,2): ('غلاية كهربائية من الفولاذ المقاوم للصدأ ١.٥ لتر فضي', 'Flamngo FM3000 stainless steel electric kettle 1.5 liters silver', 229, 349, 34, ELEC, '١.٥ لتر', None),
 (16,3): ('غلاية مياه كهربائية زادا ١.٥ لتر ١٥٠٠ وات', 'Zada Electric Kettle 1.5 Liter 1500 W ZKT-150SS', 299, 399, 25, ELEC, '١.٥ لتر', None),
 (16,4): ('ستار تك غلاية كهربائية زجاجية سعة ٢.٢ لتر', 'Star Tech Electric Glass Kettle 2.2 Liters Clear 220watt', 499, 849, 41, ELEC, '٢.٢ لتر', None),
 (16,5): ('ستار تك ماكينة قهوة تركي سعة ٥ أكواب', 'Star Tech plastic Turkish Coffee Pot 5 Cups 350 Watt', 199, 299, 33, ELEC, '', None),
 (16,6): ('غلاية كهربائية تيفال أسود ١.٥ لتر', 'Tefal Thermo Protect Double Layer Kettle 1.5L Black KO1408E0', 2399, 2999, 20, ELEC, '١.٥ لتر', None),
 (17,1): ('ماكينة أوكا قهوة تركي أسود ذهبي', 'Azm OkkaTrk Coffee Maker OK004/T BkGd', 2999, 3999, 25, ELEC, '', None),
 (17,2): ('ماكينة قهوة أوكا إليت أوتوماتيك', 'OKKA ELIT Automatic Turkish Coffee Machine OK0040', 14999, 20799, 28, ELEC, '', None),
 (17,3): ('محضر طعام إيدو ١٠٠٠ وات + مكواة بخار إيدو ٢٢٠٠ وات', 'Food Processor IDO 1000W 25 Functions + Steam Iron IDO 2200W', 3799, 5399, 30, ELEC, '', None),
 (17,4): ('خلاط سوناي ٥٠٠ وات أسود وأبيض', 'Sonai Countertop Blender 500 W Black White MAR-2510', 1099, 1699, 35, ELEC, '', None),
 (17,5): ('خلاط مولينكس ٤٠٠ وات أبيض', 'Moulinex Countertop Blender 400 W White LM2411EG', 1299, 1999, 35, ELEC, '', None),
 (17,6): ('شواية تيفال إيزي فراي جريل XXL رقمية ٦.٥ لتر', 'Tefal Easy FryGrill XXL Digital 6.5 L 1800 W EY8018EG', 7699, 12999, 41, ELEC, '٦.٥ لتر', None),
 (18,1): ('قلاية هوائية بدون زيت شارب ١٨٠٠ وات', 'Sharp Air Fryer KF-AF70RT-ES2', 8399, 9999, 16, ELEC, '', None),
 (18,2): ('قلاية إي دي إير فراير ١٠ لتر ٢٤٠٠ وات أسود', 'IDO AirFryer AF26002D-BK 10L', 7699, 9999, 23, ELEC, '١٠ لتر', None),
 (18,3): ('ميكرويف بدون شواية ميديا سعة ٢٠ لتر ٧٠٠ وات أسود', 'Midea Microwave Oven MM720C2VR 20L', 4299, 5399, 20, ELEC, '٢٠ لتر', None),
 (18,4): ('ميكرويف ميديا ميكانيكي سولو ٢٥ لتر', 'Midea Microwave Oven MM8P022VV 25L', 5199, 6199, 16, ELEC, '٢٥ لتر', None),
 (18,5): ('ميكرويف تورنيدو سولو ٢٥ لتر ٩٠٠ وات أسود', 'TORNADO Microwave Solo 25 Liter 900 Watt TMDS-25EL-BKS', 7599, 8199, None, ELEC, '٢٥ لتر', None),
 (18,6): ('ميكرويف بدون شواية توشيبا سعة ٤٥ لتر', 'Toshiba Microwave Oven ML3-EM45PFI(MB) 45L', 9699, 11999, 19, ELEC, '٤٥ لتر', None),
 (19,1): ('فرن تورنيدو كهرباء سعة ٤٨ لتر ١٨٠٠ وات مع مجموعة شواء', 'TORNADO Elec.Oven TEO-48DGE(K) 48L', 4499, 5499, 18, ELEC, '٤٨ لتر', None),
 (19,2): ('تلاجة توشيبا ٥٣٥ لتر انفرتر فضي', 'Toshiba 535 Liter Inverter Refrigerator Silver GR-RT702WE-PMN(57)', 39199, 42999, 9, ELEC, '٥٣٥ لتر', None),
 (19,3): ('تلاجة توشيبا أوريجين انفرتر ٤٦٥ لتر استانلس ستيل', 'Toshiba Refrigerator Origin Inverter GR-RT558WE-PMN(57)', 26999, 29999, 10, ELEC, '٤٦٥ لتر', None),
 (19,4): ('تلاجة زانوسي نوفروست ٤٦٣ لتر فضي', 'Zanussi No-Frost Refrigerator 463 Liters ZTB60025A', 27999, 29999, 7, ELEC, '٤٦٣ لتر', None),
 (19,5): ('تلاجة زانوسي نوفروست ٣٣٨ لتر فضي', 'Zanussi No-Frost Refrigerator 338 Liters ZTB40025A', 19989, 22499, 11, ELEC, '٣٣٨ لتر', None),
 (19,6): ('تلاجة ميديا ٣٧٩ لتر نوفروست انفرتر فضي', 'Midea Refrigerator 379 Liters MDRT533MMN46DO', 19299, 23499, 18, ELEC, '٣٧٩ لتر', None),
 (20,1): ('تلاجة ميديا بابين ٥٠٥ لتر نوفروست فضي', 'Midea No-Frost Refrigerator 505 Liters MDRT689MMN46DO', 28999, 30999, 6, ELEC, '٥٠٥ لتر', None),
 (20,2): ('ديب فريزر توشيبا ٢٣٨ لتر', 'Toshiba U/Freezer GRRU312WEDMN(57) 238L', 28449, 30499, 7, ELEC, '٢٣٨ لتر', None),
 (20,3): ('بوتاجاز غاز زانوسي ٥ شعلة ستانلس ستيل', 'ZANUSSI Steel Plus Gas Cooker 5 Burners ZCG922A6XB', 14999, 17999, 17, ELEC, '', None),
 (20,4): ('بوتاجاز غاز زانوسي ٤ شعلة ستانلس ستيل', 'ZANUSSI Steel Cooker 4 Burners ZCG622A6XB', 9999, 12499, 20, ELEC, '', None),
 (20,5): ('بوتاجاز توشيبا غاز ٩٠ سم ديجيتال رمادي', 'Toshiba Gas Cooker 90MG5GEMG90x60.5B', 22999, 25499, 10, ELEC, '', None),
 (20,6): ('بوتاجاز ميديا ٦٠ سم أمان كامل', 'MidC/RngMFOMG24TESSVT 60x60.4B', 11499, 12499, 8, ELEC, '', None),
 (21,1): ('تيفال مكنسة كهربائية تنظيف تيربو', 'Tefal Canister Compact PowerVacuum Cleaner Turquoise - TW3751EG', 4999, 6999, 29, HOME, '', None),
 (21,2): ('بي تك مكنسة كهربائية ٢٠٠٠ وات', 'BTC Vacuum Cleaners VC-208VN 2000W', 4199, 5999, 30, HOME, '', None),
 (21,3): ('ميديا مكنسة كهربائية ٣ لتر ١٨٠٠ وات ١٢ برنامج', 'Midea Vacuum Cleaners V/Cleaner 16A 1800W', 4199, 5499, 24, HOME, '٣ لتر', None),
 (21,4): ('باناسونيك مكنسة كهربائية ١٧٠٠ وات', 'Panasonic Vacuum Cleaners 1700 Watt-Red - MC-CG525', 6666, 7999, None, HOME, '', None),
 (21,5): ('هاير غسالة فوق أوتوماتيك ١٠ كجم فضي غامق', 'Haier Top Loading Washing Machine-MchHWM100-316S6', 12999, 14999, 13, HOME, '١٠ كجم', None),
 (21,6): ('توشيبا غسالة تحميل علوي انفرتر رمادي', 'TOSHIBA Top Loading Washing Inverter motor - Morandi Grey', 21499, 24499, 12, HOME, '', None),
 (22,1): ('ميديا غسالة أطباق ١٣ فرد فضي', 'Midea Dishwasher - 13 Persons Silver - MDWPF133C(S)-W-EG', 16999, 21999, 23, HOME, '١٣ فرد', None),
 (22,2): ('شارب غسالة أطباق ١٣ فرد ٦٠ سم شاشة رقمية ٨ برامج', 'Sharp Dish Washer QW-V813-SS2 8Pg', 29239, 32999, 11, HOME, '٦٠ سم', None),
 (22,3): ('زانوسي غسالة ملابس ٩ كجم تحميل أمامي ١٢٠٠ لفة', 'ZANUSSI W/M ZWF9221SD7 INV 9Kg', 20499, 23499, 13, HOME, '٩ كجم', None),
 (22,4): ('هوفر غسالة فول أوتوماتيك ٧ كجم انفرتر سيلفر', 'Hoover Fully Automatic Washing Machine 7kg Inverter Motor Silver H3WS17TMF3R-ELA', 18999, 22999, 17, HOME, '٧ كجم', None),
 (22,5): ('فريش غسالة فول أوتوماتيك ٨ كجم انفرتر فضي', 'FRESH-8Kg FL W/Mch.W8DD1255G1-DS', 21999, 25299, 13, HOME, '٨ كجم', None),
 (22,6): ('زانوسي غسالة ملابس ٧ كيلو أوتوماتيك ١٠٠٠ لفة', 'Zns FL W/Mh ZWF7240SS6(453)7Kg', 15299, 17499, 13, HOME, '٧ كيلو', None),
 (23,1): ('زانوسي سخان كهرباء ٥٠ لتر ديجيتال', 'ZANUSSI WH NEPTUNE 50L DIGITAL', 4399, 5999, 27, HOME, '٥٠ لتر', None),
 (23,2): ('أوليمبيك سخان كهربائي هيرو ٥٠ لتر ١٥٠٠ وات', 'Olympic Electric Water Heater Hero 50 liter Mechanical Control-1500 Watt - 945105411', 4199, 5199, 19, HOME, '٥٠ لتر', None),
 (23,3): ('بي تك سخان مياه يعمل بالغاز ١٠ لتر', 'BTC Gas W/Heater GWH-NE103W 10L', 4499, 5999, 25, HOME, '١٠ لتر', None),
 (23,4): ('أوليمبيك سخان كهربائي هيرو توربو ٥٠ لتر أبيض', 'Olympic Electric Hero Turbo Electric Water Heater, 50 Liter White', 4799, 6399, 25, HOME, '٥٠ لتر', None),
 (23,5): ('زادا دفاية هالوجين ١٥٠٠ وات أسود', 'Zada Quartz Heater 1500 Watt, Black - ZQH-110', 549, 699, 21, HOME, '', None),
 (23,6): ('تاتش مدفأة مزودة بمراوح ٢٠٠٠ وات أبيض', 'Touch Fan Heater - 2000 Watt White - 41109', 1129, 1499, 25, HOME, '', None),
 (24,1): ('تاتش مدفأة كهربائية ٢٠٠٠ واط أبيض', 'Touch Fan Heater 41111', 1609, 1999, 20, HOME, '', None),
 (24,2): ('سونال دفاية كهرباء ٢٠٠٠ وات', 'Sonal Fan Heater MAR 910 2000W', 999, 1499, 33, HOME, '', None),
 (24,3): ('ميديا تك دفاية سيراميك ٢٠٠٠ وات عمودية سوداء', 'Ceramic Heater MediaTek 2000 Watt Vertical MT-TCH010 - Black', 4299, 4999, 14, HOME, '', None),
 (24,4): ('بلاك اند ديكر مدفأة زيت ٩ ريشة ٢٠٠٠ وات أسود', 'Black & Decker OR09OD-B9 Oil Radiator Heater, 9 Fin - 2000 Watt - Black', 9599, 11999, 20, HOME, '', None),
 (24,5): ('آي دي أو مدفأة زيت ديجيتال ٩ ريشة', 'IDO Oil Radiator DOH9F WH 9Fin', 7599, 9799, 22, HOME, '', None),
 (25,1): ('آي دي أو مدفأة زيت ديجيتال ١١ ريشة', 'IDO Oil Radiator DOH11F WH 11Fin', 8599, 10999, 22, HOME, '', None),
 (25,2): ('آي دي أو مدفأة زيت ديجيتال ١٣ ريشة', 'IDO Oil Radiator DOH13F WH 13Fin', 9599, 11999, 20, HOME, '', None),
 (25,3): ('آي دي أو مكواة بخار قاعدة سيراميك أخضر وأسود', 'IDO Steam Iron SI2200 MGR 2200W', 1045, 1499, 30, HOME, '', None),
 (25,4): ('آي دي أو مكواة بخار أزرق ورمادي خزان ٤٠٠ مل', 'IDO Steam Iron SI2400 BGY 2400W', 1395, 1799, 22, HOME, '٤٠٠ مل', None),
 (25,5): ('باناسونيك مكواة بخار أبيض وأزرق', 'Panasonic Steamiron NI-S430GTD-2300W', 1749, 1999, 13, HOME, '', None),
 (25,6): ('فلامنجو مكواة بخار ٣٠٠٠ وات أسود وأبيض', 'Flamingo Steam Iron 3000W', 1075, 2199, 51, HOME, '', None),
 (26,1): ('سامسونج شاشة سمارت ٣٢ بوصة', 'Samsung Smart TV 32H5000F', 9299, 10999, 15, ELEC, '٣٢ بوصة', None),
 (26,2): ('اى تى اى تلفزيون بدون اطار ٣٢ بوصة', 'ATA 32-Inch HD Frameless Standard LED TV - ATA32HLN', 4699, 6999, 33, ELEC, '٣٢ بوصة', None),
 (26,3): ('سامسونج شاشة سمارت ٤٣ بوصة', 'Samsung LED TV UA43F6000FUXEG 43in', 14999, 16999, 12, ELEC, '٤٣ بوصة', None),
 (26,4): ('هاير شاشة سمارت ٤ كي كيو لد ٤٣ بوصة', 'Haier QLED 4K TV H43S80G', 14799, 15999, 8, ELEC, '٤٣ بوصة', None),
 (26,5): ('سامسونج شاشة سمارت ٤ كي ٥٠ بوصة', 'Samsung Smart 4K TV 50U8000H', 18999, 22499, 16, ELEC, '٥٠ بوصة', None),
 (26,6): ('هاير شاشة سمارت ٤ كي ٥٥ بوصة', 'Haier Smart TV 4K H55K85G', 18999, 23999, 21, ELEC, '٥٥ بوصة', None),
 (26,7): ('سامسونج شاشة سمارت ٤ كي ٥٥ بوصة', 'Samsung Smart 4K TV 55U8000H', 21999, 24999, 12, ELEC, '٥٥ بوصة', None),
 (27,1): ('سامسونج شاشة سمارت ٤ كي ميني لد ٥٥ بوصة', 'Samsung Smart 4K TV 55M70H', 24999, 41999, 40, ELEC, '٥٥ بوصة', None),
 (27,2): ('سامسونج شاشة سمارت ٤ كي ميني لد ٦٥ بوصة', 'Samsung Smart 4K TV 65M70H', 31599, 35999, None, ELEC, '٦٥ بوصة', None),
 (27,3): ('سامسونج شاشة سمارت ٤ كي ٦٥ بوصة', 'Samsung Smart 4K TV 65U8000H', 27499, 34999, None, ELEC, '٦٥ بوصة', None),
 (27,4): ('سامسونج شاشة سمارت ٤ كي ٩٨ بوصة', 'Samsung LED TV UA98DU9000UXEG 98in', 104999, 129999, 19, ELEC, '٩٨ بوصة', None),
 (27,5): ('سامسونج شاشة OLED ٨٣ بوصة + شاشة سمارت ٣٢ بوصة هدية', 'Samsung OLED TV 83S85H 83in + Samsung Smart TV 32H5000F', 209999, 262499, 21, ELEC, '٨٣ بوصة', None),
 (27,6): ('سامسونج شاشة سمارت ٤ كي ميني لد ٧٥ بوصة', 'Samsung Smart 4K TV 75M70H', 48999, 54999, 11, ELEC, '٧٥ بوصة', None),
 (27,7): ('سامسونج شاشة سمارت ٤ كي ٧٥ بوصة', 'Samsung Smart 4K TV 75U8000H', 37999, 48999, 22, ELEC, '٧٥ بوصة', None),
 (28,1): ('سامسونج موبايل A17 4G 8/256', 'Samsung Mobile A17 4G 8/256G', 16999, 23499, 28, ELEC, '', None),
 (28,2): ('سامسونج موبايل A18 4G 8/256', 'Samsung MobGlaxy A18 4G 8/256G', 20999, None, None, ELEC, '', None),
 (28,3): ('سامسونج موبايل A18 4G 4/128', 'Samsung MobGlaxy A18 4G 4/128G', 13499, None, None, ELEC, '', None),
 (28,4): ('سامسونج موبايل A08 4G 4/128', 'Samsung MobGlaxy A08 4G 4/128G', 11599, None, None, ELEC, '', None),
 (28,5): ('سامسونج موبايل A37 5G 12/256', 'Samsung Mobile A37 A37 12/256 5G', 26999, None, None, ELEC, '', None),
 (28,6): ('سامسونج موبايل A57 5G 12/256', 'Samsung Mobile A57 12/256 5G', 31999, None, None, ELEC, '', None),
 (28,7): ('سامسونج موبايل S26 الترا 5G 12/256', 'Samsung Mobile S26 Ultra 12/256 5G', 72499, None, None, ELEC, '', None),
 (28,8): ('سامسونج موبايل A56 5G 8/256', 'Samsung Mobile A56 A56 8/256 5G', 24999, None, None, ELEC, '', None),
 (29,1): ('لينوفو تابلت إم ١١ ٨ جيجا ١٢٨ جيجا', 'Lenovo Tab M11 8GB Ram 128GB', 15999, 21999, 27, ELEC, '', None),
 (29,2): ('إيميليب ساعة ذكية كي دبليو ٦٦ أسود', 'Imilab Smart Watch KW66-BK', 1099, 1799, 39, ELEC, '', None),
 (29,3): ('ريفرسونج موتيف ٦ برو سمارت ووتش', 'Riversong Motive 6 Pro Smart Watch WT786', 1599, 2099, 24, ELEC, '', None),
 (29,4): ('انكر ايربودز ساوند كور K20i', 'Anker Soundcore K20i', 799, 1099, 27, ELEC, '', None),
 (29,5): ('ديفيا سماعة أذن لاسلكية بلوتوث وقت التشغيل ٧ ساعات', 'Devia TWS-E4 Earphone HP72L', 1249, 1499, 17, ELEC, '', None),
 (29,6): ('لافينتو مكبر صوت بلوتوث ضد الماء ١٠ وات', 'Lavento Blue Tooth Speaker IPX7 SP31B', 999, 1299, 23, ELEC, '', None),
 (29,7): ('ميديا تك نظام مسرح منزلي ٧ قطع أسود', 'Media Tech Home Theatre MTB861', 6599, 8999, 27, ELEC, '', None),
 (29,8): ('سيناتور ريسيفر ميني رقمي', 'Senator Satellite Receiver T11MAX', 1249, 1500, 17, ELEC, '', None),
 (30,1): ('في جي ار ماكينة حلاقة شعر احترافية', 'VGR Shaver Professional Hair', 399, 699, 43, CARE, '', None),
 (30,2): ('في جي ار ماكينة ازالة الشعر ٧ في ١ أبيض وأحمر', 'VGR Generic V-702 Women\'s Epilator', 699, 1099, None, CARE, '', None),
 (30,3): ('في جي ار ماكينة حلاقة شعر احترافية قابلة للشحن', 'VGR Hair Trimmer VGR-055', 449, 849, 47, CARE, '', None),
 (30,4): ('في جي ار ماكينة حلاقة كهربائية احترافية', 'VGR Face&b.Sh... VGR-353', 299, 499, None, CARE, '', None),
 (30,5): ('فرشاة تنعيم الشعر راش براش', 'Rush Brush Hair Straightener Brush V3Pro R.Gd', 3799, 4499, None, CARE, '', None),

}


# ص٢٦–ص٣٠: تخطيطات مختلفة (٣ في الصف الأول + ٢ بعده، أو ٢ ثم ٣، إلخ)
BOXES = {
 (26,1):[1,8.5,32,30],(26,2):[33.5,8.5,32,30],(26,3):[66.5,8.5,32.5,30],
 (26,4):[1,38.5,48.5,29],(26,5):[50,38.5,49,29],
 (26,6):[1,67.5,48.5,31],(26,7):[50,67.5,49,31],
 (27,1):[1,8.5,32,29],(27,2):[33.5,8.5,32,29],(27,3):[66.5,8.5,32.5,29],
 (27,4):[1,37.5,48.5,31],(27,5):[50,37.5,49,31],
 (27,6):[1,68.5,48.5,30],(27,7):[50,68.5,49,30],
 (28,1):[1,8.5,32,29],(28,2):[33.5,8.5,32,29],(28,3):[66.5,8.5,32.5,29],
 (28,4):[1,37.5,32,30],(28,5):[33.5,37.5,32,30],(28,6):[66.5,37.5,32.5,30],
 (28,7):[1,67.5,48.5,31],(28,8):[50,67.5,49,31],
 (29,1):[1,9,48.5,29],(29,2):[50,9,49,29],
 (29,3):[1,38,32,28.5],(29,4):[33.5,38,32,28.5],(29,5):[66.5,38,32.5,28.5],
 (29,6):[1,66.5,32,31.5],(29,7):[33.5,66.5,32,31.5],(29,8):[66.5,66.5,32.5,31.5],
 (30,1):[1,8,48,30.5],(30,3):[1,38.5,48,27.5],(30,4):[1,66,48,32],
 (30,2):[50,12,49,50],(30,5):[50,63,49,32],
}

def box(idx, page=None):
    if (page, idx) in BOXES:
        return BOXES[(page, idx)]
    if page == 24 and idx == 1:            # كارت واحد عريض في الصف الأول
        return [2.0, round(YS[0]*100, 1), 95.6, round(HS[0]*100, 1)]
    if page == 24:
        r, c = divmod(idx - 2, 2)
        return [round(XS2[c]*100, 1), round(YS[r+1]*100, 1), round(WS2*100, 1), round(HS[r+1]*100, 1)]
    if page in TWO_COL:
        r, c = divmod(idx - 1, 2)
        return [round(XS2[c]*100, 1), round(YS[r]*100, 1), round(WS2*100, 1), round(HS[r]*100, 1)]
    r, c = divmod(idx - 1, 3)
    return [round(XS[c]*100, 1), round(YS[r]*100, 1), round(WS*100, 1), round(HS[r]*100, 1)]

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
        r['id'] = 'lulu-rmd-p%02d-%02d' % (page, idx); r['flyer'] = 'lulu-ahlan-ramadan-savers-appliances-home'
        r['namePrinted'] = name_en
        calc = round((old - price) * 100.0 / old, 1) if old else None
        r['printedDiscount'] = disc
        r['packCount'] = pack; r['unitPrice'] = None; r['discountCalc'] = calc
        out.append(r)
    return out

if __name__ == '__main__':
    rows = build()
    if '--apply' in sys.argv:
        p = os.path.join(HERE, 'offers.json'); data = json.load(open(p, encoding='utf-8'))
        data = [o for o in data if not str(o.get('id', '')).startswith('lulu-rmd-')] + rows
        open(p, 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied', len(rows), 'total', len(data))
    else:
        print('rows', len(rows))
