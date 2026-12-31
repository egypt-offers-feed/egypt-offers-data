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
