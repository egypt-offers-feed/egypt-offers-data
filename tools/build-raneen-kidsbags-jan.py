#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""رنين — «عروض يناير: الشنط وألعاب الأطفال» (raneen/january-kids-toys-bags-offers-1).
٤٥ صفحة · ٣١ ديسمبر ٢٠٢٦ حتى ٤ يناير ٢٠٢٧. ص١ الغلاف (مفيش منتجات).
كل كارت مطبوع = صف. --apply يضيف الجديد بس (مفيش full replacement)."""
import json, sys

DIR = 'magazines/raneen/january-kids-toys-bags-offers-1'
WEB = 'https://www.wowdeals.me/eg/raneen/catalogs/january-kids-toys-bags-offers-1'
START, END = '2026-12-31', '2027-01-04'
DATETEXT = 'عروض يناير — الشنط وألعاب الأطفال — من ٣١ ديسمبر ٢٠٢٦ حتى ٤ يناير ٢٠٢٧'
FLYER = 'عروض يناير — الشنط وألعاب الأطفال'
CAT = 'حاجات الأطفال'

# (page, idx, name, size, sizeValue, packCount, price, oldPrice, box[x,y,w,h], sizeNote)
P = [
 # ص٢ — سكوتر حلزوني (كارت واحد)
 (2, 1, 'سكوتر حلزوني معدني', '', None, 1, 779.0, 1198.0, [2, 22, 96, 74],
  'الطباعة: ٣ عجلات بمساعدين - أشكال وألوان - قطعة واحدة'),
 # ص٣ — عجلة أطفال ثلاثية (كارت واحد)
 (3, 1, 'عجلة أطفال ثلاثية trello', '', None, 1, 779.0, 1317.0, [2, 30, 96, 66],
  'الطباعة: شاسيه بلاستيك - بدال أمامي - باستك أمامي وخلفي - قطعة واحدة'),
 # ص٤ — شنطة لاب توب (كارت واحد)
 (4, 1, 'شنطة لاب توب أدفينشر Lupo bianco', '١٧ بوصة', None, None, 849.0, 1048.0, [2, 14, 96, 82],
  'الطباعة: بولستر - ٢ سوستة - مقاس ١٧ بوصة'),
 # ص٥ — شنطة ترولي سيلكون Art Rock Bag (٣ مقاسات، كل مقاس بسعره وسعره القديم)
 (5, 1, 'شنطة ترولي سيلكون Art Rock Bag ٢١ بوصة', '٢١ بوصة', None, None, 749.0, 1058.0, [62, 30, 37, 64],
  'الكارت مطبوع فيه ٣ مقاسات بسعر لكل مقاس — صف لكل مقاس'),
 (5, 2, 'شنطة ترولي سيلكون Art Rock Bag ٢٥ بوصة', '٢٥ بوصة', None, None, 1599.0, 2320.0, [32, 30, 37, 64],
  'الكارت مطبوع فيه ٣ مقاسات بسعر لكل مقاس — صف لكل مقاس'),
 (5, 3, 'شنطة ترولي سيلكون Art Rock Bag ٢٩ بوصة', '٢٩ بوصة', None, None, 1699.0, 2420.0, [2, 30, 37, 64],
  'الكارت مطبوع فيه ٣ مقاسات بسعر لكل مقاس — صف لكل مقاس'),
 # ص٦ — مرجيحة معدن + سرير أطفال هزاز (كرتين)
 (6, 1, 'مرجيحة معدن كبيرة', '', None, None, 1329.0, 1945.0, [50, 20, 48, 75],
  'الطباعة: كرسي خشب بحاجز أمان معدن - أشكال وألوان زينتي'),
 (6, 2, 'سرير أطفال هزاز', '١٠٠ سم', None, None, 1349.0, 1895.0, [2, 20, 48, 75],
  'الطباعة: بالناموسية - بعجل - مقاس ١٠٠ سم'),
 # ص٧ — كرسي بيبي باونسر + لعبة زحليقة (كرتين)
 (7, 1, 'كرسي بيبي باونسر معدن', '٧٠×٣٥ سم', None, None, 499.0, 1003.0, [50, 20, 48, 75],
  'الطباعة: مبطن - هزاز باستاند - ٢ لعبة - مقاس ٧٠×٣٥ سم'),
 (7, 2, 'لعبة زحليقة بالستيك', '١٨٥×٤٥ سم', None, None, 479.0, 1118.0, [2, 20, 48, 75],
  'الطباعة: ٤ درجات - مقاس ١٨٥×٤٥ سم - ارتفاع ٩٢ سم - ألوان'),
 # ص٨ — قاعدة بوتي بيضاوي + قاعدة بوتي أطفال (كرتين)
 (8, 1, 'قاعدة بوتي بيضاوي', '', None, None, 249.0, 360.0, [50, 20, 48, 75],
  'الطباعة: بغطاء - بيد - بيو بلاستيك - أشكال وألوان مختلفة'),
 (8, 2, 'قاعدة بوتي أطفال', '', None, None, 389.0, 668.0, [2, 20, 48, 75],
  'الطباعة: بيد بلاستيك - درج - أشكال وألوان'),
 # ص٩ — لعبة عربية زحافة بيد عصاية (كارت واحد)
 (9, 1, 'لعبة عربية زحافة بيد عصاية', '', None, None, 1299.0, 2019.0, [2, 20, 96, 75],
  'الطباعة: متحركة - ٤ عجلات - إطار أمان - بلاستيك - أشكال وألوان'),
 # ص١٠ — لعبة عربية زحافة كبيرة (كارت واحد)
 (10, 1, 'لعبة عربية زحافة كبيرة', '', None, None, 899.0, 1493.0, [2, 20, 96, 75],
  'الطباعة: متحركة - بدركسون - بزمارة ٤ عجلات بلاستيك - أشكال وألوان'),
 # ص١١ — عربية زحافة أطفال كبيرة (كارت واحد)
 (11, 1, 'عربية زحافة أطفال كبيرة', '', None, None, 689.0, 1097.0, [2, 20, 96, 75],
  'الطباعة: متحركة - بدركسون - زمارة - ٤ عجلات بلاستيك - أشكال وألوان'),
 # ص١٢ — عجلة أطفال شكل كشاف + موتوسيكل أطفال (كرتين)
 (12, 1, 'عجلة أطفال شكل كشاف', '', None, None, 619.0, 1065.0, [50, 20, 48, 75],
  'الطباعة: ٣ عجلات - بلاستيك×معدن - بياسكت - دفع أمامي - ألوان'),
 (12, 2, 'موتوسيكل أطفال بلاستيك', '', None, None, 575.0, 918.0, [2, 20, 48, 75],
  'الطباعة: شكل طيارة ألوان ٣ عجلات - بدال متحرك'),
 # ص١٣ — لعبة باتيناج صف واحد (كارت واحد)
 (13, 1, 'لعبة باتيناج صف واحد ٤ عجلات', '', None, 1, 549.0, 944.0, [2, 20, 96, 75],
  'الطباعة: مقاسات وألوان مختلفة - قطعة واحدة'),
]


def row(page, idx, name, size, sv, pack, price, old, box, note):
    return {
        'store': 'رنين', 'name': name, 'price': price, 'oldPrice': old,
        'startDate': START, 'endDate': END, 'dateText': DATETEXT, 'endType': 'date',
        'category': CAT, 'image': '', 'size': size, 'alsoAt': [],
        'srcPage': DIR + '/p%02d' % page, 'flyerFile': DIR + '/p%02d.jpg' % page,
        'srcBox': box, 'pageNo': page, 'srcWeb': WEB,
        'id': 'raneen-kidsbags31-p%02d-%02d' % (page, idx), 'flyer': FLYER,
        'namePrinted': '', 'printedDiscount': None, 'printedSavings': None,
        'sizeNote': note, 'packCount': pack,
        'sizeValue': (float(sv) if sv is not None else None),
        'sizeUnit': ('pcs' if sv is not None else None),
        'unitBasis': ('قطعة' if sv is not None else None),
        'unitType': ('عدد' if sv is not None else None),
        'unitPrice': (round(price / sv, 2) if sv else None),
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
            print(r['id'], r['name'], r['price'], '/', r['oldPrice'], '| unit', r['unitPrice'], '| disc', r['discountCalc'])
