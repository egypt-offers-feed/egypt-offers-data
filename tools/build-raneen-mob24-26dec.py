#!/usr/bin/env python3
"""raneen/year-end-mobile-phones-accessories-deals (24-26 Dec 2026), page by page.

Cards transcribed by eye from the 720x1018 pages; srcBox is percent of the page.
Page 1 is the cover and repeats three inside offers at the same prices, so it
carries no rows of its own.
"""
import json, os, sys

STORE = 'رنين'
SLUG = 'raneen/year-end-mobile-phones-accessories-deals'
WEB = 'https://www.wowdeals.me/eg/raneen/catalogs/year-end-mobile-phones-accessories-deals'
START, END = '2026-12-24', '2026-12-26'
DATETEXT = 'عروض الموبايلات والإكسسوارات — من ٢٤ إلى ٢٦ ديسمبر ٢٠٢٦'
CAT = 'إلكترونيات'

W1 = 'ضمان سنة من الوكيل'
W2 = 'ضمان سنتين من الوكيل'
W6 = 'ضمان ٦ شهور'

# page -> list of (box, name, price, oldPrice, promoNote)
PAGES = {
    2: [
        ([1, 12, 32, 29], 'SAMSUNG Galaxy S26 Ultra 12GB/512GB', 79999, 95599, W1),
        ([34, 12, 32, 29], 'SAMSUNG Galaxy S26 FE 5G 8GB/512GB', 48999, 60749, W1),
        ([68, 12, 31, 29], 'SAMSUNG Galaxy A18 4G 8GB/256GB', 19999, 23949, W1),
        ([1, 40, 32, 30], 'SAMSUNG Galaxy A08 6GB/128GB', 12999, 15449, W1),
        ([34, 40, 32, 30], 'SAMSUNG Galaxy A08 4GB/128GB', 10999, 13199, W1),
        ([68, 40, 31, 30], 'HONOR 600 8GB/256GB', 29299, 33549, W1),
        ([1, 67, 32, 29], 'Xiaomi Poco C71 4GB/128GB', 8999, 10572, W1),
        ([34, 67, 32, 29], 'Xiaomi Redmi A7 Pro 4GB/64GB', 8599, 10449, W1),
        ([68, 67, 31, 29], 'Xiaomi Redmi A7 3GB/64GB', 7999, 9599, W1),
    ],
    3: [
        ([1, 12, 48, 43], 'Infinix Smartwatch XW4L', 1099, 1399, W1),
        ([50, 12, 49, 43], 'Infinix Earbuds XE04C', 1499, 1901, W1),
        ([1, 55, 48, 41], 'oraimo Smartwatch OSW-809', 799, 924, W1),
        ([50, 55, 49, 41], 'Connectme Smartwatch 9 Ultra2', 749, 1639, W1),
    ],
    4: [
        ([1, 12, 35, 19], 'MEDIATECH SUBWOOFER MT-3333', 4999, 5744, W1),
        ([37, 12, 37, 19], 'MEDIATECH SUBWOOFER MT-330', 1999, 2455, W1),
        ([75, 12, 24, 19], 'SUBWOOFER TG8500', 3599, 4534, W2),
        ([1, 33, 35, 19], 'PHANTOM SUBWOOFER PH-8100/PH-8200', 2399, 3155, W1),
        ([37, 33, 37, 19], 'PHANTOM SUBWOOFER PH-620', 1299, 1695, W1),
        ([75, 33, 24, 19], 'HAMMER SUBWOOFER H-6800', 1499, 2195, W1),
        ([1, 54, 35, 19], 'HAMMER SUBWOOFER H-5800', 999, 1298, W1),
        ([37, 54, 37, 19], 'Goldey SUBWOOFER CX-605', 1099, 1317, W1),
        ([75, 54, 24, 19], 'Goldey SUBWOOFER Cs-541', 599, 767, W1),
        ([1, 75, 35, 18], 'RAMMA SUBWOOFER Ct-470', 615, 767, W6),
        ([37, 75, 37, 18], 'RAMMA SUBWOOFER GT-410', 575, 727, W6),
        ([75, 75, 24, 18], 'RAMMA SUBWOOFER GT 8010', 569, 707, W6),
    ],
    5: [
        ([1, 13, 35, 24], 'سيستم دش أسترا ٧٠ سم + ستاند + لاقط LNB MUTECH 1900U + ريسيفر 6000 فلاشة FHD', 1075, 1639, W1),
        ([37, 13, 37, 24], 'ريسيفر أسترا MINI FHD USB متعدد الوسائط', 899, 1132, W1),
        ([75, 13, 24, 24], 'ريسيفر أسترا ASTRA SAT.TV Mini Magic USB FHD', 799, 993, W1),
        ([1, 41, 35, 24], 'ريسيفر تايجر mini FHD CRI-CR2-QRI-QR2 فلاشة 8000', 699, 868, W1),
        ([37, 41, 37, 24], 'ريسيفر أسترا ASTRA SAT.TV Gold USB FHD', 699, 863, W1),
        ([75, 41, 24, 24], 'RAMMA Speaker CT-886', 899, 1117, W6),
        ([1, 69, 35, 26], 'RAMMA Speaker CT-713', 359, 456, W6),
        ([37, 69, 37, 26], 'SOKANY Speaker LP-V101', 349, 463, None),
        ([75, 69, 24, 26], '7AERO Speaker / Radio Z160', 299, 383, None),
    ],
}


def rows_for(page):
    out = []
    for i, (box, name, price, old, note) in enumerate(PAGES[page], 1):
        r = {
            'id': 'raneen-mob-p%02d-%02d' % (page, i),
            'store': STORE,
            'name': name,
            'price': float(price),
            'oldPrice': float(old) if old else None,
            'startDate': START,
            'endDate': END,
            'dateText': DATETEXT,
            'category': CAT,
            'image': '',
            'size': '',
            'alsoAt': [],
            'srcPage': '%s/p%02d' % (SLUG, page),
            'flyerFile': 'magazines/%s/p%02d.jpg' % (SLUG, page),
            'pageNo': page,
            'srcWeb': WEB,
            'srcBox': box,
            'discountCalc': round((1 - price / old) * 100, 1) if old else None,
        }
        if note:
            r['promoNote'] = note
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
        print('  %-18s %-62s %8.2f <- %8.2f' % (r['id'], r['name'][:62], r['price'], r['oldPrice'] or 0))
    if apply and add:
        data.extend(add)
        open(path, 'w').write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('written, rows now %d' % len(data))
    return 0


if __name__ == '__main__':
    sys.exit(main())
