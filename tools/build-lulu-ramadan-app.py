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
YS = [0.082, 0.390, 0.686]; HS = [0.306, 0.294, 0.288]
HOME = 'منزل وأجهزة'; ELEC = 'إلكترونيات'; FURN = 'مفروشات'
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
}

def box(idx):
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
        r['srcBox'] = box(idx); r['pageNo'] = page; r['srcWeb'] = URL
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
