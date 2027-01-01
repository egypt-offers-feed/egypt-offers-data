#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""حارس مدى تاريخ الانتهاء — main، ١ يناير ٢٠٢٧.

«أي endDate أبعد من ٦٠ يوم من تاريخ النهاردة على صف جاي من الفيد = يوقف ويطلب مراجعة.
تاريخ سنة كاملة على عرض سوبرماركت مش طبيعي.»

السبب: داتا المتجر بترجّع قلب يوم/شهر (بريكس ٩٥٠ مل: ٢٠٢٧-١٢-١١ بدل ٢٠٢٧-٠١-١١)،
والنتيجة إن كارت على الموقع يقول «آخر سريان ١١ ديسمبر ٢٠٢٧».
"""
import json, os, sys, datetime

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAX_DAYS = 60


def load(p):
    with open(p, encoding='utf-8') as f:
        return json.load(f)


offers_path = os.path.join(HERE, 'build', 'data', 'offers.json')
if not os.path.exists(offers_path):
    offers_path = os.path.join(HERE, 'offers.json')
offers = load(offers_path)

today = datetime.date.today()
far = []
for o in offers:
    end = str(o.get('endDate') or '')[:10]
    if len(end) != 10:
        continue
    try:
        span = (datetime.date.fromisoformat(end) - today).days
    except Exception:
        continue
    if span > MAX_DAYS:
        far.append((span, o))

if far:
    print('enddate-span-guard: REFUSED — تاريخ انتهاء أبعد من %d يوم (النهاردة %s)' % (MAX_DAYS, today))
    for span, o in sorted(far, key=lambda x: -x[0])[:20]:
        print('  %s | %s | %s | %s | +%d يوم' % (
            o.get('id'), o.get('store'), str(o.get('name'))[:45], o.get('endDate'), span))
    print('  راجع الطبعة أو الفيد قبل النشر — متعدّلش الرقم على التخمين')
    sys.exit(1)

print('enddate-span-guard: ok — %d صف، مفيش تاريخ أبعد من %d يوم' % (len(offers), MAX_DAYS))
