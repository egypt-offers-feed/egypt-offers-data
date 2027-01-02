#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""الفراعنة سنتر — غلاف كتالوج الشبرا: كارت واحد بسعر مطبوع (تسالي ورقة شجر)."""
import json, os, sys
from collections import OrderedDict
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR = 'magazines/el-faraana-center/new-year-homeware-offers-shubra'
row = OrderedDict()
row['store'] = 'الفراعنة سنتر'
row['name'] = 'تسالي ورقة شجر'
row['price'] = 30.0
row['oldPrice'] = 38.0
row['startDate'] = '2027-01-01'; row['endDate'] = '2027-01-06'
row['dateText'] = '١ يناير — ٦ يناير ٢٠٢٧'
row['endType'] = 'date'; row['category'] = 'منزل وأجهزة'; row['image'] = ''
row['size'] = ''; row['alsoAt'] = []
row['srcPage'] = DIR + '/p01'; row['flyerFile'] = DIR + '/p01.jpg'
row['srcBox'] = [3.0, 20.0, 97.0, 80.0]
row['pageNo'] = 1
row['srcWeb'] = 'https://www.wowdeals.me/eg/el-faraana-center/catalogs/new-year-homeware-offers-shubra'
row['id'] = 'ff-ny-p01-c1'
row['flyer'] = 'el-faraana-center-new-year-homeware-offers-shubra'
row['printedDiscount'] = None; row['packCount'] = None; row['unitPrice'] = None
row['discountCalc'] = round((38.0 - 30.0) * 100.0 / 38.0, 1)

if __name__ == '__main__':
    if '--apply' in sys.argv:
        p = os.path.join(ROOT, 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        if any(o.get('id') == row['id'] for o in data):
            print('already present'); sys.exit(0)
        data.append(row)
        open(p, 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('added 1 total', len(data))
    else:
        print(json.dumps(row, ensure_ascii=False, indent=1))
