#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""جرد التغطية: أي إصدار في `magazines/index.json` عنده صفر صفوف في `offers.json`.

    python3 tools/catalog-gap.py            # كل المفاتيح الفاضية مرتّبة
    python3 tools/catalog-gap.py --live     # اللي لسه فيه عمر بس

الربط بيمر من `tools/srckey.py` عشان البادئة `magazines/` تتحيّد (main، ٢٥ ديسمبر ٢٠٢٦).
"""
import argparse, collections, datetime, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from srckey import edition_key  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--live', action='store_true', help='الإصدارات اللي آخر يومها ≥ النهاردة فقط')
    ap.add_argument('--today', default=None, help='YYYY-MM-DD (افتراضي: النهاردة)')
    a = ap.parse_args()
    today = (datetime.date.fromisoformat(a.today) if a.today else datetime.date.today())

    offers = json.load(open(os.path.join(ROOT, 'offers.json'), encoding='utf-8'))
    index = json.load(open(os.path.join(ROOT, 'magazines', 'index.json'), encoding='utf-8'))

    rows = collections.Counter()
    for r in offers:
        k = edition_key(r.get('srcPage'))
        if k:
            rows[k] += 1

    out = []
    for key, v in index.items():
        if rows.get(key):
            continue
        try:
            end = datetime.date.fromisoformat(v.get('end') or '')
        except Exception:
            end = None
        days = (end - today).days if end else None
        if a.live and (days is None or days < 0):
            continue
        pages = v.get('pages') or 0
        out.append((days if days is not None else -9999, pages, key, v.get('store'), v.get('end')))
    out.sort(key=lambda t: (-(max(t[0], 0) * t[1]), -t[0]))

    print('%d مفتاح في الفهرس · %d مفتاح بصفر صفوف · النهاردة %s' % (len(index), len(out), today))
    for days, pages, key, store, end in out:
        print('  days=%-5s pages=%-3d %-58s %-18s end=%s' % (days, pages, key, store, end))
    return 0


if __name__ == '__main__':
    sys.exit(main())
