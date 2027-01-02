#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""رنين — «عروض يناير: احتياجات الأطفال» (raneen/january-kids-toys-needs-offers-1).
٤٥ صفحة · ٣١ ديسمبر ٢٠٢٦ حتى ٤ يناير ٢٠٢٧. ص١ الغلاف (مفيش منتجات).
كل كارت مطبوع = صف. --apply يضيف الجديد بس (مفيش full replacement)."""
import json, sys

DIR = 'magazines/raneen/january-kids-toys-needs-offers-1'
WEB = 'https://www.wowdeals.me/eg/raneen/catalogs/january-kids-toys-needs-offers-1'
START, END = '2026-12-31', '2027-01-04'
DATETEXT = 'عروض يناير — احتياجات الأطفال — من ٣١ ديسمبر ٢٠٢٦ حتى ٤ يناير ٢٠٢٧'
FLYER = 'عروض يناير — احتياجات الأطفال'
CAT = 'حاجات الأطفال'

# (page, idx, name, size, sizeValue, packCount, price, oldPrice, box[x,y,w,h], sizeNote)
P = [
 # ص٢ — سكوتر بلاستيك لامبورجيني (كارت واحد)
 (2, 1, 'سكوتر بلاستيك لامبورجيني', '', None, None, 1299.0, 1635.0, [2, 20, 96, 75],
  'الطباعة: ٣ عجلات - صوت وضوء - عجل عريض راير - أشكال وألوان مختلفة'),
 # ص٣ — سيارة شحن TREX Rider (كارت واحد)
 (3, 1, 'سيارة شحن TREX Rider', '', None, None, 2499.0, 3399.0, [2, 22, 96, 74],
  'الطباعة: تحكم ريموت USB - ضوء هزاز بلاستيك - بطارية'),
 # ص٤ — جهاز كروت تعليم (كارت واحد)
 (4, 1, 'جهاز كروت تعليم', '', None, None, 99.0, 312.0, [2, 22, 96, 74],
  'الطباعة: مكبر صوت إنجليزي و عربي - شاحن - بلاستيك - ألوان'),
 # ص٥ — لعبة شطرنج عائلية مغناطيسية (كارت واحد)
 (5, 1, 'لعبة شطرنج عائلية مغناطيسية', '', None, None, 99.0, 307.0, [2, 22, 96, 74],
  'الطباعة: من ٢-٤ لاعبين - بلاستيك × معدن'),
 # ص٦ — مشاية أطفال مودرن (كارت واحد)
 (6, 1, 'مشاية أطفال مودرن', '', None, None, 1399.0, 3069.0, [2, 22, 96, 74],
  'الطباعة: ٣×١ مستويات - ٤ عجلات بشاشية - بلاستيك ألوان - صوت - علبة'),
 # ص٧ — كرسي هزاز بلاستيك (كارت واحد)
 (7, 1, 'كرسي هزاز بلاستيك', '', None, None, 199.0, 342.0, [2, 22, 96, 74],
  'الطباعة: بمسند أمان أمامي'),
 # ص٨ — قاعدة بوتي للأطفال (كارت واحد)
 (8, 1, 'قاعدة بوتي للأطفال', '', None, None, 169.0, 277.0, [2, 22, 96, 74],
  'الطباعة: باندا بيد بلاستيك - درج - أشكال و ألوان'),
 # ص٩ — موتوسيكل شحن ٦ فولت كهرباء (كارت واحد)
 (9, 1, 'موتوسيكل شحن ٦ فولت كهرباء', '', None, None, 4299.0, 6290.0, [2, 22, 96, 74],
  'الطباعة: MOTO RIDER - بلاستيك بيور ألوان - علبة - قطعة واحدة (M666-1)'),
 # ص١٠ — عجلة معدن مقاس ١٦ سم (كارت واحد)
 (10, 1, 'عجلة معدن', '١٦ سم', None, None, 3399.0, 3999.0, [2, 22, 96, 74],
  'الطباعة: مقاس ١٦ سم - سبت أمامي معدن - كرسي خلفي مبطن - أشكال و ألوان مختلفة'),
 # ص١١ — عجلة بناتي معدن (كارت واحد)
 (11, 1, 'عجلة بناتي معدن', '٢٠', None, None, 3299.0, 4520.0, [2, 22, 96, 74],
  'الطباعة: مقاس ٢٠ (الرقم مطبوع من غير وحدة) - كرسي خلفي و سبت أمامي - فرامل أمامي و خلفي'),
 # ص١٢ — سيارة شحن Star Rider صوت و ضوء (كارت واحد)
 (12, 1, 'سيارة شحن Star Rider صوت و ضوء', '', None, None, 1999.0, 3260.0, [2, 22, 96, 74],
  'الطباعة: بلوتوث - بلاستيك ألوان - بطارية - قطعة واحدة'),
 # ص١٣ — عجلة تريو تايك بلاستيك (كارت واحد)
 (13, 1, 'عجلة تريو تايك بلاستيك', '', None, None, 999.0, 1519.0, [2, 22, 96, 74],
  'الطباعة: صوت و ضوء'),
 # ص١٤ — زحافة Star Rider (كارت واحد)
 (14, 1, 'زحافة Star Rider', '', None, None, 949.0, 1452.0, [2, 22, 96, 74],
  'الطباعة: صوت - بالستيك - ألوان'),
 # ص١٥ — عجلة Balance (كارت واحد)
 (15, 1, 'عجلة Balance', '', None, None, 749.0, 1167.0, [2, 22, 96, 74],
  'الطباعة: بالستيك موسيقية'),
 # ص١٦ — لعبة عربية زحافة faster (كارت واحد)
 (16, 1, 'لعبة عربية زحافة faster', '', None, None, 599.0, 1018.0, [2, 22, 96, 74],
  'الطباعة: موسيقى - بالستيك بيور - أشكال و ألوان'),
 # ص١٧ — لعبة عربية زحافة Buggy (كارت واحد)
 (17, 1, 'لعبة عربية زحافة Buggy', '', None, None, 399.0, 593.0, [2, 22, 96, 74],
  'الطباعة: موسيقى - مضيئة - بالستيك بيور - أشكال و ألوان'),
 # ص١٨ — لعبة زحليقة كبيرة (كارت واحد)
 (18, 1, 'لعبة زحليقة كبيرة', '', None, None, 699.0, 1107.0, [2, 22, 96, 74],
  'الطباعة: ٤ درجات - بالستيك - أشكال و ألوان'),
 # ص١٩ — لعبة زحليقة وسط (كارت واحد)
 (19, 1, 'لعبة زحليقة وسط', '', None, None, 499.0, 817.0, [2, 22, 96, 74],
  'الطباعة: ٣ درجات - بالستيك - أشكال و ألوان'),
 # ص٢٠ — لعبة مرجيحة بالستيك (كارت واحد)
 (20, 1, 'لعبة مرجيحة بالستيك', '', None, None, 319.0, 543.0, [2, 22, 96, 74],
  'الطباعة: أشكال و ألوان'),
 # ص٢١ — لعبة ٢ شخصية أفنجرز (كارت واحد، ٢ شخصية)
 (21, 1, 'لعبة ٢ شخصية أفنجرز', '', None, 2, 289.0, 397.0, [2, 22, 96, 74],
  'الطباعة: بروجيكتور - العلبة فيها ٢ شخصية'),
 # ص٢٢ — لعبة حصان هزاز (كارت واحد)
 (22, 1, 'لعبة حصان هزاز', '', None, None, 269.0, 443.0, [2, 22, 96, 74],
  'الطباعة: لوكس كبير - بالستيك - ألوان'),
 # ص٢٣ — لعبة عروسة فاشون (كارت واحد)
 (23, 1, 'لعبة عروسة فاشون', '٥٧ سم', None, None, 249.0, 382.0, [2, 22, 96, 74],
  'الطباعة: مفصلات بالستيك عظيم - ٥٧ سم'),
 # ص٢٤ — لعبة عروسة بيبي ٤ قطع (كارت واحد، ٤ قطع)
 (24, 1, 'لعبة عروسة بيبي ٤ قطع', '', None, 4, 239.0, 335.0, [2, 22, 96, 74],
  'الطباعة: عروسة + برونة + علبة مناديل + بوتي - بالستيك - أشكال و ألوان'),
]


def row(page, idx, name, size, sv, pack, price, old, box, note):
    return {
        'store': 'رنين', 'name': name, 'price': price, 'oldPrice': old,
        'startDate': START, 'endDate': END, 'dateText': DATETEXT, 'endType': 'date',
        'category': CAT, 'image': '', 'size': size, 'alsoAt': [],
        'srcPage': DIR + '/p%02d' % page, 'flyerFile': DIR + '/p%02d.jpg' % page,
        'srcBox': box, 'pageNo': page, 'srcWeb': WEB,
        'id': 'raneen-kidsneeds31-p%02d-%02d' % (page, idx), 'flyer': FLYER,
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
