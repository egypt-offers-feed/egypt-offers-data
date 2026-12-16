#!/usr/bin/env python3
"""Rows whose card prints a weight/volume but the row carries no sizeValue.

Report only: this tool never fails the build. The owner's rule is that a
printed size must carry the right sizeValue and unit price, but 81 rows broke
that on 16 Dec 2026 and turning it into a hard error then would have stopped
publishing. Run it, fix the SIMPLE rows, and only when the count is near zero
does the condition move into check-size-ranges.py as an ERROR.

SIMPLE   one quantity, one unit            -> 400 جم · 1 كجم · 9كجم · 250 مل
COMPOUND a bonus, a choice, two products,
         or two different units on one
         card                             -> 8 كجم + 1 كجم مجانًا · 10 جم - 120 جم
                                             2×900جرام · 22 جم × 12 قطعة

A "× N قطعة" size counts as COMPOUND on purpose: the total depends on the pack
count, which is a decision, not a reading.

APPLIANCE is its own bucket and must stay empty: a fridge "471 لتر", a washing
machine "8 كجم", an oven "48 لتر", a kettle "1.7 لتر". Those sizes are specs,
not quantities, and a price per litre of fridge is exactly the absurd number
this rule exists to prevent. Never fill a sizeValue from them.

Usage: python3 tools/check-printed-size.py [offers.json]
"""
import json, re, sys

AR = '٠١٢٣٤٥٦٧٨٩'
UNIT = r'(?:جم|جرام|جرامات|كجم|كيلو|كيلوجرام|مل|ملل|ملي|لتر|لترات)'
QTY = re.compile(r'(\d+(?:\.\d+)?)\s*' + UNIT)
COMPOUND_HINTS = ('+', ' أو ', 'مجان', 'هدية', 'هديه', '×', '*')
GIFT = ('هدية', 'هديه', 'مجان', 'فرشاة', 'فرشه')
APPLIANCE = ('غسالة', 'ثلاجة', 'تلاجة', 'فرن', 'سخان', 'غلاية', 'ميكروويف', 'قلاية',
             'خلاط', 'قطاعة', 'فريزر', 'تلفزيون', 'بوتاجاز', 'مكنسة', 'مروحة', 'مكواة',
             'LED', 'موبايل', 'MOBILE', 'لاب توب', 'شاشة', 'غساله', 'ثلاجه')


def norm(s):
    return ''.join(str(AR.index(c)) if c in AR else c for c in str(s))


def classify(row):
    size = norm(row.get('size') or '')
    name = norm(row.get('name') or '')
    if row.get('category') == 'منزل وأجهزة' or any(k in name for k in APPLIANCE):
        return 'appliance'
    if any(k in name for k in GIFT):
        return 'gift'
    qtys = QTY.findall(size)
    if not qtys:
        return None
    if any(h in size for h in COMPOUND_HINTS):
        return 'compound'
    if len(qtys) > 1:
        return 'compound'
    if re.search(r'اشتري|احصل على|هدية|هديه|مجان|\d\s*\+\s*\d|×|\d\s*[xX]\s*\d', name):
        return 'compound'
    return 'simple'


def main(path='offers.json'):
    doc = json.load(open(path, encoding='utf-8'))
    rows = doc['offers'] if isinstance(doc, dict) else doc
    simple, compound, appliance, gift = [], [], [], []
    for o in rows:
        if o.get('sizeValue'):
            continue
        kind = classify(o)
        if kind == 'simple':
            simple.append(o)
        elif kind == 'compound':
            compound.append(o)
        elif kind == 'appliance':
            appliance.append(o)
        elif kind == 'gift':
            gift.append(o)
    print('%d rows print a weight/volume with no sizeValue: %d to fill, %d compound, %d gift cards, %d appliance specs'
          % (len(simple) + len(compound) + len(appliance) + len(gift), len(simple), len(compound), len(gift), len(appliance)))
    print('\nSIMPLE (fill these):')
    for o in simple:
        print('  %-22s %-13s %-42s size=%-16s price=%s'
              % (o['id'], o['store'], o['name'][:40], str(o.get('size'))[:14], o.get('price')))
    print('\nGIFT cards (a bonus item shares the price, leave alone):')
    for o in gift:
        print('  %-22s %-13s %-42s size=%s'
              % (o['id'], o['store'], o['name'][:40], str(o.get('size'))[:24]))
    print('\nAPPLIANCE specs (leave alone, never fill):')
    for o in appliance:
        print('  %-22s %-13s %-42s size=%s'
              % (o['id'], o['store'], o['name'][:40], str(o.get('size'))[:24]))
    print('\nCOMPOUND (leave alone):')
    for o in compound:
        print('  %-22s %-13s %-42s size=%s'
              % (o['id'], o['store'], o['name'][:40], str(o.get('size'))[:24]))
    return 0


if __name__ == '__main__':
    sys.exit(main(*sys.argv[1:2]))
