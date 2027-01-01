#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""رنين: «عروض يناير — كاش باك» (january-savings-cashback) — ٦٥ صفحة، ١–٦ يناير ٢٠٢٧.

المصدر: https://www.wowdeals.me/eg/raneen/catalogs/january-savings-cashback
الصفحات الأولى قسم «عروض الشاشات». الكارت المطبوع هو مصدر الحقيقة.
"""
import json, os, sys
from collections import OrderedDict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'رنين'
DIR = 'magazines/raneen/january-savings-cashback'
SRC_WEB = 'https://www.wowdeals.me/eg/raneen/catalogs/january-savings-cashback'
START = '2027-01-01'
END = '2027-01-06'
DATE_TEXT = 'عروض يناير — شاشات — من ١ إلى ٦ يناير ٢٠٢٧'
CAT = 'إلكترونيات'

AR = str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩')
def ar(s):
    return str(s).translate(AR)

# صفوف الشبكة (٣×٣) كنسبة من الصفحة
G = {
    'r1c1': [3.3, 13.3, 47.2, 25.5], 'r1c2': [51.6, 13.3, 47.2, 25.5],
    'r2c1': [3.3, 39.2, 29.4, 25.9], 'r2c2': [34.4, 39.2, 30.0, 25.9], 'r2c3': [66.0, 39.2, 32.7, 25.9],
    'r3c1': [3.3, 65.5, 29.4, 26.3], 'r3c2': [34.4, 65.5, 30.0, 26.3], 'r3c3': [66.0, 65.5, 32.7, 26.3],
    'q1c1': [3.3, 13.3, 29.4, 25.5], 'q1c2': [34.4, 13.3, 30.0, 25.5], 'q1c3': [66.0, 13.3, 32.7, 25.5],
}
# خلايا الأسعار في صفحات العروض السردية (سامسونج/هاير/LG/توشيبا)
CELLS = {
    'p2a': [8.0, 32.7, 76.8, 4.1],
    'p2b': [8.7, 38.4, 38.6, 3.8], 'p2c': [49.7, 38.4, 35.2, 3.8],
    'p2d': [8.7, 43.0, 38.6, 3.8], 'p2e': [49.7, 43.0, 35.2, 3.8],
    'p2f': [8.7, 47.7, 38.6, 3.8], 'p2g': [49.7, 47.7, 35.2, 3.8],
    'p3a': [10.6, 30.0, 36.3, 3.4], 'p3b': [52.2, 30.0, 37.2, 3.4],
    'p3c': [10.6, 35.9, 36.3, 3.4], 'p3d': [52.2, 35.9, 37.2, 3.4],
    'p3e': [10.6, 41.6, 36.3, 3.4], 'p3f': [52.2, 41.6, 37.2, 3.4],
    'p4a': [56.8, 25.4, 37.4, 3.2], 'p4b': [56.8, 29.5, 37.4, 3.2],
    'p4c': [56.8, 33.7, 37.4, 3.2], 'p4d': [56.8, 37.8, 37.4, 3.2],
    'p4e': [56.8, 68.1, 37.4, 3.2], 'p4f': [56.8, 72.3, 37.4, 3.2],
    'p4g': [56.8, 76.1, 37.4, 3.2], 'p4h': [56.8, 80.2, 37.4, 3.2],
}
BOXES = dict(G); BOXES.update(CELLS)

# (page, box-key, name, inches, price, old, note)
CARDS = [
    # ص٢ — سامسونج
    (2, 'p2a', 'شاشة سامسونج 98 بوصة Crystal UHD', 98, 98888, 114099, 'الطباعة: SAMSUNG TV — Smart UHD · Built-in receiver · HDMI — ضمان سنتين — الموديل UA98U9000HUXEG'),
    (2, 'p2b', 'شاشة سامسونج 85 بوصة Crystal UHD', 85, 54444, 68899, 'الطباعة: SAMSUNG TV — Smart UHD · Built-in receiver · HDMI — ضمان سنتين'),
    (2, 'p2c', 'شاشة سامسونج 65 بوصة Crystal UHD', 65, 25499, 30799, 'الطباعة: SAMSUNG TV — Smart UHD · Built-in receiver · HDMI — ضمان سنتين'),
    (2, 'p2d', 'شاشة سامسونج 58 بوصة Crystal UHD', 58, 20999, 25399, 'الطباعة: SAMSUNG TV — Smart UHD · Built-in receiver · HDMI — ضمان سنتين'),
    (2, 'p2e', 'شاشة سامسونج 50 بوصة Crystal UHD', 50, 17999, 21049, 'الطباعة: SAMSUNG TV — Smart UHD · Built-in receiver · HDMI — ضمان سنتين'),
    (2, 'p2f', 'شاشة سامسونج 43 بوصة Full HD', 43, 13999, 16749, 'الطباعة: SAMSUNG TV — Smart UHD · Built-in receiver · HDMI — ضمان سنتين'),
    (2, 'p2g', 'شاشة سامسونج 32 بوصة HD TV', 32, 8999, 10379, 'الطباعة: SAMSUNG TV — Smart UHD · Built-in receiver · HDMI — ضمان سنتين'),
    # ص٣ — هاير
    (3, 'p3a', 'شاشة هاير H65K85GUX 65 بوصة 4K ULTRA HD', 65, 24999, 29699, 'الطباعة: Haier TV — Smart · HDMI · Google Frameless · Remote Voice Control — ضمان سنتين'),
    (3, 'p3b', 'شاشة هاير H65S80GUX 65 بوصة QLED TV', 65, 26999, 30699, 'الطباعة: Haier TV — Smart · HDMI · Google Frameless · Remote Voice Control — ضمان سنتين'),
    (3, 'p3c', 'شاشة هاير H50S80GUX 50 بوصة QLED TV', 50, 19999, 21449, 'الطباعة: Haier TV — Smart · HDMI · Google Frameless · Remote Voice Control — ضمان سنتين'),
    (3, 'p3d', 'شاشة هاير H55K85GUX 55 بوصة 4K ULTRA HD', 55, 19999, 22749, 'الطباعة: Haier TV — Smart · HDMI · Google Frameless · Remote Voice Control — ضمان سنتين'),
    (3, 'p3e', 'شاشة هاير H32K70G 32 بوصة HD TV', 32, 5999, 7174, 'الطباعة: Haier TV — Smart · HDMI · Google Frameless · Remote Voice Control — ضمان سنتين'),
    (3, 'p3f', 'شاشة هاير H50K85GUX 50 بوصة 4K ULTRA HD', 50, 17999, 19249, 'الطباعة: Haier TV — Smart · HDMI · Google Frameless · Remote Voice Control — ضمان سنتين'),
    # ص٤ — LG
    (4, 'p4a', 'شاشة LG 65NU820B6LA.AFU 65 بوصة UHD', 65, 22999, 31099, 'الطباعة: LG — Smart · Reciever · UHD — ضمان سنتين'),
    (4, 'p4b', 'شاشة LG 55NU820B6LA.AFU 55 بوصة UHD', 55, 21499, 25899, 'الطباعة: LG — Smart · Reciever · UHD — ضمان سنتين'),
    (4, 'p4c', 'شاشة LG 50NU820B6LA.AFU 50 بوصة UHD', 50, 19999, 23649, 'الطباعة: LG — Smart · Reciever · UHD — ضمان سنتين'),
    (4, 'p4d', 'شاشة LG 43NU820B6LA.AFU 43 بوصة UHD', 43, 18499, 20749, 'الطباعة: LG — Smart · Reciever · UHD — ضمان سنتين'),
    # ص٤ — توشيبا
    (4, 'p4e', 'شاشة توشيبا 65C350RP 65 بوصة 4K SMART', 65, 22888, 24749, 'الطباعة: TOSHIBA — 4K SMART · Frameless · Built-in · Receiver — ضمان سنتين'),
    (4, 'p4f', 'شاشة توشيبا 55M450RP 55 بوصة QLED TV', 55, 18888, 22999, 'الطباعة: TOSHIBA — 4K SMART · Frameless · Built-in · Receiver — ضمان سنتين'),
    (4, 'p4g', 'شاشة توشيبا 55C350RP 55 بوصة 4K SMART', 55, 17888, 20849, 'الطباعة: TOSHIBA — 4K SMART · Frameless · Built-in · Receiver — ضمان سنتين'),
    (4, 'p4h', 'شاشة توشيبا 50V35RP 50 بوصة 4K SMART', 50, 16999, 18699, 'الطباعة: TOSHIBA — 4K SMART · Frameless · Built-in · Receiver — ضمان سنتين'),
    # ص٥ — فريش + هيونداي
    (5, 'r1c1', 'شاشة فريش 55MU445G 55 بوصة UHD', 55, 21199, 21649, 'الطباعة: FRESH — Frameless · Smart Google · UHD — ضمان سنتين'),
    (5, 'r1c2', 'شاشة فريش 50MFQ435G 50 بوصة UHD', 50, 15999, 17649, 'الطباعة: FRESH — Smart · Google · UHD — ضمان سنتين'),
    (5, 'r2c1', 'شاشة فريش 43MF423C 43 بوصة FHD', 43, 11499, 12480, 'الطباعة: FRESH — Smart LED · Frameless · FHD — ضمان سنتين'),
    (5, 'r2c2', 'شاشة فريش 40MF423C2 40 بوصة FHD', 40, 9799, 10929, 'الطباعة: FRESH — FHD · Frameless — ضمان سنتين'),
    (5, 'r2c3', 'شاشة فريش 32LH2230 32 بوصة HD', 32, 5555, 6174, 'الطباعة: FRESH — Frameless · HD — ضمان سنتين'),
    (5, 'r3c1', 'شاشة هيونداي L65HYNDA750 65 بوصة QLED', 65, 23999, 25399, 'الطباعة: HYUNDAI APPLIANCES — Smart · Reciever · Frameless · Magic Remote · QLED — ضمان سنتين'),
    (5, 'r3c2', 'شاشة هيونداي L55HYNDA650 55 بوصة UHD', 55, 17999, 18938, 'الطباعة: HYUNDAI APPLIANCES — Smart · Reciever · Frameless · Magic Remote — ضمان سنتين'),
    (5, 'r3c3', 'شاشة هيونداي L50HYNDA650 50 بوصة UHD', 50, 14999, 15799, 'الطباعة: HYUNDAI APPLIANCES — Smart · Reciever · Frameless · Magic Remote — ضمان سنتين'),
    # ص٦ — TAC + ATIA + سينكس
    (6, 'q1c1', 'شاشة TAC 50JE8136F 50 بوصة UHD', 50, 13899, 15149, 'الطباعة: TAC — Smart · UHD · Receiver — ضمان سنتين'),
    (6, 'q1c2', 'شاشة TAC 43JE8126F 43 بوصة FHD', 43, 10499, 11379, 'الطباعة: TAC — Smart · Receiver · Frameless · FHD — ضمان سنتين'),
    (6, 'q1c3', 'شاشة TAC 32JE3110F 32 بوصة HD', 32, 4399, 5024, 'الطباعة: TAC — Frameless · HD — ضمان سنتين'),
    (6, 'r2c1', 'شاشة ATIA 6224002196651 55 بوصة 4K', 55, 15799, 18249, 'الطباعة: ATIA — Smart · Frameless · UHD · 4K — ضمان سنتين'),
    (6, 'r2c2', 'شاشة ATIA ATA 43 FLS-PLS 43 بوصة FHD', 43, 9599, 10579, 'الطباعة: ATIA — Smart · FHD — ضمان سنتين'),
    (6, 'r2c3', 'شاشة ATIA ATA 32 HLN-HON 32 بوصة HD', 32, 4555, 5274, 'الطباعة: ATIA — HD — ضمان سنتين'),
    (6, 'r3c1', 'شاشة سينكس 50S65H 50 بوصة FHD', 50, 14699, 14929, 'الطباعة: Syinix — FHD · Smart · Android · WIFI — ضمان سنتين'),
    (6, 'r3c2', 'شاشة سينكس 43S65H 43 بوصة FHD', 43, 10749, 10929, 'الطباعة: Syinix — FHD · Smart · Android · WIFI — ضمان سنتين'),
    (6, 'r3c3', 'شاشة سينكس 32E61M-S 32 بوصة HD', 32, 4555, 5074, 'الطباعة: Syinix — HD · Frameless — ضمان سنتين'),
]


def build():
    out = []
    for (page, key, name, inches, price, old, note) in CARDS:
        r = OrderedDict()
        r['store'] = STORE; r['name'] = name
        r['price'] = float(price); r['oldPrice'] = float(old) if old else None
        r['startDate'] = START; r['endDate'] = END; r['dateText'] = DATE_TEXT
        r['endType'] = 'date'; r['category'] = CAT; r['image'] = ''
        r['size'] = ar(inches) + ' بوصة'; r['alsoAt'] = []
        r['srcPage'] = '%s/p%02d' % (DIR, page); r['flyerFile'] = '%s/p%02d.jpg' % (DIR, page)
        r['srcBox'] = BOXES[key]; r['pageNo'] = page; r['srcWeb'] = SRC_WEB
        r['id'] = 'raneen-cb1-p%02d-%s' % (page, key)
        r['flyer'] = 'عروض يناير — شاشات'; r['namePrinted'] = ''
        r['printedDiscount'] = None; r['printedSavings'] = None
        r['sizeNote'] = note; r['packCount'] = None
        r['sizeValue'] = None; r['sizeUnit'] = None; r['unitBasis'] = None
        r['unitType'] = None; r['unitPrice'] = None
        r['discountCalc'] = round((old - price) * 100.0 / old, 1) if old else None
        out.append(r)
    return out


if __name__ == '__main__':
    rows = build()
    if '--apply' in sys.argv:
        p = os.path.join(ROOT, 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        data = [o for o in data if not str(o.get('id', '')).startswith('raneen-cb1-')] + rows
        open(p, 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied', len(rows), 'total', len(data))
    else:
        for r in rows:
            print(r['id'], r['name'], r['price'], r['oldPrice'], r['size'])
