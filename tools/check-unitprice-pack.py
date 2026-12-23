#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""فحص: صف `size` فيه «× N» لازم `unitPrice` يكون محسوب على N كمان.

القاعدة (main، ٢٣ ديسمبر ٢١:٤٧): سعر الوحدة = السعر ÷ (مقاس الوحدة × عدد الباكت)،
مش السعر ÷ مقاس الوحدة بس. الرقم المخزّن من غير الباكت بيطلع × N والموقع بيعرضه غلط.

يشتغل على offers.json في الريبو الحالي. يطبع المخالفين ويخرج بكود ١ لو فيه مخالفة.
صفوف فيها «+» أو «هدية» في المقاس بتتخطى (حساب الهدية مش × N) وبتتطبع لوحدها.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AR = str.maketrans('٠١٢٣٤٥٦٧٨٩', '0123456789')
MUL = re.compile(r'×\s*([0-9٠-٩]+)')
TOL = 0.06


def expected(r, n):
    sv = r.get('sizeValue') or 0
    if not sv or not n:
        return None
    if r.get('sizeUnit') in ('g', 'ml'):
        return r['price'] * 1000.0 / (sv * n)
    return r['price'] / (sv * n)


def main():
    p = os.path.join(HERE, 'offers.json')
    d = json.load(open(p, encoding='utf-8'))
    bad, skipped, checked = [], [], 0
    for r in d:
        size = r.get('size') or ''
        m = MUL.search(size)
        if not m:
            continue
        if '+' in size or 'هدية' in size:
            skipped.append(r['id']); continue
        if not r.get('unitPrice') or not r.get('sizeValue') or not r.get('packCount'):
            continue
        n = int(m.group(1).translate(AR))
        exp = expected(r, n)
        if exp is None:
            continue
        checked += 1
        if abs(exp - r['unitPrice']) > TOL:
            bad.append((r['id'], size, r['price'], r['packCount'], r['unitPrice'], round(exp, 2)))
    print('%d rows checked, %d with unitPrice not computed on packCount, %d skipped (+/gift)'
          % (checked, len(bad), len(skipped)))
    for b in bad:
        print('  %-32s %-22s price=%-8s pack=%-3s stored=%-9s expected=%s' % b)
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
