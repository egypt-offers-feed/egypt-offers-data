#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""رنين — عروض يناير الأجهزة الكهربائية (٧ صفحات، ٣–٦ يناير ٢٠٢٧).

raneen/january-electrical-appliances-deals — الطباعة: «العروض سارية من ٣ حتى ٦ يناير».
ص١: غلاف + شريط ٤ كروت أسفل الصفحة.
"""
import json, os, sys
from importlib.machinery import SourceFileLoader
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
pkey = SourceFileLoader('m', os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                          'build-el-mahlawy-eom.py')).load_module().pkey

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'رنين'
SLUG = 'raneen/january-electrical-appliances-deals'
START, END = '2027-01-03', '2027-01-06'
DATETEXT = 'عروض يناير — الأجهزة الكهربائية · ٣–٦ يناير ٢٠٢٧'
SRCWEB = 'https://www.wowdeals.com/eg/raneen/catalogs/january-mobiles-accessories-offers'.replace('wowdeals.com', 'wowdeals.me')
FLYER = 'عروض يناير — الأجهزة الكهربائية'
CAT = 'منزل وأجهزة'
CAT_TV = 'إلكترونيات'
W2S = 'الطباعة: ٢ سنة ضمان'
W10 = 'الطباعة: ١٠ سنوات ضمان'
W5 = 'الطباعة: ٥ سنوات ضمان'

W1 = 'الطباعة: ضمان سنة من الوكيل'
W2 = 'الطباعة: ضمان ٢ سنة من الوكيل'
W1Y = 'الطباعة: ١ سنة ضمان'
W2Y = 'الطباعة: ٢ سنة ضمان'
W6M = 'الطباعة: ٦ شهور ضمان'

# (page, idx, name, price, old, sizeNote, packCount)
ROWS = [
    # ص١ — شريط ٤ كروت أسفل الغلاف
    (1, 1, 'يونيون اير تكييف ١.٥ حصان بارد إنفرتر', 18899, 24899, None, None, CAT),
    (1, 2, 'شاومي شاشة 43 بوصة Smart Google FHD', 10999, 12329, 'الطباعة: ٢ سنة ضمان', None, CAT_TV),
    (1, 3, 'مولينكس محضر طعام 1000 وات — ٢٧ وظيفة + دورق خلاط ٢ لتر', 5399, 6419, 'الطباعة: ١ سنة ضمان', None, CAT),
    (1, 4, 'فريش غسالة أوتوماتيك ٨ كجم — 1200 لفة إنفرتر', 15999, 17219, 'الطباعة: ٥ سنوات ضمان — حصري', None, CAT),
    # ص٢ — شاشات (٣×٣)
    (2, 1, 'إل جي شاشة 65 بوصة سمارت UHD', 28999, 29299, W2S, None, CAT_TV),
    (2, 2, 'إل جي شاشة 50 بوصة سمارت UHD', 20999, 22749, W2S, None, CAT_TV),
    (2, 3, 'سامسونج شاشة 32 بوصة سمارت HD', 8888, 10379, W2S, None, CAT_TV),
    (2, 4, 'فريش شاشة 55 بوصة UHD فريملس', 20888, 21649, W2S, None, CAT_TV),
    (2, 5, 'فريش شاشة 43 بوصة سمارت جوجل FHD', 12999, 13479, W2S, None, CAT_TV),
    (2, 6, 'فريش شاشة 40 بوصة سمارت جوجل FHD', 11444, 12029, W2S, None, CAT_TV),
    (2, 7, 'تاك شاشة 58 بوصة UHD فريملس', 16666, 17549, W2S, None, CAT_TV),
    (2, 8, 'تاك شاشة 43 بوصة FHD', 7999, 8574, W2S, None, CAT_TV),
    (2, 9, 'تاك شاشة 32 بوصة HD', 4777, 5024, W2S, None, CAT_TV),
    # ص٣ — ثلاجات وديب فريزر (٣×٣)
    (3, 1, 'يونيون اير ثلاجة ٢ باب أمريكول كومبي ٣٧٠ لتر نوفروست', 18999, 20299, W10, None, CAT),
    (3, 2, 'فريش ثلاجة ٢ باب ٣٢٩ لتر', 19499, 20149, W10, None, CAT),
    (3, 3, 'إل جي ثلاجة ٢ باب ٤٠١ لتر نوفروست ديجيتال', 30499, 34090, W10, None, CAT),
    (3, 4, 'بيكو ثلاجة ٢ باب ٤٠٠ لتر ديفروست سيلفر', 16899, 17899, W10, None, CAT),
    (3, 5, 'بيكو ثلاجة ٢ باب ٣٥٠ لتر نوفروست', 17999, 18349, W5, None, CAT),
    (3, 6, 'بيكو ثلاجة ٢ باب ٤٣٨ لتر ديفروست سيلفر', 18699, 19599, W10, None, CAT),
    (3, 7, 'يونيون اير ديب فريزر أفقي ١٤٥ لتر ديفروست', 9519, 10430, W5, None, CAT),
    (3, 8, 'فريش ديب فريزر رأسي ٧ درج + ٢ رف', 24499, 25099, W10, None, CAT),
    (3, 9, 'بوش ديب فريزر رأسي ٥ درج نوفروست', 30799, 32199, W10, None, CAT),
    # ص٤ — غسالات (٣×٣)
    (4, 1, 'وايت بوينت غسالة أوتوماتيك ٦ كيلو — 1000 لفة ديجيتال', 12899, 14529, W5, None, CAT),
    (4, 2, 'زانوسي غسالة فول أوتوماتيك ٨ كجم — 1200 لفة إنفرتر', 21199, 21649, W5, None, CAT),
    (4, 3, 'هاير غسالة أوتوماتيك ١٠ كيلو — 1400 دورة إنفرتر', 22999, 23549, W5, None, CAT),
    (4, 4, 'وايت بوينت غسالة فوق أوتوماتيك ٨.٥ كيلو — مدخلين ديجيتال', 8499, 9274, W5 + ' — حصري', None, CAT),
    (4, 5, 'هاير غسالة فوق أوتوماتيك ١٠ كيلو — باب هيدروليك ديجيتال', 13699, 14429, W5, None, CAT),
    (4, 6, 'فريش غسالة فوق أوتوماتيك ١٥ كيلو بانوراما أسود', 18299, 19369, W5, None, CAT),
    (4, 7, 'تاك غسالة ملابس حوضين هاف أوتوماتيك ١٢ كيلو', 5899, 6124, W5, None, CAT),
    (4, 8, 'كاسل غسالة ملابس هاف أوتوماتيك ١٤ كيلو', 9099, 9354, W5, None, CAT),
    (4, 9, 'أوشن غسالة أطباق ١٥ فرد — ٨ برامج إنفرتر إينوكس', 25499, 27489, W5, None, CAT),
    # ص٥ — بوتاجازات (٣×٣)
    (5, 1, 'بوش بوتاجاز ٥ شعلة ٩٠×٦٠ سم', 18399, 20499, W5, None, CAT),
    (5, 2, 'ميديا بوتاجاز ٥ شعلة ٩٠×٦٠ سم', 19799, 20049, W5, None, CAT),
    (5, 3, 'زانوسي بوتاجاز ٥ شعلة ٩٠×٦٠ سم', 20759, 21040, W5, None, CAT),
    (5, 4, 'يونيون اير بوتاجاز ٥ شعلة ٨٠×٦٠ سم', 9599, 10550, W10, None, CAT),
    (5, 5, 'بيكو بوتاجاز ٥ شعلة ٩٠×٦٠ سم', 15999, 17390, W5, None, CAT),
    (5, 6, 'فريش بوتاجاز ٥ شعلة ٩٠×٦٠ سم', 17499, 18049, W5, None, CAT),
    (5, 7, 'الاترام بوتاجاز ٤ شعلة ٥٠×٥٠ سم', 4399, 4619, W5, None, CAT),
    (5, 8, 'نور بوتاجاز ٤ شعلة ٥٥×٥٥ سم', 5399, 5900, W5, None, CAT),
    (5, 9, 'فريش بوتاجاز ٤ شعلة ٥٥×٥٥ سم', 9299, 9654, W5, None, CAT),
    # ص٦ — أجهزة صغيرة (٣×٤)
    (6, 1, 'مينتا قلاية بدون زيت ديجيتال', 7399, 8049, W1Y, None, CAT),
    (6, 2, 'تيك فيرا فرن ٦٠ لتر', 5099, 6049, W1Y, None, CAT),
    (6, 3, 'تاك ميكروويف كهربائي ٢٥ لتر ديجيتال + شواية', 4799, 5439, W2Y, None, CAT),
    (6, 4, 'مينتا هاند بلندر ٤٥٠ وات', 849, 1049, W2Y, None, CAT),
    (6, 5, 'نوفال خلاط ٩٠٠ وات ١.٥ لتر', 1329, 1509, W1Y, None, CAT),
    (6, 6, 'ميديا تك ماكينة فشار ١٢٠٠ وات', 709, 1069, W2Y, None, CAT),
    (6, 7, 'سويس برو مكواة بخار ٢٨٠٠ وات', 1399, 1519, W2Y, None, CAT),
    (6, 8, 'ميديا تك ساندوتش ميكر ٧٥٠ وات', 2499, 2979, W1Y, None, CAT),
    (6, 9, 'ساري كبة ٢ لتر ٧٠٠ وات', 1649, 1919, W2Y, None, CAT),
    (6, 10, 'سوناي مبرد مياه ٣ حنفية بالضاغط', 6499, 7099, W2Y, None, CAT),
    (6, 11, 'سوناي دفاية بالمروحة ٢٠٠٠ وات', 749, 887, W2Y, None, CAT),
    (6, 12, 'سمارت مكنسة كهربائية ٢٠٠٠ وات ٤.٥ لتر', 5799, 6049, W2Y, None, CAT),
]

GRID = {
    1: ([3.5, 27.0, 50.5, 74.0], [23.2, 23.2, 23.2, 23.0], [72.8], [22.4]),
    2: ([0.5, 33.7, 66.9], [33.0, 33.0, 33.0], [11.8, 40.4, 67.6], [28.0, 26.6, 26.6]),
    3: ([0.5, 33.7, 66.9], [33.0, 33.0, 33.0], [11.8, 40.4, 67.6], [28.0, 26.6, 26.6]),
    4: ([0.5, 33.7, 66.9], [33.0, 33.0, 33.0], [11.8, 40.4, 67.6], [28.0, 26.6, 26.6]),
    5: ([0.5, 33.7, 66.9], [33.0, 33.0, 33.0], [11.8, 40.4, 67.6], [28.0, 26.6, 26.6]),
    6: ([0.5, 33.7, 66.9], [33.0, 33.0, 33.0], [11.8, 31.2, 50.2, 69.0], [18.5, 17.5, 17.5, 17.5]),
}


def box(page, idx):
    xs, ws, ys, hs = GRID[page]
    r, c = divmod(idx - 1, len(xs))
    return [xs[c], ys[r], ws[c], hs[r]]


def build():
    out = []
    for page, idx, name, price, old, note, pc, cat in ROWS:
        disc = round((old - price) / old * 100, 1) if old and old > price else None
        row = {
            'store': STORE, 'name': name, 'price': float(price),
            'oldPrice': float(old) if old else None,
            'startDate': START, 'endDate': END, 'dateText': DATETEXT, 'endType': 'date',
            'category': cat, 'image': '', 'size': '', 'alsoAt': [],
            'srcPage': f'magazines/{SLUG}/p{page:02d}',
            'flyerFile': f'magazines/{SLUG}/p{page:02d}.jpg',
            'srcBox': box(page, idx), 'pageNo': page, 'srcWeb': SRCWEB,
            'id': f'raneen-jae-p{page:02d}-{idx:02d}', 'flyer': FLYER,
            'printedDiscount': None, 'unitPrice': None, 'discountCalc': disc,
            'sizeNote': note, 'packCount': pc,
        }
        row['productKey'] = pkey(name, '')
        out.append(row)
    return out


def main():
    rows = build()
    for r in rows:
        print(f"{r['id']:18s} {r['price']:>9.2f} old={str(r['oldPrice']):>9s} disc={str(r['discountCalc']):>5s} {r['name'][:56]}")
    print('total', len(rows))
    if '--apply' in sys.argv:
        path = os.path.join(ROOT, 'offers.json')
        data = json.load(open(path, encoding='utf-8'))
        new = {r['id']: r for r in rows}
        out, seen = [], set()
        for r in data:
            if str(r.get('id')) in new:
                out.append(new[str(r['id'])]); seen.add(str(r['id']))
            else:
                out.append(r)
        added = [r for k, r in new.items() if k not in seen]
        data = out + added
        with open(path, 'w', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('updated', len(seen), 'added', len(added), 'total', len(data))


if __name__ == '__main__':
    main()
