#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""raneen/kids-toys-bags-offers: 52 rows on 45 pages (p01 cover, p33 page with no prices).

عروض الأطفال و الألعاب و الشنط — ٢٢ و ٢٣ ديسمبر ٢٠٢٦، جميع الفروع.
الأسماء و المقاسات بالنص المطبوع بالحرف، السعر الجديد و السعر المشطوب من الصفحة.
مفيش شارة نسبة على الكتالوج، فالتحقق من السعر المشطوب.
المكرر: p35 «شنطة سفر ترولي سيليكون» مقاس ٢٥ بوضة 1,550/2,320 مكررة لصف p04 نفسه —
اتاخد صف p04 و اتحذف صف p35.
ص٣٣ صفحة عجل بحافز «تصل إلى ٢٠٪» من غير سعر مفرد — مش صفوف.
ص٣٩ «شنطة حضانة كارتونيه» 30×20 سم و ص٤١ «شنطة حضانة» مقاس ١٢ بوضة بنفس السعر
225/292 — المقاس مطبوع بشكل مختلف فمتدمجوش، مسجلين في قايمة المراجعة.
"""
import json, os, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = 'kids-toys-bags-offers'
DIR = 'magazines/raneen/' + SLUG
URL = 'https://www.wowdeals.me/eg/raneen/catalogs/kids-toys-bags-offers'
START, END = '2026-12-22', '2026-12-23'
DATETEXT = 'عروض الأطفال و الألعاب و الشنط — ٢٢ و ٢٣ ديسمبر ٢٠٢٦'

FULL = [0.5, 6.0, 99.0, 92.0]
L2 = [1.0, 5.0, 48.0, 92.0]
R2 = [51.0, 5.0, 48.0, 92.0]
S3 = [[1.0, 15.0, 32.0, 80.0], [34.0, 15.0, 32.0, 80.0], [67.0, 15.0, 32.0, 80.0]]

TOY, BAG = 'حاجات الأطفال', 'منزل وأجهزة'

# (page, seq, name, price, oldPrice, size, qty, category, box)
ROWS = [
 (2, 1, 'طقم ألوان فلوماسٰر ٤٨ قطعة', 190, 277, 'بلاستيك - متعددة الألوان - شنطة قماش', 48, TOY, L2),
 (2, 2, 'طقم ألوان فلوماسٰر ٣٦ قطعة', 159, 212, 'بلاستيك - متعددة الألوان - شنطة قماش', 36, TOY, R2),
 (3, 1, 'كرسي أطفال معدن مبطن', 99, 206, 'بزمارة - أشكال ديزني مختلفة', None, TOY, FULL),
 (4, 1, 'شنطة ترولي سيليكون', 1750, 2420, 'مقاس ٢٩ بوضة - أشكال و ألوان من ARt ROCK BAG', None, BAG, S3[0]),
 (4, 2, 'شنطة ترولي سيليكون', 1550, 2320, 'مقاس ٢٥ بوضة - أشكال و ألوان من ARt ROCK BAG', None, BAG, S3[1]),
 (4, 3, 'شنطة ترولي سيليكون', 699, 1058, 'مقاس ٢١ بوضة - أشكال و ألوان من ARt ROCK BAG', None, BAG, S3[2]),
 (5, 1, 'شنطة ترولي', 1699, 1945, 'مقاس ٢٤ بوضة - موديل ٨٠٦ - عجل باور - ٢ سوستة - قفل رقمي', None, BAG, FULL),
 (6, 1, 'سرير أطفال كبير', 1749, 2270, 'بالناموسية - بعجل', None, TOY, FULL),
 (7, 1, 'مرجيحة معدن كبيرة', 1699, 2270, '٢ كرسي خشب - حاجز أمان معدن', None, TOY, FULL),
 (8, 1, 'كرسي باونسر أطفال معدن', 575, 968, 'مقاس ٦٨×٣٨ سم - مبطن هزاز باستاند - ٢ شخليلة', None, TOY, FULL),
 (9, 1, 'قاعدة بوتي بيضاوي', 299, 438, 'بغطاء - يد - بيور بلاستيك - أشكال و ألوان مختلفة', None, TOY, L2),
 (9, 2, 'قاعدة بوتي أطفال', 399, 668, 'بيد بلاستيك - درج - أشكال و ألوان', None, TOY, R2),
 (10, 1, 'شنطة ترولي نسيجية', 2575, 2870, 'مقاس ٣٢ بوضة - أشكال و ألوان من Three m', None, BAG, L2),
 (10, 2, 'شنطة ترولي نسيجية', 999, 1378, 'مقاس ٢٠ بوضة - أشكال و ألوان من Three m', None, BAG, R2),
 (11, 1, 'سكوتر جامبو معدني', 1549, 1919, 'بغرامل قدم - مسند جانبي - أشكال أفرنجز - ألوان مختلفة', None, TOY, FULL),
 (12, 1, 'لعبة بيتش باجي ريسينج', 999, 1770, 'بلاستيك - ٤ عجلات - بدال - ألوان', None, TOY, FULL),
 (13, 1, 'عجلة أطفال ثلاثية trello', 819, 1317, 'شاسيه بلاستيك - بدال أمامي - باستك أمامي و خلفي - قطعة واحدة', None, TOY, FULL),
 (14, 1, 'لعبة عربية زحافة بالدركسون', 625, 968, 'بزمارة - بلاستيك - رسومات ديزني', None, TOY, FULL),
 (15, 1, 'عربية برق بتزين', 619, 1093, '٤ عجلات - بلاستيك - صوت - أشكال و ألوان', None, TOY, FULL),
 (16, 1, 'عجلة أطفال ثلاثية', 549, 915, 'شاسيه معدن - باستك أمامي و خلفي - بدال متحرك - إكسسوارات مختلفة', None, TOY, L2),
 (16, 2, 'عجلة أطفال ثلاثية', 569, 918, 'شاسيه معدن بإطار بلاستيك - أشكال و ألوان - باستك خلفي', None, TOY, R2),
 (17, 1, 'موتوسيكل أطفال بلاستيك', 399, 705, 'شكل ضفدعة - أشكال و ألوان - ٣ عجلات + باستك', None, TOY, L2),
 (17, 2, 'موتوسيكل أطفال بلاستيك', 539, 918, 'شكل طيارة - ألوان - ٣ عجلات - بدال متحرك', None, TOY, R2),
 (18, 1, 'لعبة باتيناج صف واحد ٤ عجلات', 565, 944, 'مقاسات و ألوان مختلفة - قطعة واحدة', None, TOY, FULL),
 (19, 1, 'عجلة أطفال ثلاثية', 519, 898, 'صوت - بلاستيك - أشكال و ألوان', None, TOY, FULL),
 (20, 1, 'سكوتر أطفال بشاشيه بلاستيك', 189, 332, '٤ عجلات - مقبض يد بلاستيك - أشكال و ألوان', None, TOY, FULL),
 (21, 1, 'زحليقة بلاستيك ٢ درجة', 475, 838, 'أشكال و ألوان - مقاس ١٣٠×٩٢ سم - قطعة واحدة', None, TOY, FULL),
 (22, 1, 'لعبة حصان بلاستيك', 449, 728, 'هزاز - بلاستيك - ألوان', None, TOY, FULL),
 (23, 1, 'لعبة أدوات مطبخ ٢٤ قطعة', 319, 513, 'بلاستيك - أشكال و ألوان', 24, TOY, FULL),
 (24, 1, 'لعبة صياد السمك كبيرة', 299, 453, 'بطارية - بلاستيك - أشكال و ألوان', None, TOY, FULL),
 (25, 1, 'لعبة عربية تويستر بالريموت', 259, 491, 'صوت و ضوء - بلاستيك - أشكال و ألوان - بطارية شاحن', None, TOY, FULL),
 (26, 1, 'جرل مكعبات تركيب', 219, 307, 'بلاستيك (٦٠٠ قطعة - بود بلاستيك) لتكوين أشكال و ألوان مختلفة', 600, TOY, L2),
 (26, 2, 'جرل مكعبات ميني ميجا', 149, 247, 'بلاستيك بوكي برولين ٣٢ قطعة', 32, TOY, R2),
 (27, 1, 'لعبة مسدس بابلز فقاعات', 199, 297, 'مضيء بلاستيك رسومات شخصيات بارزة - بطارية', None, TOY, FULL),
 (28, 1, 'لعبة بولينج ١٢ قطعة', 149, 247, '١٠ قطع بولينج - ٢ كرة - بلاستيك', 12, TOY, FULL),
 (29, 1, 'كرة قدم مونديال غانا', 139, 211, 'رقم ٥ - ألوان - قطعة واحدة', None, TOY, FULL),
 (30, 1, 'لعبة دركسون محاكاة قيادة', 129, 192, 'بلاستيك - أشكال و ألوان', None, TOY, FULL),
 (31, 1, 'لعبة كرة نطاطة جلد وسط', 90, 162, 'يد - أشكال و ألوان', None, TOY, FULL),
 (32, 1, 'مكعبات تركيب جنجا', 85, 117, 'خشبية لتنمية المهارات - ٤٨ قطعة', 48, TOY, FULL),
 (34, 1, 'شنطة ترولي سيليكون', 2099, 2385, 'مقاس ٢٧ بوضة - أشكال و ألوان من albatros', None, BAG, S3[0]),
 (34, 2, 'شنطة ترولي سيليكون', 1575, 1750, 'مقاس ٢٣ بوضة - أشكال و ألوان من albatros', None, BAG, S3[1]),
 (34, 3, 'شنطة ترولي سيليكون', 899, 1243, 'مقاس ١٩ بوضة - أشكال و ألوان من albatros', None, BAG, S3[2]),
 (36, 1, 'شنطة لاب توب Extra Bange', 825, 1013, 'ووتربروف - مقاس ٤٧×٣٠ سم - مخرج USB - ألوان مختلفة', None, BAG, FULL),
 (37, 1, 'شنطة لاب توب Multi Meinaili', 675, 843, 'مقاس ١٨ بوضة - مخرج USB', None, BAG, FULL),
 (38, 1, 'شنطة لاب توب Slim Bange', 675, 843, 'مقاس ٤٣×٣٠ سم - مخرج USB', None, BAG, FULL),
 (39, 1, 'شنطة حضانة كارتونيه', 225, 292, 'مقاس ٣٠×٢٠ سم - أشكال و ألوان مختلفة', None, BAG, FULL),
 (40, 1, 'شنطة ظهر مايكروفايبر', 275, 372, '١-٢ سوستة - مقاس ١٦ بوضة - أشكال و ألوان مختلفة', None, BAG, FULL),
 (41, 1, 'شنطة حضانة', 225, 292, 'مقاس ١٢ بوضة', None, BAG, FULL),
 (42, 1, 'شنطة وسط Lupo bianco', 799, 1008, '٣ سوستة - مقاس ١٥×١٠ سم - قطعة واحدة', None, BAG, FULL),
 (43, 1, 'شنطة كروس Mini Black', 449, 618, 'مقاس ١٩×٣٠ سم - مخرج USB', None, BAG, FULL),
 (44, 1, 'شنطة مستلزمات بيبي ROVER', 375, 483, 'كتان - ٣ سوستة - مقاس ٢٠×٣٥×٤٥ سم', None, BAG, FULL),
 (45, 1, 'شنطة تخزين', 225, 267, '١ سوستة - ألوان مختلفة', None, BAG, FULL),
]


def build():
    out = []
    for (page, seq, name, price, old, size, qty, cat, box) in ROWS:
        price = float(price); old = float(old)
        row = {
            'id': 'raneen-ktb22-p%02d-%02d' % (page, seq),
            'store': 'رنين',
            'name': name,
            'price': price,
            'oldPrice': old,
            'startDate': START,
            'endDate': END,
            'dateText': DATETEXT,
            'endType': 'date',
            'category': cat,
            'image': '',
            'size': size,
            'sizeValue': None,
            'sizeUnit': None,
            'unitBasis': '',
            'unitType': '',
            'unitPrice': None,
            'packCount': None,
            'alsoAt': [],
            'srcPage': 'raneen/%s/p%02d' % (SLUG, page),
            'pageNo': page,
            'flyerFile': '%s/p%02d.jpg' % (DIR, page),
            'srcBox': list(box),
            'srcWeb': URL,
            'spec': size,
            'qtyText': '',
            'qtyBasis': 'name',
            'pricePerPiece': price,
            'availabilityNote': None,
            'branchNote': 'جميع الفروع',
            'discountCalc': round((old - price) * 100.0 / old, 1),
        }
        if qty:
            row['sizeValue'] = float(qty)
            row['sizeUnit'] = 'pcs'
            row['unitBasis'] = 'قطعة'
            row['unitType'] = 'عدد'
            row['unitPrice'] = round(price / qty, 2)
            row['pricePerPiece'] = row['unitPrice']
        out.append(row)
    return out


def main():
    rows = build()
    if '--apply' in sys.argv:
        p = os.path.join(HERE, 'offers.json')
        offers = json.load(open(p, encoding='utf-8'))
        offers = [o for o in offers if not str(o.get('id', '')).startswith('raneen-ktb22-')]
        offers.extend(rows)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(offers, ensure_ascii=False, separators=(',', ':')))
        ip = os.path.join(HERE, 'magazines', 'index.json')
        raw = open(ip, encoding='utf-8').read()
        key = 'raneen/' + SLUG
        if key not in raw:
            entry = (' "%s": {\n'
                     '  "dir": "%s",\n  "pages": 45,\n  "cover": "p01.jpg",\n'
                     '  "start": "2026-12-22",\n  "end": "2026-12-23",\n'
                     '  "srcWeb": "%s",\n  "store": "رنين"\n },\n') % (key, DIR, URL)
            i = raw.rstrip().rfind('}')
            new = raw[:i].rstrip() + ',\n' + entry.rstrip().rstrip(',') + '\n}\n'
            json.loads(new)
            open(ip, 'w', encoding='utf-8').write(new)
        print('applied rows %d total offers %d' % (len(rows), len(offers)), file=sys.stderr)
    else:
        print(json.dumps(rows, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    main()
