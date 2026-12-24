#!/usr/bin/env python3
"""zahran happy-new-year audit fixes (main, 24 Dec 07:44).

p20-16: card prints TWO offers - «سعر الظرف» 6/8 and «علبة ١١ ظرف» 143/160.
        The box row was built with the single-envelope size (10 g). Box = 11 x 10 g.
        The envelope row already exists as p20-15 (6/8).
p09-04: printed size is «١٠٥ جم» on a 9+3-free carton, not «١٫٥ جم».
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))

def apply(data):
    by = {r['id']: r for r in data}
    ch = []

    r = by['zahran-hny-p20-16']
    r['size'] = '١١ × ١٠ جم'
    r['sizeValue'] = 110
    r['sizeUnit'] = 'g'
    r['unitBasis'] = 'كجم'
    r['unitType'] = 'وزن'
    r['unitPrice'] = round(r['price'] / 0.110, 2)
    r['packCount'] = 11
    r['sizeNote'] = 'علبة ١١ ظرف - العلبة مطبوع عليها ٢٤ × ١٠ جم'
    r['productKey'] = 'نستلةنسكافية٢×١١٠جمعلبة|١١×١٠جم'
    ch.append(('zahran-hny-p20-16', r['size'], r['sizeValue'], r['unitPrice']))

    r = by['zahran-hny-p09-04']
    r['name'] = 'المراعي زيادي سادة لايت ١٠٥ جم × ٩'
    r['size'] = '١٠٥ جم × ٩'
    r['sizeValue'] = 105
    r['sizeUnit'] = 'g'
    r['unitBasis'] = 'كجم'
    r['unitType'] = 'وزن'
    r['packCount'] = 9
    r['unitPrice'] = round(r['price'] / (9 * 0.105), 2)
    r['sizeNote'] = '+ ٣ مجانًا'
    r['productKey'] = 'المراعيالزياديسادةلايت|١٠٥جم×٩'
    ch.append(('zahran-hny-p09-04', r['size'], r['sizeValue'], r['unitPrice']))
    return ch

if __name__ == '__main__':
    p = os.path.join(HERE, '..', 'offers.json')
    data = json.load(open(p, encoding='utf-8'))
    ch = apply(data)
    for c in ch:
        print('  %s -> size=%s sizeValue=%s unitPrice=%s' % c)
    if '--apply' in sys.argv:
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('written')
