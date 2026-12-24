# -*- coding: utf-8 -*-
"""رويال هاوس: monthly-magazine-offers (٢٥ ديسمبر ٢٠٢٦ → ٢٠ يناير ٢٠٢٧) — ٦٤ صفحة.

المجلة شبكة منتجات ٤ أعمدة في معظم الصفحات، والسعر لاتيني (93.50) مع سعر قديم
مشطوب و«خصم NN%» و«NN جنية» مطبوعة على البادج. الحجم عربي-هندي وغالباً بيتقرا
غلط على التصغير، فالحجم بيكتب **بس** لما يتأكد على ٢٠٠٠px (سطور الأسعار)،
واللي مايتأكدش بيسيب فاضي.

كل صفحة بتتقرا من صورة سطور (badge + caption) بـ 2000px: /tmp/fh/rh_strip_pNN.png
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'رويال هاوس'
SLUG = 'royal-house-supermarket/monthly-magazine-offers'
DIR = 'magazines/' + SLUG
START, END = '2026-12-25', '2027-01-20'
SRC_WEB = 'https://www.wowdeals.me/eg/royal-house-supermarket/catalogs/monthly-magazine-offers'
DATETEXT = 'من ٢٥ ديسمبر ٢٠٢٦ إلى ٢٠ يناير ٢٠٢٧'

# صفوف البادجات على كل صفحة (y0,y1) — من كشف اللون الأصفر، والعمود ٤ أعمدة ثابتة
GRID = {
 2: [(23.3,25.7),(37.3,39.7),(51.5,53.8),(65.2,67.6),(78.8,81.3),(92.8,95.2)],
}
COLX = [4.4, 28.8, 53.2, 76.5]
COLW = 23.3

# (page,row,col, name, size, sizeValue, unit, price, oldPrice, pct, savings, category, note)
CARDS = [
 # p02 — Cheese
 (2,1,1,'فارم تشيز موزاريلا بلوك','٢٥٠ جم',250,'g',93.50,105.00,11,11.50,'ألبان وأجبان',None),
 (2,1,2,'شيدر ابيض طبيعي','٢٥٠ جم',250,'g',99.00,None,None,None,'ألبان وأجبان',None),
 (2,1,3,'جودا هولندي','٢٥٠ جم',250,'g',109.00,125.00,16,16.00,'ألبان وأجبان',None),
 (2,1,4,'رويال فلمنك هولندي','٢٥٠ جم',250,'g',135.50,142.00,6,6.50,'ألبان وأجبان',None),
 (2,2,1,'بريتو شيدر ايش لايت','٢٥٠ جم',250,'g',154.00,177.50,23,23.50,'ألبان وأجبان',None),
 (2,2,2,'ريكفورد شطة','٢٥٠ جم',250,'g',162.50,190.50,29,28.00,'ألبان وأجبان','الكارت فيه مقاسين: شطة ١٦٢٫٥٠ وسادة ١٤٠٫٠٠ — ده صف الشطة'),
 (2,2,2,'ريكفورد سادة','٢٥٠ جم',250,'g',140.00,149.00,9,9.00,'ألبان وأجبان','الكارت فيه مقاسين: شطة ١٦٢٫٥٠ وسادة ١٤٠٫٠٠ — ده صف السادة'),
 (2,2,3,'افانتي شيدر مطبوخ متنوع','٢٥٠ جم',250,'g',86.50,97.50,11,11.00,'ألبان وأجبان',None),
 (2,2,4,'بهشقان لبنة تركي','٢٥٠ جم',250,'g',103.50,138.50,35,35.00,'ألبان وأجبان',None),
 (2,3,1,'رويال جودا اولد','٢٥٠ جم',250,'g',210.00,260.00,50,50.00,'ألبان وأجبان',None),
 (2,3,2,'رويال جبنة مدخن هولندي','٢٥٠ جم',250,'g',133.00,186.50,53,53.50,'ألبان وأجبان',None),
 (2,3,3,'شيدر احمر طبيعي ايرلندي','٢٥٠ جم',250,'g',111.00,130.50,19,19.50,'ألبان وأجبان',None),
 (2,3,4,'امتال فرنساوي','٢٥٠ جم',250,'g',179.00,195.00,16,16.00,'ألبان وأجبان',None),
 (2,4,1,'جبنة قيري طبيعي','٢٥٠ جم',250,'g',55.00,62.50,7,7.50,'ألبان وأجبان',None),
 (2,4,2,'لافيل جبنة قريش','٢٥٠ جم',250,'g',31.50,39.00,7,7.50,'ألبان وأجبان',None),
 (2,4,3,'لافيل جبنة ملح خفيف','٢٥٠ جم',250,'g',65.00,78.00,13,13.00,'ألبان وأجبان',None),
 (2,4,4,'تشيزا جبنة براميلي - فيتا - اسطنبولي','٢٥٠ جم',250,'g',33.00,39.50,6,6.50,'ألبان وأجبان',None),
 (2,5,1,'بدر الدين كابوريا لحم','٢٥٠ جم',250,'g',124.50,147.50,23,23.00,'لحوم باردة',None),
 (2,5,2,'المراعي لانشون لحمة','٢٥٠ جم',250,'g',60.50,75.50,15,15.00,'لحوم باردة',None),
 (2,5,3,'تست روست بيف - عرق تريانكو','٢٥٠ جم',250,'g',246.50,282.50,36,36.00,'لحوم باردة',None),
 (2,5,4,'تست بسطرمة فاخيوم','٢٥٠ جم',250,'g',238.00,272.00,34,34.00,'لحوم باردة',None),
 (2,6,1,'حلوائي حلاوة ساده','٢٥٠ جم',250,'g',28.00,None,None,None,'حلويات',None),
 (2,6,2,'المروة بولي بالدقة','',None,'g',14.00,18.00,None,None,'مخللات وزيتون','الخانة فيها صنفين بسعرين — الحجم مش متأكد، مسيبه فاضي'),
 (2,6,2,'المروة خيار خردنيس','',None,'g',48.00,80.00,40,32.00,'مخللات وزيتون','الخانة فيها صنفين بسعرين — الحجم مش متأكد، مسيبه فاضي'),
 (2,6,3,'جاردن زيتون كالاماتا اكسترا','٢٥٠ جم',250,'g',78.00,84.00,6,6.00,'مخللات وزيتون',None),
 (2,6,4,'زبدة نيوزيلاندي','٢٥٠ جم',250,'g',130.00,151.00,21,21.00,'ألبان وأجبان',None),
]


def pkey(name):
    return re.sub(r'[\s\-–—.,،:()\[\]/\\*+%"]', '', name) + '|'


def box_for(page, r, c, second=False):
    bands = GRID[page]
    y0, y1 = bands[r - 1]
    x = COLX[c - 1]
    w = COLW
    if second:
        x = x + COLW / 2.0
        w = COLW / 2.0
    x = min(x, 99.9 - w)
    y = round(max(y0 - 11.5, 11.0), 1)
    bottom = (bands[r][0] - 11.5) if r < len(bands) else 98.9
    h = round(min(bottom, 98.9) - y, 1)
    return [round(x, 1), y, round(w, 1), h]


def rows():
    out = []
    seen = {}
    for page, r, c, name, size, sval, unit, price, old, pct, sav, cat, note in CARDS:
        p = 'p%02d' % page
        base = 'royal-house-mm-%s-%d%d' % (p, r, c)
        seen[base] = seen.get(base, 0) + 1
        rid = base if seen[base] == 1 else base + 'b'
        basis = 'كجم' if unit == 'g' else 'لتر'
        utype = 'وزن' if unit == 'g' else 'حجم'
        row = {
            'id': rid,
            'store': STORE, 'name': name,
            'price': price,
            'oldPrice': old,
            'startDate': START, 'endDate': END, 'dateText': DATETEXT,
            'endType': 'date', 'category': cat, 'image': '',
            'size': size,
            'sizeValue': (float(sval) if sval else None),
            'sizeUnit': (unit if sval else None),
            'unitBasis': (basis if sval else None), 'unitType': (utype if sval else None),
            'unitPrice': (round(price / sval * 1000.0, 2) if sval else None),
            'packCount': None, 'alsoAt': [],
            'srcPage': '%s/%s' % (DIR, p), 'pageNo': page,
            'flyerFile': '%s/%s.jpg' % (DIR, p),
            'srcBox': box_for(page, r, c, second=(seen[base] > 1)),
            'srcWeb': SRC_WEB,
            # البادج في المجلة دي بيطبع «خصم NN جنية» بالمبلغ مش بالنسبة،
            # فنسبة الخصم مش مطبوعة (printedDiscount = None) والمبلغ هو المطبوع.
            'printedDiscount': None,
            'printedSavings': (round(old - price, 2) if old else None),
            'discountCalc': (round((old - price) / old * 100.0, 1) if old else None),
            'productKey': pkey(name),
        }
        if note:
            row['sizeNote'] = note
        out.append(row)
    return out


if __name__ == '__main__':
    rs = rows()
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
        p = os.path.join(HERE, 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        have = {r['id'] for r in data}
        add = [r for r in rs if r['id'] not in have]
        data.extend(add)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied %d rows -> total %d' % (len(add), len(data)))
    else:
        print('dry run: %d rows' % len(rs))
        for r in rs:
            print(r['id'], r['name'], '|', r['price'], r['oldPrice'], '|', r['size'], '|', r['unitPrice'], '|', r['srcBox'])
