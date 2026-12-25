#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""حارس: مفيش `id` متكرر في offers.json.

الموقع بيفتح الصف بـ`id`، فصفين بنفس الـid معناه صف واحد بيغطي على التاني.
الحارس ده اتولد بعد ما لقينا `royal-house-mm-p15-21b` مرتين باسمين مختلفين
(٢٥ ديسمبر ٢٠٢٦) وما كانش فيه حارس بيقفشها.
"""
import collections
import json
import os
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main(path=None):
    path = path or os.path.join(HERE, 'offers.json')
    data = json.load(open(path, encoding='utf-8'))
    rows = data['offers'] if isinstance(data, dict) else data
    c = collections.Counter(r.get('id') for r in rows)
    dups = {k: v for k, v in c.items() if v > 1}
    for k, v in sorted(dups.items()):
        names = [r.get('name') for r in rows if r.get('id') == k]
        print('DUPLICATE ID %s x%d: %s' % (k, v, ' | '.join(str(n) for n in names)))
    print('%d rows, %d duplicate ids' % (len(rows), len(dups)))
    return 1 if dups else 0


if __name__ == '__main__':
    sys.exit(main(*sys.argv[1:2]))
