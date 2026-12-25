#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""رنين: new-year-mobile-phones-electronics-offers — ٥ صفحات، ٢٧ صف."""
import json, os, re, sys
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'رنين'
SLUG = 'raneen/new-year-mobile-phones-electronics-offers'
DIR = 'magazines/' + SLUG
START = '2026-12-27'
END = '2026-12-31'
SRC_WEB = 'https://www.wowdeals.me/eg/raneen/catalogs/new-year-mobile-phones-electronics-offers'
BRANCH = 'جميع الفروع'
DATE_TEXT = 'من ٢٧ حتى ٣١ ديسمبر ٢٠٢٦ — في جميع فروع رنين'
CAT = 'إلكترونيات'

CARDS = [
 (2,1,'Apple iPhone 18 Pro 256GB','٢٥٦ جيجا',104999,121574),
 (2,2,'Apple iPhone 17 256GB','٢٥٦ جيجا',74999,84999),
 (2,3,'Samsung Galaxy S26 Ultra 12GB/256GB','١٢ + ٢٥٦ جيجا',72999,83840),
 (2,4,'Itel A200 Plus 3GB/128GB','٣ + ١٢٨ جيجا',7199,8299),
 (2,5,'Itel A100c 2GB/64GB','٢ + ٦٤ جيجا',5699,6499),
 (2,6,'Inoi 101 No Camera','',499,632),
 (3,1,'Infinix Smartwatch XW3GT','',1899,2139),
 (3,2,'Infinix Earbuds XE28','',1299,1619),
 (3,3,'oraimo Earbuds OTW-324','',675,780),
 (3,4,'oraimo Earbuds OTW-631','',2025,2638),
 (4,1,'GRMMA Speaker CT-885','',849,1093),
 (4,2,'GRMMA Speaker CT-442','',444,568),
 (4,3,'SOKANY Speaker TC-671','',425,573),
 (4,4,'TIGER Radio FM/AM','',444,558),
 (4,5,'ASTRA Receiver Magic Pro','',825,1028),
 (4,6,'ASTRA Receiver 10800U','',675,850),
 (4,7,'Benjamin Receiver 9000U','',525,682),
 (4,8,'HiFera ستاند شاشة متحرك','مقاس ٣٢ : ٥٠ بوصة',899,1252),
 (4,9,'HiFera ستاند شاشة متحرك','مقاس ٣٢ : ٦٥ بوصة',799,1152),
 (5,1,'MEDIATECH Subwoofer MT-5619B','',3499,4459),
 (5,2,'MEDIATECH Subwoofer MT-322','',2499,4554),
 (5,3,'PLATINUM Trolly Speaker AH-8050','',3799,4540),
 (5,4,'PLATINUM Subwoofer AH-4006','',1499,2219),
 (5,5,'PLATINUM Speaker AH-825','',1099,1417),
 (5,6,'PLATINUM Speaker AH-620','',799,1199),
 (5,7,'4HAMMER Subwoofer H-5000','',925,1246),
 (5,8,'GRMMA Subwoofer CT-4000','',699,895),
]

def pkey(name, size):
    k = re.sub(r'[\s\-–—.,،:()\[\]/\\*+%]', '', name)
    return k + '|' + re.sub(r'[\s]', '', size or '')

def build():
    out = []
    for page, seq, name, size, price, old in CARDS:
        out.append({
            'id': 'raneen-nym-p%02d-%02d' % (page, seq),
            'store': STORE, 'name': name,
            'price': float(price), 'oldPrice': float(old),
            'startDate': START, 'endDate': END, 'dateText': DATE_TEXT, 'endType': 'date',
            'category': CAT, 'image': '', 'size': size,
            'sizeValue': None, 'sizeUnit': None, 'unitBasis': None, 'unitType': None, 'unitPrice': None,
            'alsoAt': [],
            'srcPage': '%s/p%02d' % (SLUG, page), 'pageNo': page,
            'flyerFile': '%s/p%02d.jpg' % (DIR, page),
            'srcWeb': SRC_WEB, 'printedDiscount': None, 'printedSavings': None,
            'discountCalc': round((old - price) * 100.0 / old, 1) if old else None,
            'availabilityNote': None, 'branchNote': BRANCH,
            'productKey': pkey(name, size),
        })
    return out

if __name__ == '__main__':
    rows = build()
    print('rows:', len(rows))
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
        p = os.path.join(HERE, 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        have = {r['id'] for r in data}
        clash = [r['id'] for r in rows if r['id'] in have]
        if clash:
            print('CLASH', clash); sys.exit(1)
        data.extend(rows)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied %d rows -> total %d' % (len(rows), len(data)))
