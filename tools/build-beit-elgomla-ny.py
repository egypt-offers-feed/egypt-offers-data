#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""بيت الجملة — عروض السنة الجديدة ٢٧ ديسمبر ٢٠٢٦ → ٧ يناير ٢٠٢٧ (٤٥ صفحة)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from importlib.machinery import SourceFileLoader
pkey = SourceFileLoader('m', os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                          'build-el-mahlawy-eom.py')).load_module().pkey

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'بيت الجملة'
SLUG = 'beit-elgomla/new-year-offers'
START, END = '2026-12-27', '2027-01-07'
DATETEXT = '٢٧ ديسمبر ٢٠٢٦ – ٧ يناير ٢٠٢٧'
SRCWEB = 'https://www.wowdeals.me/eg/beit-elgomla/catalogs/new-year-offers'
BRANCH = 'جميع فروعنا عدا هايبر دلتا لاند مارك'
BR_CAI = 'جميع فروع القاهرة وشبين الكوم عدا هايبر دلتا لاند مارك'
BR_A2 = 'جميع فروع القاهرة وهايبر العبور وشبين الكوم عدا هايبر دلتا لاند مارك'
PAGE_BRANCH = {3: BR_CAI, 6: BR_CAI, 7: BR_CAI, 9: BR_A2, 10: BR_A2, 11: BR_A2, 12: BR_A2, 13: BR_A2, 22: BR_CAI}
NOTE = {'beit-elgomla-ny-p04-05': 'ربع كيلو زيتون هدية'}
NOOLD = {'beit-elgomla-ny-p04-03', 'beit-elgomla-ny-p04-05', 'beit-elgomla-ny-p07-01', 'beit-elgomla-ny-p14-04', 'beit-elgomla-ny-p22-05'}

# p02 = 939x1173: 2×2 + كارت عريض تحت
_L, _R = [8.0, 0, 39.5, 0], [49.6, 0, 38.8, 0]
def g(col, y, h):
    b = list(_L if col == 'l' else _R); b[1] = y; b[3] = h; return b
def wide(x, w, y, h):
    return [x, y, w, h]

PAGES = {
 2: ('أجبان و لحوم باردة', [
   ("جبن بيضاء مخور", 35.00, 46.25, "", None, None, None, None, None, g('l', 22.0, 22.5)),
   ("بسطرمة بلدي", 132.50, 143.75, "", None, None, None, None, None, g('r', 22.0, 22.5)),
   ("المراعي لانشون بقري ساده - زيتون - بهار", 52.00, 60.75, "", None, None, None, None, None, g('l', 45.1, 22.4)),
   ("اللحيمي لانشون بقري ساده - زيتون - بسطار", 60.00, 70.00, "", None, None, None, None, None, g('r', 45.1, 22.4)),
   ("المراعي صدور رومي جاهز مدخن", 92.00, 107.50, "", None, None, None, None, None, wide(14.4, 69.7, 68.3, 20.9)),
 ]),
 3: ('أجبان و لحوم باردة', [
   ("جبنه ريكفورد دنماركى", 137.50, 148.75, "", None, None, None, None, None, g('l', 22.0, 22.5)),
   ("رويال جبنه جوده هولندى", 112.50, 127.5, "", None, None, None, None, None, g('r', 22.0, 22.5)),
   ("امتثال جبنه فرنساوى", 199.75, 225.0, "", None, None, None, None, None, g('l', 45.1, 22.4)),
   ("شيدر ليون بالاندى", 100.00, 115.0, "", None, None, None, None, None, g('r', 45.1, 22.4)),
   ("رويال جبنة فلمنك هولندى", 137.50, 147.5, "", None, None, None, None, None, wide(14.4, 69.7, 68.3, 20.9)),
 ]),
 4: ('أجبان و لحوم باردة', [
   ("جبنه قشطه بالزيتون", 28.75, 35.0, "", None, None, None, None, None, g('l', 22.0, 22.5)),
   ("كيرى شرائح بسطرمه", 47.50, 62.5, "", None, None, None, None, None, g('r', 22.0, 22.5)),
   ("جبنه فيتا دنماركى", 28.75, None, "", None, None, None, None, None, g('l', 45.1, 22.4)),
   ("سجق بلدى فاخر", 52.50, 65.0, "", None, None, None, None, None, g('r', 45.1, 22.4)),
   ("زيتون دولسى وسط", 70.00, None, "", None, None, None, None, None, wide(14.4, 69.7, 68.3, 20.9)),
 ]),
 5: ('أجبان و لحوم باردة', [
   ("جبنه قريش", 22.50, 26.25, "", None, None, None, None, None, g('l', 22.0, 22.5)),
   ("قنبولو جبنه ملح خفيف", 53.50, 65.0, "", None, None, None, None, None, g('r', 22.0, 22.5)),
   ("ميلكى جبنة بيضاء بالقشطة كامل الدسم", 46.25, 49.75, "", None, None, None, None, None, g('l', 45.1, 22.4)),
   ("ميلكى كيرى طبيعى بالرومى", 46.25, 49.75, "", None, None, None, None, None, g('r', 45.1, 22.4)),
   ("روز جاردن جبنة فلمنك هولندى", 125.00, 139.5, "", None, None, None, None, None, wide(14.4, 69.7, 68.3, 20.9)),
 ]),
 6: ('أجبان و لحوم باردة', [
   ("شيدر احمر طبيعى", 100.00, 125.0, "", None, None, None, None, None, g('l', 22.0, 22.5)),
   ("سالوتى ميلد جبنه شيدر ابيض", 125.00, 137.5, "", None, None, None, None, None, g('r', 22.0, 22.5)),
   ("سالوتى جوده ساده بلوك", 112.50, 122.5, "", None, None, None, None, None, g('l', 45.1, 22.4)),
   ("سالوتى جبنه بارميزان", 249.75, None, "", None, None, None, None, None, g('r', 45.1, 22.4)),
   ("سالوتى ايدام بلوك", 112.50, 122.5, "", None, None, None, None, None, wide(14.4, 69.7, 68.3, 20.9)),
 ]),
 7: ('أجبان و لحوم باردة', [
   ("جبنه جوده اولد", 249.75, None, "", None, None, None, None, None, g('l', 22.0, 22.5)),
   ("سالوتى جبانا بادانو", 287.50, 300.00, "", None, None, None, None, None, g('r', 22.0, 22.5)),
   ("زيتون اسبانى كبير لوكس", 37.50, 43.75, "", None, None, None, None, None, g('l', 45.1, 22.4)),
   ("فريكو جبنه فلمنك", 155.00, 170.00, "", None, None, None, None, None, g('r', 45.1, 22.4)),
   ("زيتون كلاماتا محزى جامبو لوكس", 55.00, 62.50, "", None, None, None, None, None, wide(14.4, 69.7, 68.3, 20.9)),
 ]),
 8: ('جزارة', [
   ("لحم روزيف - التركوت مستورد", 320.00, 350.00, "", None, None, None, None, None, g('l', 22.5, 21.9)),
   ("لحم موزه مستورد", 325.00, 345.00, "", None, None, None, None, None, g('r', 22.5, 21.9)),
   ("لحم مفروم - مكعبات كتف برازيلى", 360.00, 375.00, "", None, None, None, None, None, g('l', 45.0, 21.2)),
   ("ممبار محشى", 120.00, 135.00, "", None, None, None, None, None, g('r', 45.0, 21.2)),
   ("خلطه حواوشى مستورد", 220.00, 245.00, "", None, None, None, None, None, g('l', 67.4, 22.5)),
   ("شاورما لحم متبله", 230.00, 255.00, "", None, None, None, None, None, g('r', 67.4, 22.5)),
 ]),
 9: ('جزارة بلدى', [
   ("مكعبات لحم رقبة بقرى", 515.00, 541.95, "", None, None, None, None, None, g('l', 22.0, 22.5)),
   ("كتف ضانى بلدى", 590.00, 665.00, "", None, None, None, None, None, g('r', 22.0, 22.5)),
   ("كفتة طرب فاخر للشوى", 430.00, 470.00, "", None, None, None, None, None, g('l', 45.1, 22.4)),
   ("لحم رقبة غالى بلدى", 580.00, 650.00, "", None, None, None, None, None, g('r', 45.1, 22.4)),
   ("مكعبات سن بقرى", 500.00, 552.95, "", None, None, None, None, None, wide(14.4, 69.7, 68.3, 20.9)),
 ]),
 10: ('جزارة بلدى', [
   ("لحم كباب طه بقرى", 530.00, 587.95, "", None, None, None, None, None, g('l', 22.0, 22.5)),
   ("كفتة بقرى", 410.00, 445.95, "", None, None, None, None, None, g('r', 22.0, 22.5)),
   ("سجق شرقى", 410.00, 449.95, "", None, None, None, None, None, g('l', 45.1, 22.4)),
   ("فولدو بقرى", 540.00, 579.95, "", None, None, None, None, None, g('r', 45.1, 22.4)),
   ("برجر بقرى", 410.00, 479.95, "", None, None, None, None, None, wide(14.4, 69.7, 68.3, 20.9)),
 ]),
 11: ('دواجن', [
   ("ستيك نعام فريش", 250.00, 265.00, "", None, None, None, None, None, g('l', 22.5, 31.4)),
   ("بفتيك نعام فريش", 250.00, 265.00, "", None, None, None, None, None, g('r', 22.5, 31.4)),
   ("كباب حله نعام فريش", 250.00, 260.00, "", None, None, None, None, None, g('l', 56.8, 31.4)),
   ("موزه نعام فريش", 250.00, 260.00, "", None, None, None, None, None, g('r', 56.8, 31.4)),
 ]),
 12: ('دواجن', [
   ("بط كامل فريش", 129.95, 165.00, "", None, None, None, None, None, g('l', 22.0, 22.5)),
   ("ديك رومى فريش", 259.95, 275.00, "", None, None, None, None, None, g('r', 22.0, 22.5)),
   ("رقاب حلقات رومى فريش", 109.95, 125.00, "", None, None, None, None, None, g('l', 45.1, 22.4)),
   ("وراك رومى فريش", 146.95, 229.00, "", None, None, None, None, None, g('r', 45.1, 22.4)),
   ("دبوس حدر رومك فريش", 177.95, 200.00, "", None, None, None, None, None, wide(14.4, 69.7, 68.3, 20.9)),
 ]),
 13: ('دواجن', [
   ("دجاج ابيض بتتبيله شرقى", 119.95, 150.00, "", None, None, None, None, None, g('l', 22.0, 22.5)),
   ("فيليه دجاج بتتبيله امستردام - زيادي بالروزماري", 224.95, 275.00, "", None, None, None, None, None, g('r', 22.0, 22.5)),
   ("شيش طاووق بتتبيله شرقى - كارى", 184.95, 240.00, "", None, None, None, None, None, g('l', 45.1, 22.4)),
   ("وراك دجاج تندورى", 106.95, 145.00, "", None, None, None, None, None, g('r', 45.1, 22.4)),
   ("شاورما دجاج متبل فريش", 189.95, 240.00, "", None, None, None, None, None, wide(14.4, 69.7, 68.3, 20.9)),
 ]),
 14: ('عطارة', [
   ("ذره فشار", 50.00, 60.00, "", None, None, None, None, None, g('l', 22.5, 21.9)),
   ("كاكاو خام", 57.50, 77.50, "", None, None, None, None, None, g('r', 22.5, 21.9)),
   ("سحلب بودرة البندق", 24.75, 37.50, "", None, None, None, None, None, g('l', 45.0, 21.2)),
   ("مشروب شيكولاته", 58.75, None, "", None, None, None, None, None, g('r', 45.0, 21.2)),
   ("لبن بودره مجفف", 72.50, 77.50, "", None, None, None, None, None, g('l', 67.4, 22.5)),
   ("شوفان", 14.50, 17.50, "", None, None, None, None, None, g('r', 67.4, 22.5)),
 ]),
 15: ('عطارة', [
   ("كورن فليكس شيكولاته", 22.50, 24.00, "", None, None, None, None, None, g('l', 22.5, 21.9)),
   ("حلوى كالدى", 60.00, 70.00, "", None, None, None, None, None, g('r', 22.5, 21.9)),
   ("كاجو محمص مقاس ٢٤", 190.00, 197.00, "", None, None, None, None, None, g('l', 45.0, 21.2)),
   ("فستق جامبو محمص بقشره", 287.50, 300.00, "", None, None, None, None, None, g('r', 45.0, 21.2)),
   ("مقرمشات بريتزل", 23.75, 30.00, "", None, None, None, None, None, g('l', 67.4, 22.5)),
   ("مقرمشات ستيكس نكهات", 23.00, 27.75, "", None, None, None, None, None, g('r', 67.4, 22.5)),
 ]),
 16: ('مجمدات', [
   ("هوت دوج توالى شرقى", 159.95, 215.00, "", None, None, None, None, None, g('l', 22.5, 31.4)),
   ("بانيه دجاج توالى شرقيه بارد - حار", 139.95, 190.00, "", None, None, None, None, None, g('r', 22.5, 31.4)),
   ("بيت الجملة هوت دوج بقري", 129.95, 210.00, "", None, None, None, None, None, g('l', 56.8, 31.4)),
   ("نورى / يونى فود استربس دجاج بارد - حار", 199.95, 260.00, "", None, None, None, None, None, g('r', 56.8, 31.4)),
 ]),
 17: ('مجمدات', [
   ("كوكى دجاج مجمد ١١٠٠ جم", 180.00, 194.75, "١١٠٠ جم", 1100, "g", "كجم", "وزن", None, g('l', 22.0, 22.5)),
   ("نورى استربس - فيليه دجاج مقرمش بارد - حار", 260.00, 320.00, "", None, None, None, None, None, g('r', 22.0, 22.5)),
   ("كوكى استربس سوبر تويز بارد - حار ١ ك", 290.00, 395.00, "١ ك", 1000, "g", "كجم", "وزن", None, g('l', 45.1, 22.4)),
   ("كوكى وجبه دجاج بارد - حار ٣٨٥ جم + بطاطس مجانا", 255.00, 320.00, "٣٨٥ جم", 385, "g", "كجم", "وزن", None, g('r', 45.1, 22.4)),
   ("نورى فرخه بانيه دجاج بارد - حار ٩٠٠ جم", 105.00, 150.00, "٩٠٠ جم", 900, "g", "كجم", "وزن", None, wide(14.4, 69.7, 68.3, 20.9)),
 ]),
 18: ('مجمدات', [
   ("العابد بط مجمد", 125.00, 135.00, "", None, None, None, None, None, g('l', 22.0, 22.5)),
   ("العابد صدور بط مجمد بالعظم", 125.00, 134.00, "", None, None, None, None, None, g('r', 22.0, 22.5)),
   ("عبد ربه ديك رومى مجمد", 265.00, 305.00, "", None, None, None, None, None, g('l', 45.1, 22.4)),
   ("ابو مسلم بط مجمد", 119.95, 120.00, "", None, None, None, None, None, g('r', 45.1, 22.4)),
   ("شهر زاد ملوخيه ٤٠٠ جم", 12.50, 19.50, "٤٠٠ جم", 400, "g", "كجم", "وزن", None, wide(14.4, 69.7, 68.3, 20.9)),
 ]),
 19: ('مجمدات', [
   ("شهر زاد باميه متبله ٤٠٠ جم", 22.00, 32.00, "٤٠٠ جم", 400, "g", "كجم", "وزن", None, g('l', 22.0, 22.5)),
   ("الشهيد محشى كرنب ٧٥٠ جم", 97.95, 105.00, "٧٥٠ جم", 750, "g", "كجم", "وزن", None, g('r', 22.0, 22.5)),
   ("التوالى الشرقيه برجر بقرى ٣٠ ق", 129.95, 198.00, "٣٠ ق", 30, "pcs", "قطعة", "عدد", 30, g('l', 45.1, 22.4)),
   ("الشهيد محشى ورق عنب ٧٥٠ جم", 102.95, 110.00, "٧٥٠ جم", 750, "g", "كجم", "وزن", None, g('r', 45.1, 22.4)),
   ("نورى فرخه برجر لحمه ١ ك", 110.00, 140.00, "١ ك", 1, "kg", "كجم", "وزن", None, wide(14.4, 69.7, 68.3, 20.9)),
 ]),
 20: ('مجمدات', [
   ("المراعى برجر ٤٠ جم (١ ك)", 130.00, 165.00, "١ ك", 1000, "g", "كجم", "وزن", None, g('l', 22.0, 22.5)),
   ("السلام جلاش كيس ٣٥٠ جم", 14.95, 16.50, "٣٥٠ جم", 350, "g", "كجم", "وزن", None, g('r', 22.0, 22.5)),
   ("عشره على عشره سبيط - كاليمارى ٤٠٠ جم", 115.00, 155.00, "٤٠٠ جم", 400, "g", "كجم", "وزن", None, g('l', 45.1, 22.4)),
   ("الجزيره سمك فيليه باسا ابيض ١ ك", 174.95, 210.00, "١ ك", 1000, "g", "كجم", "وزن", None, g('r', 45.1, 22.4)),
   ("عشره على عشره جمبرى مميز ٤٠٠ جم", 275.00, 445.00, "٤٠٠ جم", 400, "g", "كجم", "وزن", None, wide(14.4, 69.7, 68.3, 20.9)),
 ]),
 21: ('مجمدات', [
   ("عشره على عشره جمبرى سكاى كير ٤٠٠ جم", 320.00, 420.00, "٤٠٠ جم", 400, "g", "كجم", "وزن", None, g('l', 22.0, 22.5)),
   ("سى كيوب سلمون فيليه ٥٠٠ جم", 565.00, 620.00, "٥٠٠ جم", 500, "g", "كجم", "وزن", None, g('r', 22.0, 22.5)),
   ("سى كيوب سلمون فيليه بورشن ٣٠٠ جم", 295.00, 345.00, "٣٠٠ جم", 300, "g", "كجم", "وزن", None, g('l', 45.1, 22.4)),
   ("سى كيوب سالمون مدخن ٢٠٠ جم", 385.00, 520.00, "٢٠٠ جم", 200, "g", "كجم", "وزن", None, g('r', 45.1, 22.4)),
   ("عشره على عشره دريهات سالمون ٢٥٠ جم", 240.00, 265.00, "٢٥٠ جم", 250, "g", "كجم", "وزن", None, wide(14.4, 69.7, 68.3, 20.9)),
 ]),
 22: ('مجمدات', [
   ("نور سالمون نرويجى مدخن مجمد ١٠٠ جم", 280.00, 325.00, "١٠٠ جم", 100, "g", "كجم", "وزن", None, g('l', 22.0, 22.5)),
   ("نور سالمون نرويجى مدخن مجمد ٢٠٠ جم", 550.00, 635.00, "٢٠٠ جم", 200, "g", "كجم", "وزن", None, g('r', 22.0, 22.5)),
   ("سولى سالمون هاڤ سايد فيليه بالجلد ٥٠٠ جم", 700.00, 748.95, "٥٠٠ جم", 500, "g", "كجم", "وزن", None, g('l', 45.1, 22.4)),
   ("نور سالمون فيليه نرويجى مجمد ٤٠٠ جم", 570.00, 690.95, "٤٠٠ جم", 400, "g", "كجم", "وزن", None, g('r', 45.1, 22.4)),
   ("سالمون فيليه جنب كامل", 1130.00, None, "", None, None, None, None, None, wide(14.4, 69.7, 68.3, 20.9)),
 ]),
}


def build(pages=None):
    rows = []
    for p in sorted(PAGES):
        if pages and p not in pages:
            continue
        cat, cards = PAGES[p]
        for i, t in enumerate(cards, 1):
            name, price, old, size, sv, su, ub, ut, pc, bx = t[:10]
            rowcat = t[10] if len(t) == 11 else cat
            disc = round((old - price) / old * 100) if old and old > price else None
            rows.append({
                'id': f'beit-elgomla-ny-p{p:02d}-{i:02d}', 'store': STORE, 'name': name,
                'price': price, 'oldPrice': old,
                'startDate': START, 'endDate': END, 'dateText': DATETEXT, 'endType': 'date',
                'category': rowcat, 'image': '', 'size': size,
                'sizeValue': sv, 'sizeUnit': su, 'unitBasis': ub, 'unitType': ut,
                'unitPrice': (round(price / (sv / 1000.0), 2) if su in ('g', 'ml') else (round(price / sv, 2) if su in ('kg', 'l', 'pcs') and sv else None)), 'alsoAt': [],
                'srcPage': f'magazines/{SLUG}/p{p:02d}', 'pageNo': p,
                'flyerFile': f'magazines/{SLUG}/p{p:02d}.jpg', 'srcBox': bx, 'srcWeb': SRCWEB,
                'qtyText': '', 'qtyBasis': 'name', 'pricePerPiece': price,
                'productKey': pkey(name, size), 'availabilityNote': '', 'branchNote': PAGE_BRANCH.get(p, BRANCH),
                'sizeNote': NOTE.get(f'beit-elgomla-ny-p{p:02d}-{i:02d}', ''),
                'noOldPrice': True if f'beit-elgomla-ny-p{p:02d}-{i:02d}' in NOOLD else False,
                'packCount': pc, 'printedDiscount': None, 'printedSavings': None,
                'discountCalc': disc,
            })
    return rows


def main():
    pages = None
    if '--pages' in sys.argv:
        pages = {int(x) for x in sys.argv[sys.argv.index('--pages') + 1].split(',')}
    rows = build(pages)
    for r in rows:
        print(f"{r['id']:24s} {r['price']:>8.2f} old={str(r['oldPrice']):>8s} {r['name'][:40]} box={r['srcBox']}")
    print('total', len(rows))
    if '--apply' in sys.argv:
        path = os.path.join(ROOT, 'offers.json')
        data = json.load(open(path, encoding='utf-8'))
        ids = {r['id'] for r in rows}
        data = [r for r in data if r['id'] not in ids] + rows
        json.dump(data, open(path, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
        print('applied ->', len(data))


if __name__ == '__main__':
    main()
