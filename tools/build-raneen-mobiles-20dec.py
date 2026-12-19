#!/usr/bin/env python3
"""raneen/mobiles-accessories-discounts-20-december: 27 rows, 4 grid pages.

Read off the printed cards at full resolution: every name, model code, storage
variant, struck price and price came from the card itself. Prices were re-read
on a 2x zoom strip of each price badge before being written (the struck price is
the small yellow line and is the easiest thing to misread).

Layout, measured from the red price badges on each page (not eyeballed):
  p02  3 columns x 2 rows    p03  3 columns x 2 rows + 2 cards across row 3
  p04  2 columns x 2 rows    p05  3 columns x 3 rows
Boxes run from just under the red header to just under the price badge, so each
box holds its own name, product, struck price and price and nothing of the card
next to it.

Warranty badges are printed on most cards ("ضمان سنة من الوكيل" / "ضمان ٣ شهور");
where one is printed it goes into promoNote, and where none is printed promoNote
stays empty - the absence is the card's own information.
"""
import json, os

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = 'mobiles-accessories-discounts-20-december'
DIR = 'magazines/raneen/' + SLUG
URL = 'https://www.wowdeals.me/eg/raneen/catalogs/' + SLUG
ISSUE = '276160'
START, END = '2026-12-20', '2026-12-23'
DATE_TEXT = 'عروض الموبايلات والإكسسوارات — من ٢٠ إلى ٢٣ ديسمبر ٢٠٢٦'
CATEGORY = 'إلكترونيات'
W1 = 'ضمان سنة من الوكيل'
W3 = 'ضمان ٣ شهور'

C3 = [(0.5, 32.6), (33.4, 32.3), (65.9, 33.0)]
C2 = [(0.5, 49.5), (50.6, 48.9)]
ROWS = {
    'p02': ([(12.6, 39.9), (53.2, 40.8)], C3),
    'p03': ([(12.6, 26.6), (39.6, 27.9), (67.9, 26.0)], C3),
    'p04': ([(12.6, 36.9), (50.1, 43.8)], C2),
    'p05': ([(12.6, 26.6), (39.6, 26.8), (66.8, 27.1)], C3),
}
# page -> list of (row index, col index, name, price, oldPrice, promoNote, size)
ITEMS = {
    'p02': [
        (0, 0, 'SAMSUNG Galaxy S26 Ultra 12GB/256GB', 72999, 83840, W1, ''),
        (0, 1, 'SAMSUNG Galaxy S26 FE 5G 8GB/256GB', 41999, 48549, W1, ''),
        (0, 2, 'SAMSUNG Galaxy A18 4G 6GB/128GB', 13999, 17249, W1, ''),
        (1, 0, 'HONOR X6E 4GB/128GB', 10799, 12599, W1, ''),
        (1, 1, 'itel A200 Plus 3GB/128GB', 7299, 8299, W1, ''),
        (1, 2, 'itel A100c 2GB/64GB', 5555, 6499, W1, ''),
    ],
    'p03': [
        (0, 0, 'MEDIATECH SUBWOOFER MT-5619B', 3499, 4459, W1, ''),
        (0, 1, 'MEDIATECH SUBWOOFER MT-515', 2999, 4554, W1, ''),
        (0, 2, 'MEDIATECH SUBWOOFER MT-322', 2499, 4554, W1, ''),
        (1, 0, 'PLATINUM Trolly speaker AH-8050', 3799, 4540, W1, ''),
        (1, 1, 'PLATINUM speaker AH-825', 999, 1417, W1, ''),
        (1, 2, 'PLATINUM speaker AH-620', 799, 1199, W1, ''),
        (2, 0, 'Goldy speaker piezol', 555, 732, W1, ''),
        (2, 1, 'e train speaker SP-31-1', 549, 717, '', ''),
    ],
    'p04': [
        (0, 0, 'Infinix Smartwatch XW3GT', 1775, 2139, W1, ''),
        (0, 1, 'Infinix Earbuds XE28', 1199, 1619, W1, ''),
        (1, 0, 'oraïmo Earbuds OTW-324', 625, 780, W1, ''),
        (1, 1, 'Connectme Smartwatch Sp8 ultra max', 299, 832, '', ''),
    ],
    'p05': [
        (0, 0, 'DAMMA Speaker CT-885', 849, 1093, W3, ''),
        (0, 1, 'DAMMA Speaker CT-442', 444, 568, W3, ''),
        (0, 2, 'SOKANY Speaker TC-671', 425, 573, '', ''),
        (1, 0, 'TIGER radio fm/am', 444, 558, '', ''),
        (1, 1, 'ASTRA Receiver Magic Pro', 825, 1028, W1, ''),
        (1, 2, 'ASTRA Receiver 10800U', 675, 850, W1, ''),
        (2, 0, 'Benjamin Receiver 9000U', 525, 682, W1, ''),
        (2, 1, 'Hi Fera ستاند شاشة متحرك ٣٢-٥٠ بوصة', 899, 1252, '', '٣٢-٥٠ بوصة'),
        (2, 2, 'Hi Fera ستاند شاشة متحرك ٣٢-٦٥ بوصة', 799, 1152, '', '٣٢-٦٥ بوصة'),
    ],
}
# p03 row 3 holds two cards across the full width, not three columns
P03_ROW3 = [(0.5, 49.4), (50.6, 48.9)]


def box(pg, row, col):
    rows, cols = ROWS[pg]
    if pg == 'p03' and row == 2:
        cols = P03_ROW3
    y0, h = rows[row]
    x0, w = cols[col]
    return [round(x0, 1), round(y0, 1), round(w, 1), round(h, 1)]


def build():
    out = []
    for pg in ('p02', 'p03', 'p04', 'p05'):
        n = 0
        for row, col, name, price, old, note, size in ITEMS[pg]:
            n += 1
            out.append({
                'store': 'رنين',
                'name': name,
                'price': price,
                'oldPrice': old,
                'startDate': START,
                'endDate': END,
                'dateText': DATE_TEXT,
                'endType': 'date',
                'category': CATEGORY,
                'image': '',
                'size': size,
                'alsoAt': [],
                'srcPage': 'raneen/%s/%s' % (SLUG, pg),
                'flyerFile': '%s/%s.jpg' % (DIR, pg),
                'pageNo': int(pg[1:]),
                'srcWeb': URL,
                'srcBox': box(pg, row, col),
                'discountCalc': round((old - price) * 100.0 / old, 1),
                'id': 'raneen-%s-%s-%02d' % (ISSUE, pg, n),
                'promoNote': note,
            })
    return out


if __name__ == '__main__':
    rows = build()
    print(json.dumps(rows, ensure_ascii=False, indent=1))
    print('rows', len(rows), file=__import__('sys').stderr)
