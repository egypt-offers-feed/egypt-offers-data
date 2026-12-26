#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""توحيد productKey: أرقام عربي/إنجليزي، همزات، تاء مربوطة، مسافات.

- المفتاح الجديد = اسم مطبَّع + '|' + مقاس مطبَّع.
- الصف اللي اسمه ومقاسه فاضيين يفضل مفتاحه فاضي.
- التشغيل الافتراضي dry run؛ --apply بيكتب.
"""
import json, re, sys, collections, os

AR = '٠١٢٣٤٥٦٧٨٩'
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def to_ascii_digits(s):
    return ''.join(str(AR.index(c)) if c in AR else c for c in s)

def canon_name(s):
    s = s or ''
    s = re.sub(r'[\u064B-\u0652\u0670\u0640]', '', s)      # تشكيل وتطويل
    s = s.replace('أ','ا').replace('إ','ا').replace('آ','ا').replace('ٱ','ا')
    s = s.replace('ى','ي').replace('ئ','ي').replace('ؤ','و')
    s = s.replace('ة','ه')
    s = to_ascii_digits(s).replace('٫','.')
    s = s.lower()
    s = re.sub(r'[^0-9a-z\u0621-\u064A.×+]', '', s)
    return s

def canon_size(s):
    s = to_ascii_digits(s or '').replace('٫','.')
    s = s.replace('كيلو','كجم').replace('كيلوجرام','كجم').replace('كجم','كجم')
    s = s.replace('لتر','لتر').replace('ملل','مل')
    s = re.sub(r'[^0-9a-z\u0621-\u064A.×+]', '', s.lower())
    return s

def key_for(r):
    n = canon_name(r.get('name'))
    z = canon_size(r.get('size'))
    if not n:
        return ''
    return n + '|' + z

def main():
    path = os.path.join(HERE, 'offers.json')
    rows = json.load(open(path, encoding='utf-8'))
    before_empty = sum(1 for r in rows if not (r.get('productKey') or '').strip())
    old = collections.Counter((r.get('productKey') or '') for r in rows)
    old_groups = {k: v for k, v in old.items() if k and v > 1}
    new = collections.Counter(key_for(r) for r in rows)
    new_groups = {k: v for k, v in new.items() if k and v > 1}
    print('rows %d | old empty %d | old groups %d | new groups %d' % (len(rows), before_empty, len(old_groups), len(new_groups)))
    print('new empty %d' % sum(1 for r in rows if not key_for(r)))
    # أمثلة مجموعات اتكوّنت من مفاتيح مختلفة
    shown = 0
    for k, v in sorted(new_groups.items(), key=lambda x: -x[1]):
        olds = {(r.get('productKey') or '') for r in rows if key_for(r) == k}
        if len(olds) > 1 and shown < 8:
            print('--- group', v, 'rows | old keys:', list(olds)[:4])
            for r in rows:
                if key_for(r) == k:
                    print('    ', r['id'], '|', r['store'], '|', r['name'][:45], '|', r.get('size'), '|', r['price'])
            shown += 1
    if '--apply' in sys.argv:
        n = 0
        for r in rows:
            k = key_for(r)
            if k and k != (r.get('productKey') or ''):
                r['productKey'] = k; n += 1
        with open(path, 'w', encoding='utf-8') as f:
            f.write(json.dumps(rows, ensure_ascii=False, separators=(',', ':')))
        print('applied', n)

if __name__ == '__main__':
    main()
