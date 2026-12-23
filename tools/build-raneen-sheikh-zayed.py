#!/usr/bin/env python3
"""raneen/sheikh-zayed-branch-offers (24-26 Dec 2026), page by page.

Cards transcribed by eye from the 1000x1000 pages; srcBox is percent of the page.
Pages 1-3 are covers with no product price.
"""
import json, os, sys

STORE = 'رنين'
SLUG = 'raneen/sheikh-zayed-branch-offers'
WEB = 'https://www.wowdeals.me/eg/raneen/catalogs/sheikh-zayed-branch-offers'
START, END = '2026-12-24', '2026-12-26'
DATETEXT = 'عروض فرع الشيخ زايد — من ٢٤ إلى ٢٦ ديسمبر ٢٠٢٦'
CAT = 'منزل وأجهزة'
BOX = [1, 14, 97, 80]

# page -> list of (box, name, price, oldPrice, extra)
# extra keys: packCount, size, sizeNote, promoNote, category
PAGES = {
    4: [
        (BOX, 'طقم جرانيت 16 قطعة NEoflam - 5 حلل 20-22-24-26-28 سم + مغطاية 24 سم + ووك 26 سم + جريل 28 سم + مغطاية كريب 26 سم + صينية 26 سم + طاجن وسط + 2 مساكة سيليكون هدية', 16999, 21250, {'packCount': 16}),
    ],
    5: [
        (BOX, 'طقم ستانلس تركي 11 قطعة KORKMAZ - XL ألفا 4 حلل مقاس 18-22-26-30 سم + سوتيه بز 26 سم + مقلاية 24 سم', 9999, 12690, {'packCount': 11}),
    ],
    6: [
        (BOX, 'طقم مشكل ألومنيوم 30 قطعة AL AHRAM COOKWARE - 5 حلل 16-18-20-24-28 سم + طقم صينية فرن 3 قطع 24-26-30 سم + طقم طاجن 3 قطع 25-30-35 + مقلاية عميقة 26 + شبكة تحمير + مقلاية 20 سم + طقم مصافي 3 قطع + لبانة بالغطاء + كسولة 14 + طقم قالب حلو 5 قطع', 7999, 12750, {'packCount': 30}),
    ],
    7: [
        (BOX, 'طقم ستانلس سمارت 10 قطع Zinox - 4 حلل مقاس 18-20-24-28 سم + لبانة مقاس 14 سم', 2999, 4520, {'packCount': 10}),
    ],
    8: [
        (BOX, 'طقم حلل ألومنيوم 10 قطع AL AHRAM COOKWARE - مقاس 16-18-20-24-28 سم', 2999, 3810, {'packCount': 10}),
    ],
    9: [
        (BOX, 'طقم جرانيت 9 قطع dream - مشكل 3 حلل مقاس 18-20-24 سم + مقلاية 24 سم + 2 قطعة توزيع ألوان', 1999, 2950, {'packCount': 9}),
    ],
    10: [
        (BOX, 'طقم أركوبال إماراتي 24 قطعة Luminarc - سادة 6 طبق غويط 19.6 سم + 6 طبق عميق 22.5 سم + 6 طبق مسطح 25 سم', 999, 1545, {'packCount': 24}),
    ],
    11: [
        (BOX, 'طقم طاجن مستطيل 3 قطع Pyrex - فرنساوي بمسكات سعة 3.7 + 2.7 + 1.8 لتر', 899, 1448, {'packCount': 3}),
    ],
    12: [
        (BOX, 'طقم صواني تقديم ستانلس - مستطيل سيلفر قطعتين 35×23 + 40×28 سم', 1399, 1755, {'packCount': 2}),
    ],
    13: [
        (BOX, 'صينية فطار خشب - مستديرة مقاس 60 سم', 549, 758, {}),
    ],
    14: [
        (BOX, 'مج زجاج جباري - شكل دبدوب بغطاء سيليكون + شاليموه بلاستيك 500 مللي - قطعة واحدة', 100, 167, {}),
    ],
    15: [
        (BOX, 'مج بورسلين - رسوم بارزة مقاس 350 مللي - قطعة واحدة', 50, 81, {}),
    ],
    16: [
        (BOX, 'زجاجة مياه زجاج مستديرة - بغطاء دوار 1.5 لتر ألوان وأشكال - قطعة واحدة', 50, 122, {}),
    ],
    17: [
        (BOX, 'معطر ملابس جل - 30 كبسولة 1×5', 50, 75, {'packCount': 30}),
    ],
    18: [
        (BOX, 'طقم لحاف قطن أورجانيك 3 قطع ALMARMON - مجوز مطبوع مقلم لحاف مقاس 240×240 سم + 2 خدادية مقاس 50×70 سم', 1999, 2520, {'packCount': 3}),
    ],
    19: [
        (BOX, 'بطانية مورانو ميراج 2 طبقة MORANO - سادة × مطبوع طبقتين وجهة حفر ألوان - مقاس 220×240 سم وزن 6800 جرام تقريبًا', 1749, 2380, {'packCount': 2}),
    ],
    20: [
        (BOX, 'بطانية أطفال حفر ليزر قطعتين ASLAN - موديل سادة وزن البطانية 3 كيلو تقريبًا - مقاس 180×220 سم أشكال ورسومات', 1499, 1830, {'packCount': 2}),
    ],
    21: [
        (BOX, 'طقم لحاف مايكروفايبر 3 قطع B&B - رسومات وألوان لحاف مقاس 220×230 سم + 2 خدادية مقاس 50×70 سم', 999, 1268, {'packCount': 3}),
    ],
    22: [
        (BOX, 'طقم ملابية قطن 6 قطع - مطبوع شابي رسومات وألوان 2 ملابية مقاس 200×240 سم + 2 خدادية مقاس 50×70 سم + 2 مدة مقاس 45×120 سم', 649, 929, {'packCount': 6}),
    ],
    23: [
        (BOX, 'دفاية مورانو قطيفة سادة MORANO - موديل كلود لاش - ألوان مقاس 220×240 سم', 649, 893, {}),
    ],
    24: [
        (BOX, 'كوفرة دوبي 100% قطن - المحلة مقاس 230×250 سم', 619, 888, {}),
    ],
    25: [
        (BOX, 'طقم ملابية مايكروفايبر 4 قطع MORANO - مطبوع رسومات وألوان ملابية مقاس 240×260 سم + 2 خدادية مقاس 50×70 سم + مدة مقاس 45×185 سم', 549, 829, {'packCount': 4}),
    ],
    26: [
        (BOX, 'دفاية مورانو قطيفة سادة MORANO - موديل فيلفيت - ألوان مقاس 220×240 سم', 519, 723, {}),
    ],
    27: [
        (BOX, 'طقم ملابية أطفال 6 قطع - 2 ملابية مقاس 180×240 سم + 2 خدادية مقاس 60×70 سم + 2 مدة مقاس 45×120 سم - ألوان', 499, 679, {'packCount': 6}),
    ],
    28: [
        (BOX, 'طقم ملابية قطن مطبوع 4 قطع - رسومات وألوان ملابية مقاس 240×240 سم + مدة مقاس 45×160 سم + 2 خدادية مقاس 55×75 سم', 399, 629, {'packCount': 4}),
    ],
    29: [
        (BOX, 'دفاية سادة - ألوان مقاس 210×210 سم وزن 750 جرام تقريبًا', 199, 277, {}),
    ],
    30: [
        (BOX, 'طقم ملابية أطفال 3 قطع - أشكال ورسومات ملابية مقاس 170×240 سم + مدة مقاس 40×120 سم + خدادية مقاس 50×70 سم', 139, 229, {'packCount': 3}),
    ],
    31: [
        (BOX, 'فوطة قطن سادة - مقاس 50×90 سم', 69, 112, {}),
    ],
    32: [
        (BOX, 'تكييف 1.5 حصان LG - بارد ديجيتال بضمان الوكيل - تركيب مجاني وضمان 5 سنوات وكابولي هدية وتوصيل بأقل تكلفة 149 جنيه', 22499, 23599, {}),
    ],
    33: [
        (BOX, 'تكييف 1.75 حصان Unionaire - إنفرتر بارد بضمان الوكيل - تركيب وتوصيل مجاني وضمان سنتين وكابولي هدية', 20899, 26599, {}),
    ],
    34: [
        (BOX, 'شاشة 65 بوصة LG - UHD سمارت ريموت ماجيك', 28666, 29299, {}),
    ],
    35: [
        (BOX, 'شاشة 50 بوصة SAMSUNG - Smart UHD Reciever', 19666, 21049, {}),
    ],
    36: [
        (BOX, 'شاشة 43 بوصة Haier - QLED Google Frameless Remote Voice Control', 12666, 13229, {}),
    ],
    37: [
        (BOX, 'ثلاجة 2 باب KIRIAZI - 450 لتر نوفروست', 31299, 32445, {}),
    ],
    38: [
        (BOX, 'غسالة ملابس أوتوماتيك Haier - ديجيتال بالبخار - 11 كيلو و7 كيلو مجفف - 1400 دورة في الدقيقة - موتور إنفرتر', 29999, 35099, {}),
    ],
    39: [
        (BOX, 'بوتاجاز 5 شعلة beko - مقاس 90×60 سم - أمان كامل - تايمر ستانلس - مروحة طهي حوامل مطلية', 15799, 17390, {}),
    ],
    40: [
        (BOX, 'ميكروويف كهربائي JAC - 20 لتر - 1200 وات', 3349, 3695, {}),
    ],
    41: [
        (BOX, 'مجموعة هاند بلندر BRAUN - 1000 وات', 4199, 5319, {}),
    ],
    42: [
        (BOX, 'كبة كهربائية TORNADO - 400 وات - 1 لتر', 1049, 1459, {}),
    ],
    43: [
        (BOX, 'مكواة بخار IDO - 2200 وات', 899, 997, {}),
    ],
    44: [
        (BOX, 'موبايل Samsung Galaxy A18 4G - 6GB/128GB', 14999, 17249, {'category': 'إلكترونيات'}),
    ],
    45: [
        (BOX, 'Infinix Smart Watch XW3GT', 1749, 2139, {'category': 'إلكترونيات'}),
    ],
    46: [
        (BOX, 'طقم أواني طهي 9 قطع - لازورد جرانيت أسود', 1705, 2199, {'packCount': 9}),
    ],
}


def rows_for(page):
    out = []
    for i, (box, name, price, old, extra) in enumerate(PAGES[page], 1):
        r = {
            'id': 'raneen-szb-p%02d-%02d' % (page, i),
            'store': STORE,
            'name': name,
            'price': float(price),
            'oldPrice': float(old) if old else None,
            'startDate': START,
            'endDate': END,
            'dateText': DATETEXT,
            'category': extra.get('category', CAT),
            'image': '',
            'size': extra.get('size', ''),
            'alsoAt': [],
            'srcPage': '%s/p%02d' % (SLUG, page),
            'flyerFile': 'magazines/%s/p%02d.jpg' % (SLUG, page),
            'pageNo': page,
            'srcWeb': WEB,
            'srcBox': box,
            'discountCalc': round((1 - price / old) * 100, 1) if old else None,
        }
        if extra.get('packCount'):
            r['packCount'] = extra['packCount']
        if extra.get('sizeNote'):
            r['sizeNote'] = extra['sizeNote']
        if extra.get('promoNote'):
            r['promoNote'] = extra['promoNote']
        out.append(r)
    return out


def main():
    apply = '--apply' in sys.argv
    pages = [int(a) for a in sys.argv[1:] if a.isdigit()] or sorted(PAGES)
    path = 'offers.json'
    data = json.load(open(path)) if os.path.exists(path) else []
    have = {r['id'] for r in data}
    add = [r for p in pages for r in rows_for(p) if r['id'] not in have]
    print('pages %s: %d rows to append (%d already present)' % (pages, len(add), sum(len(PAGES[p]) for p in pages) - len(add)))
    for r in add:
        print('  %-18s %-70s %8.2f <- %8.2f' % (r['id'], r['name'][:70], r['price'], r['oldPrice'] or 0))
    if apply and add:
        data.extend(add)
        open(path, 'w').write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('written, rows now %d' % len(data))
    return 0


if __name__ == '__main__':
    sys.exit(main())
