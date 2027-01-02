#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""كارفور — «أسعار شير» يناير ٢٠٢٧ (٥ صفحات) ١–٣١ يناير ٢٠٢٧.
كارت = منتج، سعر قديم أحمر مشطوب + سعر البيع أصفر، بادج نسبة فوق.
--apply يضيف الجديد بس (مفيش full replacement)."""
import json, sys

DIR = 'magazines/carrefour/share-member-prices-january-2027'
WEB = 'https://www.wowdeals.me/eg/carrefour/catalogs/share-member-prices-january-2027'
START, END = '2027-01-01', '2027-01-31'
DATETEXT = 'أسعار شير — من ١ يناير ٢٠٢٧ حتى ٣١ يناير ٢٠٢٧'
FLYER = 'أسعار شير — يناير ٢٠٢٧'
CAT = 'بقالة'

# (page, idx, name, namePrinted, size, sizeValue, sizeUnit, unitBasis, unitType, pack,
#  price, old, badge, box[x,y,w,h], note)
P = [
 # ص١ — ٤ صف
 (1, 1, 'بشاير لبن كامل الدسم ٤٥٠ مللي', 'Bashayer Full Cream Milk 450mL — بشاير', '٤٥٠ مللي', 450, 'ml', 'لتر', 'حجم', 1,
  19.99, 23.50, 14, [1, 55, 48, 25], 'الطباعة: Bashayer Full Cream Milk 450mL'),
 (1, 2, 'الرشيدي الميزان حلاوة طحينية ساده ١٣٥٠ جم', 'El Rashidi El mizan halawa plain 1350 g — الرشيدي الميزان', '١٣٥٠ جم', 1350, 'g', 'كجم', 'وزن', 1,
  196.99, 218.99, 10, [50, 55, 49, 25], 'الطباعة: El Rashidi El mizan halawa plain 1350 g'),
 (1, 3, 'أوكسي سائل غسيل أطباق ٢٫٥ لتر', 'OXI DISHWASH 2.5L — أوكسي', '٢٫٥ لتر', 2.5, 'l', 'لتر', 'حجم', 1,
  109.99, 129.99, 15, [1, 80, 48, 22], 'الطباعة: OXI Dishwash 2.5L — كارت فيه أكثر من رائحة (اختيار)'),
 (1, 4, 'سوف فوط صحية ٣٠ قطعة', 'SOFY GLYCERIN LONG 30 PCS — سوف', '٣٠ قطعة', None, None, None, None, 30,
  99.99, 120.99, 17, [50, 80, 49, 22], 'الطباعة: SOFY Glycerin Long 30 PCS'),
 # ص٢ — ٦ صف
 (2, 1, 'الرشيدي الميزان مربى فراولة/تين ٣٤٠ جم', 'EL Rashidi El mizan strawberry/fig jam 340 g — الرشيدي الميزان', '٣٤٠ جم', 340, 'g', 'كجم', 'وزن', 1,
  31.50, 34.99, None, [1, 7, 47, 38], 'الطباعة: EL Rashidi El mizan strawberry/fig jam 340 g — كارت فيه فراولة أو تين (اختيار) — بادج «متوفر أيضًا مشمش ٣٤٠ جم» بدون سعر واضح → ملاحظة بس'),
 (2, 2, 'الكر ماري بسكويت ٤٤ جم × ١٢', 'Ulker marie biscuits 44g*12 — الكر ماري', '١٢ × ٤٤ جم', 528, 'g', 'كجم', 'وزن', 12,
  53.50, 59.50, 10, [50, 3, 49, 22], 'الطباعة: Ulker marie biscuits 44g*12'),
 (2, 3, 'توك بسكويت مالح/جبنة ٣٠٫٥/٣٢ جم × ١٢', 'TUC biscuit Salt/Cheese 30.5g/32g*12 — توك', '١٢ عبوة', None, None, None, None, 12,
  102.50, 113.50, None, [50, 25, 49, 22], 'الطباعة: TUC biscuit Salt/Cheese 30.5g/32g*12 — الوزن مطبوع ٣٠٫٥ أو ٣٢ جم → غامض → من غير سعر وحدة — بدون بادج مطبوع'),
 (2, 4, 'مرام عسل اسود ٧٥٠ جم', 'Maram molasses 750g — مرام', '٧٥٠ جم', 750, 'g', 'كجم', 'وزن', 1,
  52.50, 53.99, None, [1, 47, 47, 21], 'الطباعة: Maram molasses 750g — بدون بادج مطبوع'),
 (2, 5, 'فايف مينتس بسبوسة بجوز الهند ٣٥٠ جم', '5MINUTES BASBOSA COCONUT SACHET 350G — فايف مينتس', '٣٥٠ جم', 350, 'g', 'كجم', 'وزن', 1,
  30.50, 40.50, 24, [1, 70, 47, 25], 'الطباعة: 5 Minutes Basbosa Coconut Sachet 350G'),
 (2, 6, 'لينو كورن فلكس ٢٥٠ جم', 'Lino cornflakes 250G — لينو', '٢٥٠ جم', 250, 'g', 'كجم', 'وزن', 1,
  62.99, 69.99, 10, [50, 47, 49, 45], 'الطباعة: Lino cornflakes 250G'),
 # ص٣ — ٩ صف
 (3, 1, 'المراعي جبنة مربعات ٦ قطع', 'Almarai Squared Cheese 6Pcs — المراعي', '٦ قطع', None, None, None, None, 6,
  52.99, 62.99, 15, [1, 2, 47, 42], 'الطباعة: Almarai Squared Cheese 6Pcs'),
 (3, 2, 'كوكاكولا/سبرايت/فانتا ٢٫٤٥ لتر', 'Coca Cola / Sprite / Fanta 2.45L — كوكاكولا', '٢٫٤٥ لتر', 2.45, 'l', 'لتر', 'حجم', 1,
  39.99, 44.50, 10, [50, 3, 49, 20], 'الطباعة: Coca Cola / Sprite / Fanta 2.45L — كارت فيه أكثر من نوع (اختيار)'),
 (3, 3, 'شويبس شراب شعير ٣٢٠ مل', 'Schweppes Malt Drink 320ML — شويبس', '٣٢٠ مل', 320, 'ml', 'لتر', 'حجم', 1,
  14.50, 16.50, 12, [50, 25, 24, 20], 'الطباعة: Schweppes Malt Drink 320ML'),
 (3, 4, 'دومتي كرواسون ١ قطعة', 'Domty Croissant 1P — دومتي', '١ قطعة', None, None, None, None, 1,
  12.50, 13.99, 10, [75, 25, 24, 20], 'الطباعة: Domty Croissant 1P'),
 (3, 5, 'الحلوبة زبدة خلط ألـ ١ كجم', 'ELHalouba Mixed Butter 1Kg — الحلوبة', '١ كجم', 1000, 'g', 'كجم', 'وزن', 1,
  136.99, 154.99, 11, [1, 47, 25, 23], 'الطباعة: ELHalouba Mixed Butter 1Kg'),
 (3, 6, 'روشيست دجاج بانيه عادي/حار ٥٠٠ جم', 'Roasty Chicken Pane Original/Spicy 500GM — روشيست', '٥٠٠ جم', 500, 'g', 'كجم', 'وزن', 1,
  86.99, 111.99, 22, [26, 47, 24, 23], 'الطباعة: Roasty Chicken Pane Original/Spicy 500GM'),
 (3, 7, 'دايم لانشون بيف وترکي/جبنة بسطرمة رول ٢٥٠ جم', 'Dayem Luncheon Beef Olive- Chicken-Pastema Roll 250G — دايم', '٢٥٠ جم', 250, 'g', 'كجم', 'وزن', 1,
  59.99, 105.50, 43, [1, 70, 24, 26], 'الطباعة: Dayem Luncheon Beef Olive/Chicken/Pastema Roll 250G — كارت فيه أكثر من نوع (اختيار)'),
 (3, 8, 'ثري شيفس بيف برجر ١ كجم', 'Three Chefs Beef Burger 1k — ثري شيفس', '١ كجم', 1000, 'g', 'كجم', 'وزن', 1,
  211.99, 317.99, 33, [26, 70, 24, 26], 'الطباعة: Three Chefs Beef Burger 1k'),
 (3, 9, 'شهد دجاج ستريبس عادي/حار ٧٥٠ جم', 'Shahd Chicken Strips Original/Spicy 750GM — شهد', '٧٥٠ جم', 750, 'g', 'كجم', 'وزن', 1,
  295.99, 349.99, 15, [52, 47, 47, 50], 'الطباعة: Shahd Chicken Strips Original/Spicy 750GM'),
 # ص٤ — ٩ صف
 (4, 1, 'ديتول منظف أرضيات مضاد للبكتريا ١٫٨ لتر', 'DETTOL MAC AQUA 1.8LT 20% OFF — ديتول', '١٫٨ لتر', 1.8, 'l', 'لتر', 'حجم', 1,
  274.99, 284.99, None, [1, 3, 49, 42], 'الطباعة: Dettol Mac Aqua 1.8LT — «20% OFF» مطبوع على الزجاجة نفسها مش بادج عرض → من غير بادج'),
 (4, 2, 'ريد مبيد حشرات + عبوة إعادة تعبئة ١٥٪', 'RAID EL HOLDER + REFILL 15% — ريد', '', None, None, None, None, 2,
  209.99, 259.99, 19, [50, 3, 24, 21], 'الطباعة: Raid El Holder + Refill 15% — عبوة + عبوة إعادة تعبئة'),
 (4, 3, 'فاين مناديل سحب ٣ × ٥٠٠', 'FINE FACIAL TISSUEPRESTIGE 500*3 — فاين', '٣ × ٥٠٠ منديل', None, None, None, None, 3,
  79.99, 85.99, None, [75, 3, 24, 21], 'الطباعة: Fine Facial Tissue Prestige 500*3 — ٣ عبوات — بدون بادج مطبوع'),
 (4, 4, 'هاربيك ماوريس ٧٠٠ مللي', 'HARPIC POWER PLUS 700ML TWIN PCS25% — هاربيك', '٧٠٠ مللي', 700, 'ml', 'لتر', 'حجم', 1,
  329.99, 337.99, None, [50, 25, 24, 22], 'الطباعة: Harpic Power Plus 700ML — «30% OFF» مطبوع على الزجاجة مش بادج عرض → من غير بادج'),
 (4, 5, 'فاين مناديل تواليت ٦+٢', 'FINE TOILET SMART COMPRESSED 6+2 — فاين', '٨ رول', None, None, None, None, 8,
  79.99, 90.99, 12, [75, 25, 24, 22], 'الطباعة: Fine Toilet Smart Compressed 6+2 — ٨ رول إجمالًا'),
 (4, 6, 'ريفولي صابون سائل لليدين ٤٥٠ مللي', 'Rivoli Hand Wash 450mL — ريفولي', '٤٥٠ مللي', 450, 'ml', 'لتر', 'حجم', 1,
  49.99, 69.50, 28, [1, 47, 25, 23], 'الطباعة: Rivoli Hand Wash 450mL — كارت فيه أكثر من رائحة (اختيار)'),
 (4, 7, 'موود رول أون ٥٠ مللي', 'MOOD BALI WHITENING ROLL ON 50ML — موود', '٥٠ مللي', 50, 'ml', 'لتر', 'حجم', 1,
  92.50, 135.99, 31, [26, 47, 25, 23], 'الطباعة: Mood Bali Whitening Roll On 50ML — كارت فيه أكثر من نوع (اختيار)'),
 (4, 8, 'هابيز حفاضات ٥٨ قطعة', 'HAPPIES MEDIUM 58D — هابيز', '٥٨ قطعة', None, None, None, None, 58,
  409.99, 516.99, 20, [1, 70, 25, 26], 'الطباعة: Happies Medium 58D'),
 (4, 9, 'بامبرز پانتس بريميوم بندل S5', 'PAMPERS PANTS PR. BUNDLE S5 80D — بامبرز', '', None, None, None, None, None,
  799.99, 1053.99, 24, [50, 47, 49, 50], 'الطباعة: Pampers Pants Pr. Bundle S5 80D — Saving Offer 5×40 — العدّاد غامض → من غير مقاس ومن غير سعر وحدة'),
 # ص٥ — ٦ صف
 (5, 1, 'طقم فوط حمام ٤ قطع', 'Bath Towel Set 4pcs — مهلة', '٤ قطع', None, None, None, None, 4,
  499.00, 999.00, 50, [1, 3, 47, 40], 'الطباعة: 1 Pack — Bath Towel Set 4pcs — المقاسات على الطقم: 30*30*2 · 50*100 · 170*140*1'),
 (5, 2, 'بلوفر حريمي قطن', 'Women’s Pullover Cotton — مهلة', '', None, None, None, None, 1,
  399.00, 799.00, 50, [50, 3, 49, 40], 'الطباعة: 1 Pc — Women Pullover Cotton — مقاسات اللبس مش مطبوعة'),
 (5, 3, 'طقم داخلي بناتي', 'GIRLS UNDERWARE SET — ڤانيلا', '', None, None, None, None, 1,
  99.00, 125.00, 20, [1, 70, 25, 26], 'الطباعة: 2 Pcs — Girls Underware Set — مقاس 2-10Y مطبوع على الكارت'),
 (5, 4, 'سالوبيت منوع حديث الولادة', 'New Born Cotton Bodysuit — كوتونيل', '', None, None, None, None, 1,
  119.90, 149.90, 20, [26, 47, 25, 26], 'الطباعة: 1 Pc — New Born Cotton Bodysuit — مقاسات 03-24M'),
 (5, 5, 'طقم شراب أطفال ٦ أزواج (٤+٢ مجانًا)', 'Children Pack of 4 Socks+2 FREE — أطفال', '٦ أزواج (٤+٢)', None, None, None, None, 6,
  75.00, 90.00, 16, [26, 70, 25, 26], 'الطباعة: 5 Pairs — Children Pack of 4 Socks+2 FREE — ٦ أزواج إجمالًا'),
 (5, 6, 'شراب حريمي ألوان/مطبوع', 'Women Socks Colors/Printed — حريمي', '', None, None, None, None, 6,
  99.99, 199.95, 49, [75, 70, 24, 26], 'الطباعة: 6 Pair — Women Socks Colors/Printed'),
]
def unit_price(price, sv, su):
    if not sv or not su:
        return None
    q = sv / 1000.0 if su in ('g', 'ml') else float(sv)
    return round(price / q, 2) if q else None


def row(page, idx, name, printed, size, sv, su, basis, utype, pack, price, old, badge, box, note):
    return {
        'store': 'كارفور', 'name': name, 'price': price, 'oldPrice': old,
        'startDate': START, 'endDate': END, 'dateText': DATETEXT, 'endType': 'date',
        'category': CAT, 'image': '', 'size': size, 'alsoAt': [],
        'srcPage': '%s/p%02d' % (DIR, page), 'flyerFile': '%s/p%02d.jpg' % (DIR, page),
        'srcBox': box, 'pageNo': page, 'srcWeb': WEB,
        'id': 'carrefour-shm-jan-p%02d-%02d' % (page, idx), 'flyer': FLYER,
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
