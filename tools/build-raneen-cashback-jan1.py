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


# شبكات ٣ أعمدة (ص٧ موبايلات، ص٨ إكسسوارات)
COLS = [(3.33, 29.41), (34.41, 29.97), (66.04, 32.74)]
ROWS = {
    7: [(13.33, 23.53), (41.18, 23.92), (66.67, 23.53)],
    8: [(13.33, 13.73), (27.45, 14.12), (41.96, 14.12), (56.47, 14.12), (70.98, 14.51)],
    9: [(16.90, 15.50), (32.40, 15.50), (47.90, 15.50), (63.40, 15.50), (78.90, 15.50)],
    11: [(17.25, 18.00), (35.29, 18.40), (53.73, 19.30), (73.33, 19.40)],
}
def gbox(pg, r, c):
    y, h = ROWS[pg][r - 1]; x, w = COLS[c - 1]
    return [x, y, w, h]

# (page, row, col, name, size, price, old, note)
CARDS_G = [
    # ص٧ — موبايلات
    (7, 1, 1, 'سامسونج Galaxy S26 Ultra 12GB / 256GB', '', 74169, 83840, 'الطباعة: SAMSUNG — ضمان ١ سنة'),
    (7, 1, 2, 'سامسونج Galaxy S26 FE 5G 8GB / 512GB', '', 55999, 60749, 'الطباعة: SAMSUNG — ضمان ١ سنة'),
    (7, 1, 3, 'سامسونج Galaxy A18 4G 8GB / 256GB', '', 22499, 23949, 'الطباعة: SAMSUNG — ضمان ١ سنة'),
    (7, 2, 1, 'أبل iPhone 18 Pro 256GB - Burgundy', '', 108999, 121574, 'الطباعة: Apple — 256GB · Burgundy — ضمان ٢ سنة'),
    (7, 2, 2, 'هونر Honor 600 8GB / 256GB', '', 31499, 33549, 'الطباعة: HONOR — ضمان ١ سنة'),
    (7, 2, 3, 'إنفينكس Infinix Smart 20 4GB / 128GB', '', 9099, 11078, 'الطباعة: Infinix — ضمان ٢ سنة'),
    (7, 3, 1, 'تكنو Tecno Camon Slim 5G 8GB / 256GB', '', 24299, 25925, 'الطباعة: TECNO — ضمان ١ سنة'),
    (7, 3, 2, 'تكنو Tecno Spark Go 3 3GB / 128GB', '', 7499, 8100, 'الطباعة: TECNO — ضمان ١ سنة'),
    (7, 3, 3, 'آيتل Itel A200 Plus 3GB / 128GB', '', 7499, 8299, 'الطباعة: itel — ضمان ١ سنة'),
    # ص٨ — إكسسوارات
    (8, 1, 1, 'MEDIATECH Subwoofer MT-3333', '', 4999, 5744, 'الطباعة: USB - ٣ سماعات + صوت - شاشة ديجيتال - ريموت بلوتوث - يعمل كارت ميموري — ضمان ١ سنة'),
    (8, 1, 2, 'MEDIATECH Subwoofer MT-5619B', '', 3499, 4459, 'الطباعة: عدد ٢ سماعة + صب — ضمان ١ سنة'),
    (8, 1, 3, 'MEDIATECH Subwoofer MT-330', '', 1999, 2455, 'الطباعة: عدد ٢ سماعة + صب — ضمان ١ سنة'),
    (8, 2, 1, 'PLATINUM SUB 2+1 (AH-6060)', '', 3499, 4159, 'الطباعة: LED Light · 40 W · 10 W×2 · USB BLUETOOTH AUX · REMOTE CONTROL — ضمان ١ سنة'),
    (8, 2, 2, 'PLATINUM SUB 2+1 (AH-4006)', '', 1549, 2219, 'الطباعة: LED Light · 10 W · 5 W×2 · USB BLUETOOTH AUX · REMOTE CONTROL — ضمان ١ سنة'),
    (8, 2, 3, 'PLATINUM SUB 8inch (AH-825)', '', 1049, 1417, 'الطباعة: LED Light · 10 W · USB BLUETOOTH AUX · REMOTE CONTROL — ضمان ١ سنة'),
    (8, 3, 1, 'TIGER Subwoofer TG11500', '', 5999, 7874, 'الطباعة: 10 Inch - ٢ قطعة — ضمان ٢ سنة'),
    (8, 3, 2, 'TIGER Subwoofer TG8500', '', 3699, 4534, 'الطباعة: 10 Inch - ٢ قطعة — ضمان ٢ سنة'),
    (8, 3, 3, 'Connectme Smart watch connectme', '', 749, 1639, 'الطباعة: i9 ultra2 WIRELESS CHARGING — ضمان ١ سنة'),
    (8, 4, 1, 'oraímo Smart Watch', '', 799, 924, 'الطباعة: OSW-509 · Aether Black — ضمان ١ سنة'),
    (8, 4, 2, 'oraímo Earbuds SpaceBuds2', '', 2099, 2638, 'الطباعة: OTW-631 Space Grey — ضمان ١ سنة'),
    (8, 4, 3, 'oraímo Earbuds Spacebuds', '', 949, 1217, 'الطباعة: OTW-325 — ضمان ١ سنة'),
    (8, 5, 1, 'oraímo True Wireless Earbuds', '', 799, 917, 'الطباعة: OTW-324S — ضمان ١ سنة'),
    (8, 5, 2, 'oraímo FreePods Neo ENC', '', 699, 780, 'الطباعة: Wireless Earbuds Up to 40 Hours · Black · OTW-324 — ضمان ١ سنة'),
    (8, 5, 3, 'MAJENTIK Majentik Buds Pro', '', 675, 817, 'الطباعة: White — ضمان ١ سنة'),
    # ص٩ — أجهزة كهربائية FRESH
    (9, 1, 1, 'ميكروويف ٣٦ لتر ديجيتال 1000 وات + هدية', '٣٦ لتر', 7239, None, 'الطباعة: 36 لتر - 1000 وات ديجيتال + هدية (طقم على ميكروويف) — ضمان ٢ سنة'),
    (9, 1, 2, 'ميكروويف ٢٨ لتر ميكانيكال 900 وات + هدية', '٢٨ لتر', 5239, None, 'الطباعة: 28 لتر - 900 وات ميكانيكال + هدية (طقم على ميكروويف) — ضمان ٢ سنة'),
    (9, 1, 3, 'فرن كهربائي ٥٥ لتر', '٥٥ لتر', 3699, 3959, 'الطباعة: 55 لتر — ضمان ٢ سنة'),
    (9, 2, 1, 'قلاية بدون زيت ٧ لتر 1800 وات', '٧ لتر', 4199, 4354, 'الطباعة: ٧ لتر - 1800 وات — ضمان ١ سنة'),
    (9, 2, 2, 'قلاية ديجيتال ٥ لتر 1500 وات', '٥ لتر', 2999, 3089, 'الطباعة: ٥ لتر - 1500 وات — ضمان ١ سنة'),
    (9, 2, 3, 'خلاط كهربائي 360 وات 1.5 لتر بمطحنة الشيش', '1.5 لتر', 919, 1009, 'الطباعة: 360 وات - 1.5 لتر بمطحنة الشيش — ضمان ١ سنة'),
    (9, 3, 1, 'هاند بلندر 1000 وات + وعاء + كبة + مضرب بيض', '', 2014, None, 'الطباعة: 1000 وات - ٣×١ (وعاء + كبة + مضرب بيض) — ضمان ١ سنة'),
    (9, 3, 2, 'كبة ٢ لتر 700 وات ٣ أدوات تقطيع', '٢ لتر', 1299, 1402, 'الطباعة: ٢ لتر - 3 أدوات تقطيع - 700 وات — ضمان ١ سنة'),
    (9, 3, 3, 'صانع ساندوتش وافل وشواية 750 وات ستانلس', '', 1777, 1835, 'الطباعة: ٣×١ ساندوتش + وافل + شواية - 750 وات - ستانلس — ضمان ١ سنة'),
    (9, 4, 1, 'ماكينة قهوة أمريكي 600 مللي 600 وات', '600 مللي', 939, 988, 'الطباعة: 600 مللي - 600 وات — ضمان ١ سنة'),
    (9, 4, 2, 'غلاية مياه بيركس ١.٧ لتر 2200 وات', '١.٧ لتر', 875, 925, 'الطباعة: ١.٧ لتر - 2200 وات — ضمان ١ سنة'),
    (9, 4, 3, 'مسطح كهربائي 1500 وات عين واحدة ستانلس', '', 1315, None, 'الطباعة: 1500 وات - ١ عين - كهربائي - ستانلس — ضمان ١ سنة'),
    (9, 5, 1, 'مبرد مياه ٢ حنفية بارد / ساخن', '', 5499, 5799, 'الطباعة: ٢ حنفية بارد / ساخن — ضمان ٢ سنة'),
    (9, 5, 2, 'مكنسة كيس ٥ لتر 1800 وات', '٥ لتر', 3609, None, 'الطباعة: كيس 5 لتر - 1800 وات — ضمان ١ سنة'),
    (9, 5, 3, 'شفاط حمام 20 سم', '20 سم', 799, 851, 'الطباعة: 20 سم - إتجاه واحد - بدون شبكة — ضمان ١ سنة'),
    # ص١١ — SOKANY
    (11, 1, 1, 'SOKANY قلاية بدون زيت 2000 وات ديجيتال', '7.5 لتر', 3839, 4249, 'الطباعة: 2000 وات - ديجيتال - 7.5 لتر — ضمان ١ سنة'),
    (11, 1, 2, 'SOKANY محضر طعام ٩×١', '', 3479, 4029, 'الطباعة: 1×9 - 6000 وات — ضمان ١ سنة'),
    (11, 1, 3, 'SOKANY خلاط ٣×١ 1500 وات', '1.6 لتر', 1379, 1719, 'الطباعة: 1×3 - 1500 وات - 1.6 لتر - اكريليك — ضمان ١ سنة'),
    (11, 2, 1, 'SOKANY كبة ستانلس 5.5 لتر 1000 وات', '5.5 لتر', 1499, 1645, 'الطباعة: 5.5 لتر - 1000 وات — ضمان ١ سنة'),
    (11, 2, 2, 'SOKANY مضرب بيض ٣×١ 800 وات', '', 949, 1119, 'الطباعة: 1×3 - 5 سرعات - 800 وات — ضمان ١ سنة'),
    (11, 2, 3, 'SOKANY صانع ساندوتش ٧×١ 750 وات', '', 2399, 2824, 'الطباعة: 1×7 - 750 وات — ضمان ١ سنة'),
    (11, 3, 1, 'SOKANY ماكينة قهوة تركي ٤ كوب 600 وات', '٤ كوب', 1589, 1745, 'الطباعة: ٤ كوب - 600 وات - ألوان — ضمان ١ سنة'),
    (11, 3, 2, 'SOKANY غلاية بيركس 1.8 لتر 1800 وات', '1.8 لتر', 779, 917, 'الطباعة: 1.8 لتر - 1800 وات — ضمان ١ سنة'),
    (11, 3, 3, 'SOKANY حلة طهي ضغط ٩ لتر ديجيتال 1200 وات', '٩ لتر', 3999, 4405, 'الطباعة: ٩ لتر - ديجيتال - 1200 وات — ضمان ١ سنة'),
    (11, 4, 1, 'SOKANY عجان ستانلس 6 لتر 1600 وات', '6 لتر', 5549, 6175, 'الطباعة: 6 لتر - 1600 وات — ضمان ١ سنة'),
    (11, 4, 2, 'SOKANY جهاز تنظيف بالبخار 2000 وات ستانلس', '', 2499, 2974, 'الطباعة: 2000 وات - ستانلس — ضمان ١ سنة'),
    (11, 4, 3, 'SOKANY مكنسة كهربائية 15 لتر 6000 وات', '15 لتر', 4499, 5019, 'الطباعة: 15 لتر - 6000 وات — ضمان ١ سنة'),
]


def B10(x1, y1, x2, y2):
    return [round(x1 / 901.0 * 100, 2), round(y1 / 1275.0 * 100, 2),
            round((x2 - x1) / 901.0 * 100, 2), round((y2 - y1) / 1275.0 * 100, 2)]

# ص١٠ — TOUCH / ZENOUKI (كروت بأحجام مختلفة) — (name, size, price, old, note, box)
CARDS_X = [
    ('TOUCH مكواة ستريم بخار 2200 وات (40435)', '', 989, 1220, 'الطباعة: قاعدة سيراميك - تنظيف ذاتي - مانع تكوين املاح — 2200 Watt — ضمان سنتين', B10(30, 283, 290, 442)),
    ('TOUCH غلاية زجاج ايمرلد 1800 وات (40326)', '1.8 لتر', 789, 988, 'الطباعة: ١.٨ لتر - حماية من الغلي الجاف - قاعدة لاسلكية - غطاء بقفل امان — 1800 Watt — ضمان سنتين', B10(296, 283, 477, 442)),
    ('TOUCH خلاط باور 1000 وات (40501N)', '1.7 لتر', 1689, 2095, 'الطباعة: مطحنتين - دورق مقاوم للصدمات - ١.٧ لتر - سرعتين مع خاصية PULS - شفرات استانلس - فلتر - شفرة سداسية — 1000 Watt — ضمان سنتين', B10(483, 283, 893, 442)),
    ('TOUCH شواية روستر 2000 وات (40905)', '', 979, 1220, 'الطباعة: سهلة التنظيف - مقبض مقاوم للحرارة - موسّعات قابلة للضبط — 2000 Watt — ضمان سنتين', B10(30, 452, 240, 585)),
    ('TOUCH مضرب بيض 600 وات (40583)', '', 849, 967, 'الطباعة: 600 Watt - صوت منخفض أثناء التشغيل — ضمان سنتين', B10(243, 452, 415, 585)),
    ('TOUCH مضرب بيض 300 وات (40581)', '', 699, 767, 'الطباعة: 300 Watt - خمس سرعات مع سرعة تيربو — ضمان سنتين', B10(415, 452, 660, 585)),
    ('TOUCH عصارة برتقال 50 وات (40513N)', '1.8 لتر', 839, 1050, 'الطباعة: ١.٨ لتر - اتجاهين - رأس مزدوج للعصر — 50 Watt — ضمان سنتين', B10(666, 452, 893, 585)),
    ('TOUCH محضر طعام كيتنة 1000 وات (40510N)', '', 3119, 3840, 'الطباعة: خلاط - ٣٦ وظيفة - كبة - عصارة برتقال - مطحنة - مبشرة - اسلحة بشر وتقطيع — 1000 Watt — ضمان سنتين', B10(30, 590, 452, 735)),
    ('TOUCH هاند بلندر سماش 7×1 800 وات (40591)', '', 1899, 2074, 'الطباعة: سرعتين - سرعة مزدوجة - سكينة حادة استانلس ستيل - كبة ٥٠٠ مللي - دورق ٦٠٠ مللي — 800 Watt — ضمان سنتين', B10(458, 590, 893, 735)),
    ('TOUCH مروحة سرعة عالية 12 بوصة (40175)', '12 بوصة', 2099, 2595, 'الطباعة: اكثر من ٣ ستاند - حائط - خاصية سوينج - ٦ ريشة - ٥/٨ ساعة تايمر - ٣ سرعات - ريموت كنترول — 2500 لفة/دقيقة — ضمان سنتين', B10(30, 738, 452, 835)),
    ('TOUCH مكنسة توربين بلس 2600 وات (40805N)', '10 لتر', 5399, 6650, 'الطباعة: أتربة ومياه (شفط وطرد) - ١٠ لتر - سلك طويل ٥ متر - قوة شفط 470 واط هوائي — 2600 Watt — ضمان سنتين', B10(458, 738, 893, 835)),
    ('TOUCH مكواة جراند ماكس 3000 وات (40450)', '', 1789, 2205, 'الطباعة: قاعدة سيراميك - مانع تكون املاح - تنظيف ذاتي - منع تنقيط - هدية شنطة محلية - فصل تلقائي بعد ٥ دقائق (امفي) / ١٠ ثواني (راسي) — 3000 Watt — ضمان سنتين', B10(30, 878, 237, 1205)),
    ('TOUCH هاند بلندر سماش ميكس 800 وات (40590)', '', 1299, 1519, 'الطباعة: سرعة مزدوجة - دورق ٦٠٠ مللي - سكينة حادة استانلس ستيل — 800 Watt — ضمان سنتين', B10(240, 878, 382, 1008)),
    ('TOUCH دفاية معدن برستيج 2000 وات (41111)', '', 1449, 1890, 'الطباعة: التشغيل بالحائط أو على الارض - ٣ درجات للتسخين (٧٥٠ / ١٢٥٠ / ٢٠٠٠ واط) - مروحة تيربو - حماية من الحرارة الزائدة - آمنة على الأطفال — 2000 Watt — ضمان سنتين', B10(240, 1012, 382, 1205)),
    ('TOUCH خلاط بيرفكت بلس 600 وات (40573)', '1.5 لتر', 1629, 2015, 'الطباعة: كبة لحم - مطحنة - دورق ١.٥ لتر - سرعتين مع وظيفة Puls — 600 Watt — ضمان سنتين', B10(385, 878, 478, 1008)),
    ('TOUCH دفاية ستايل 2000 وات (41109)', '', 1069, 1340, 'الطباعة: توزيع افقي للهواء - فصل تلقائي عند الوقوع - سطح عازل للحرارة - تشغيل منفصل للمروحة - آمنة على الأطفال — 2000 Watt — ضمان سنتين', B10(385, 1012, 478, 1205)),
    ('TOUCH مبرد مياة أسود 50 وات (40390B)', '', 5639, 6950, 'الطباعة: خزان تبريد ٣.٢ لتر استانلس ستيل ٣٠٤ - سعة التسخين ١ لتر — 50 Watt — ضمان سنتين', B10(480, 878, 690, 1205)),
    ('TOUCH مبرد مياة أبيض 50 وات (40390)', '', 5539, 6820, 'الطباعة: خزان تبريد ٣.٢ لتر استانلس ستيل ٣٠٤ - سعة التسخين ١ لتر — 50 Watt — ضمان سنتين', B10(690, 878, 893, 1205)),
]


def B12(x1, y1, x2, y2):
    return [round(x1 / 901.0 * 100, 2), round(y1 / 1275.0 * 100, 2),
            round((x2 - x1) / 901.0 * 100, 2), round((y2 - y1) / 1275.0 * 100, 2)]

# ص١٢ — Tefal / Moulinex / KRUPS MEGA SALE — (name, size, price, old, printedDiscount, note, box)
CARDS_12 = [
    ('تيفال قلاية ايزي فراى ماكس', '6 لتر', 4999, 6420, None, 'الطباعة: بدون زيت - سعة ٦ لتر - مانع رائحة — بادج الخصم المطبوع -14% مش متسق مع فرق السعر (٢٢٪) فاتشال', B12(20, 505, 290, 720)),
    ('تيفال مكواة بخار الترا جليس', '', 2999, 3735, None, 'الطباعة: قاعدة سيراميك - 2800 وات — بادج الخصم المطبوع -14% مش متسق مع فرق السعر (٢٠٪) فاتشال', B12(300, 505, 590, 720)),
    ('تيفال مروحة سايلنس فورس', '', 2549, 2920, 13, 'الطباعة: تحكم من بعد - تدفق هواء قوي - تقنية الصمت', B12(600, 505, 890, 720)),
    ('تيفال غلاية زجاج', '1.7 لتر', 2599, 3029, 14, 'الطباعة: جسم زجاج - مؤشر اضاءة - 1.7 لتر', B12(20, 740, 290, 955)),
    ('مولينكس قطاعة ايزي بريس', '500 مللي', 2099, 2974, None, 'الطباعة: سعة 500 مللي - شفرات استانلس — بادج الخصم المطبوع -23% مش متسق مع فرق السعر (٢٩٪) فاتشال', B12(300, 740, 590, 955)),
    ('مولينكس خلاط يدوي تربو ميكس', '', 1199, 1875, None, 'الطباعة: 350 واط - مفرمة — بادج الخصم المطبوع -25% مش متسق مع فرق السعر (٣٦٪) فاتشال', B12(600, 740, 890, 955)),
    ('مولينكس خلاط بلند فورس', '2 لتر', 3299, 4430, 26, 'الطباعة: دورق ٢ لتر - خاصية PULSE - 800 واط', B12(20, 972, 290, 1190)),
    ('مولينكس خلاط سوبر بلندر', '1.5 لتر', 3299, 3881, 15, 'الطباعة: مطحنة ومبشرة - دورق ١.٥ لتر - 700 واط', B12(300, 972, 590, 1190)),
    ('مولينكس محضر طعام 27 وظيفة', '', 4999, 6419, None, 'الطباعة: ٢٧ وظيفة - نظام طهي متعدد - 1000 واط — بادج الخصم المطبوع -14% مش متسق مع فرق السعر (٢٢٪) فاتشال', B12(600, 972, 890, 1190)),
]


# ص١٣ — Mienta — (name, size, price, old, note, box)
CARDS_13 = [
    ('Mienta غلاية ستانلس 1800-2200 وات', '1.7 لتر', 1499, 2024, 'الطباعة: 1800-2200 وات - ١.٧ لتر', B12(20, 385, 290, 583)),
    ('Mienta مضرب بيض 500 وات', '', 1375, 1759, 'الطباعة: ٥٠٠ وات - ٥ سرعات + تيربو', B12(300, 385, 590, 583)),
    ('Mienta مضرب غاطس 1000 وات', '', 2199, 2704, 'الطباعة: ١٠٠٠ وات - ٧ في ١ وظائف - قطاعة ٥٠٠ مل', B12(600, 385, 890, 583)),
    ('Mienta غلاية سوداء 1800-2200 وات', '1.7 لتر', 899, 1119, 'الطباعة: 1800-2200 وات - ١.٧ لتر', B12(20, 598, 290, 790)),
    ('Mienta كبة 750 وات', '2 لتر', 1349, 1669, 'الطباعة: ٧٥٠ وات - ٢ لتر', B12(300, 598, 590, 790)),
    ('Mienta مضرب غاطس 1000 وات 4 في 1', '', 1799, 2204, 'الطباعة: ١٠٠٠ وات - ٤ في ١ وظائف - وعاء مدرج ٧٠٠ مل', B12(600, 598, 890, 790)),
    ('Mienta عجان 1300 وات', '5.5 لتر', 5799, 7549, 'الطباعة: ١٣٠٠ وات - وعاء ٥.٥ لتر', B12(20, 808, 290, 995)),
    ('Mienta مكواة بالبخار', '350 مل', 1199, 1519, 'الطباعة: ٢٢٠٠ وات - سعة الخزان ٣٥٠ مل', B12(300, 808, 590, 995)),
    ('Mienta دفاية مروحة 2000 وات', '', 999, 1319, 'الطباعة: ٢٠٠٠ وات - وظيفة الهواء البارد', B12(600, 808, 890, 995)),
    ('Mienta عجان 2000 وات', '10 لتر', 9799, 11499, 'الطباعة: ٢٠٠٠ وات - وعاء ١٠ لتر', B12(20, 1008, 290, 1205)),
    ('Mienta صانعة ساندويتشات 750 وات', '', 2899, 3299, 'الطباعة: ٧٥٠ وات - ٣ أسطح للتوست والبانيني والوافل', B12(300, 1008, 590, 1205)),
    ('Mienta مكواة بالبخار ستاند 1600 وات', '', 4499, 4929, 'الطباعة: ١٦٠٠ وات - تسخين سريع خلال ٤٠ ثانية', B12(600, 1008, 890, 1205)),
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
    for (page, row, col, name, size, price, old, note) in CARDS_G:
        r_cat = 'منزل وأجهزة' if page in (9, 11) else CAT
        r = OrderedDict()
        r['store'] = STORE; r['name'] = name
        r['price'] = float(price); r['oldPrice'] = float(old) if old else None
        r['startDate'] = START; r['endDate'] = END; r['dateText'] = DATE_TEXT
        r['endType'] = 'date'; r['category'] = r_cat; r['image'] = ''
        r['size'] = size; r['alsoAt'] = []
        r['srcPage'] = '%s/p%02d' % (DIR, page); r['flyerFile'] = '%s/p%02d.jpg' % (DIR, page)
        r['srcBox'] = gbox(page, row, col); r['pageNo'] = page; r['srcWeb'] = SRC_WEB
        r['id'] = 'raneen-cb1-p%02d-r%dc%d' % (page, row, col)
        r['flyer'] = 'عروض يناير — شاشات وإلكترونيات'; r['namePrinted'] = ''
        r['printedDiscount'] = None; r['printedSavings'] = None
        r['sizeNote'] = note; r['packCount'] = None
        r['sizeValue'] = None; r['sizeUnit'] = None; r['unitBasis'] = None
        r['unitType'] = None; r['unitPrice'] = None
        r['discountCalc'] = round((old - price) * 100.0 / old, 1) if old else None
        out.append(r)
    for i, (name, size, price, old, note, box) in enumerate(CARDS_X, 1):
        r = OrderedDict()
        r['store'] = STORE; r['name'] = name
        r['price'] = float(price); r['oldPrice'] = float(old) if old else None
        r['startDate'] = START; r['endDate'] = END; r['dateText'] = DATE_TEXT
        r['endType'] = 'date'; r['category'] = 'منزل وأجهزة'; r['image'] = ''
        r['size'] = size; r['alsoAt'] = []
        r['srcPage'] = '%s/p10' % DIR; r['flyerFile'] = '%s/p10.jpg' % DIR
        r['srcBox'] = box; r['pageNo'] = 10; r['srcWeb'] = SRC_WEB
        r['id'] = 'raneen-cb1-p10-%02d' % i
        r['flyer'] = 'عروض يناير — شاشات وإلكترونيات'; r['namePrinted'] = ''
        r['printedDiscount'] = None; r['printedSavings'] = None
        r['sizeNote'] = note; r['packCount'] = None
        r['sizeValue'] = None; r['sizeUnit'] = None; r['unitBasis'] = None
        r['unitType'] = None; r['unitPrice'] = None
        r['discountCalc'] = round((old - price) * 100.0 / old, 1) if old else None
        out.append(r)
    for i, (name, size, price, old, pd, note, box) in enumerate(CARDS_12, 1):
        r = OrderedDict()
        r['store'] = STORE; r['name'] = name
        r['price'] = float(price); r['oldPrice'] = float(old) if old else None
        r['startDate'] = START; r['endDate'] = END; r['dateText'] = DATE_TEXT
        r['endType'] = 'date'; r['category'] = 'منزل وأجهزة'; r['image'] = ''
        r['size'] = size; r['alsoAt'] = []
        r['srcPage'] = '%s/p12' % DIR; r['flyerFile'] = '%s/p12.jpg' % DIR
        r['srcBox'] = box; r['pageNo'] = 12; r['srcWeb'] = SRC_WEB
        r['id'] = 'raneen-cb1-p12-%02d' % i
        r['flyer'] = 'عروض يناير — شاشات وإلكترونيات'; r['namePrinted'] = ''
        r['printedDiscount'] = pd; r['printedSavings'] = None
        r['sizeNote'] = note; r['packCount'] = None
        r['sizeValue'] = None; r['sizeUnit'] = None; r['unitBasis'] = None
        r['unitType'] = None; r['unitPrice'] = None
        r['discountCalc'] = round((old - price) * 100.0 / old, 1) if old else None
        out.append(r)
    for i, (name, size, price, old, note, box) in enumerate(CARDS_13, 1):
        r = OrderedDict()
        r['store'] = STORE; r['name'] = name
        r['price'] = float(price); r['oldPrice'] = float(old) if old else None
        r['startDate'] = START; r['endDate'] = END; r['dateText'] = DATE_TEXT
        r['endType'] = 'date'; r['category'] = 'منزل وأجهزة'; r['image'] = ''
        r['size'] = size; r['alsoAt'] = []
        r['srcPage'] = '%s/p13' % DIR; r['flyerFile'] = '%s/p13.jpg' % DIR
        r['srcBox'] = box; r['pageNo'] = 13; r['srcWeb'] = SRC_WEB
        r['id'] = 'raneen-cb1-p13-%02d' % i
        r['flyer'] = 'عروض يناير — شاشات وإلكترونيات'; r['namePrinted'] = ''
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
