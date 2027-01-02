#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""كارفور — «عيد ميلاد كارفور ٢٤ سنة: Electronics & Appliances» (٦٢ صفحة) ١٢ يناير ٢٠٢٧.
الصفحة فيها ٤ أو ٨ كروت: شيب عدد القطع فوق شمال، سعر قديم في مستطيل أحمر وسعر البيع في
مستطيل أصفر، بادج نسبة فوق يمين، والاسم العربي + الإنجليزي يمين السعر.
--apply يضيف الجديد بس (مفيش full replacement)."""
import json, sys

DIR = 'magazines/carrefour/24th-anniversary-electronics-appliances-offers'
WEB = 'https://www.wowdeals.me/eg/carrefour/catalogs/24th-anniversary-electronics-appliances-offers'
START, END = '2027-01-01', '2027-01-12'
DATETEXT = 'عروض عيد ميلاد كارفور ٢٤ سنة — من ١ يناير ٢٠٢٧ حتى ١٢ يناير ٢٠٢٧'
FLYER = 'عيد ميلاد كارفور ٢٤ سنة — إلكترونيات وأجهزة منزلية'
CAT = 'إلكترونيات وأجهزة منزلية'

# (page, idx, name, namePrinted, size, pack, price, old, badge, box[x,y,w,h], note)
P = [
 # ص١ — الغلاف وفي آخره ٦ كروت
 (1, 1, 'تليفزيون هاير OLED ٥٥ بوصة', 'تليفزيون كامل / OLED TV 55" — Haier', '٥٥ بوصة', 1,
  17499.0, 33999.0, 48, [1, 49, 32, 22], 'الطباعة: 4K UHD — 120Hz — Google TV — Dolby — موديل H55S80GUX'),
 (1, 2, 'تليفزيون إل جي نانو ٦٥ بوصة', 'تليفزيون فائق الكفاءة / NANO TV 65" — LG', '٦٥ بوصة', 1,
  22999.0, 40999.0, 43, [34, 49, 32, 22], 'الطباعة: 4K UHD — موديل 65NANO8260B6'),
 (1, 3, 'تليفزيون سامسونج ميني ليد ٥٥ بوصة', 'تليفزيون مينى ليد / MINI LED TV 55" — Samsung', '٥٥ بوصة', 1,
  20999.0, 35999.0, 41, [67, 49, 32, 22], 'الطباعة: Mini LED RGB — موديل M70H'),
 (1, 4, 'ميكروويف فريش ٢٥ لتر', 'ميكروويف / Microwave — FRESH', '٢٥ لتر', 1,
  4399.0, 5499.0, 20, [1, 73, 32, 20], 'الطباعة: 25L — 850W — 5 Heating — 2 Years warranty — FRESH'),
 (1, 5, 'غسالة زانوسي ٨ كجم', 'غسالة الملابس / Washing Machine — ZANUSSI', '٨ كجم', 1,
  14999.0, 17900.0, 16, [34, 73, 32, 20], 'الطباعة: 8 KG — 1200RPM — 12 Programmes — Perla Max — ZANUSSI'),
 (1, 6, 'غسالة أطباق بيكو ١٤ فرد', 'غسالة أطباق / Dishwasher — beko', '١٤ فرد', 1,
  17999.0, 19999.0, 10, [67, 73, 32, 20], 'الطباعة: 14 Person — 5 Programmes — 5 Years Warranty — beko'),
 # ص٣ — ٩ صف (٦ كروت + ٣ متوفر أيضًا)
 (3, 1, 'تليفزيون LED ٣٢ بوصة JD3110B', 'تليفزيون إل إي دي 32" / LED TV 32" JD3110B — TAC', '٣٢ بوصة', 1,
  4399.0, 7999.0, 45, [1, 3, 98, 21], 'الطباعة: 32" — Frameless — 2 HDMI — 2 USB — HD — TAC'),
 (3, 2, 'تليفزيون LED ٣٢ بوصة LH223', 'تليفزيون إل إي دي 32" / LED TV 32" LH223 — FRESH', '٣٢ بوصة', 1,
  5555.0, 8100.0, 31, [1, 26, 49, 22], 'الطباعة: 32" — 2 HDMI — USB — HD — FRESH'),
 (3, 3, 'تليفزيون LED ٣٢ بوصة KHD32A-DW2', 'تليفزيون إل إي دي 32" / LED TV 32" KHD32A-DW2 — PLUTO', '٣٢ بوصة', 1,
  4999.0, 7999.0, 37, [50, 26, 49, 12], 'الطباعة: 32" — 2 HDMI — USB — HD — Frameless — PLUTO'),
 (3, 4, 'تليفزيون LED ٤٣ بوصة KHD32A', 'تليفزيون إل إي دي / LED TV 43" — PLUTO', '٤٣ بوصة', 1,
  8999.0, None, None, [86, 40, 13, 4], 'الطباعة: متوفر أيضًا 43 بوصة بـ 8999'),
 (3, 5, 'تليفزيون LED ٣٢ بوصة L32VIEWA425', 'تليفزيون إل إي دي 32" / LED TV 32" L32VIEWA425 — VIEW', '٣٢ بوصة', 1,
  3899.0, 6999.0, 44, [1, 49, 98, 12], 'الطباعة: 32" — 2 HDMI — 2 USB — HD — VIEW — فقط في كارفور'),
 (3, 6, 'تليفزيون سمارت ٥٠ بوصة', 'تليفزيون سمارت / Smart TV 50" — VIEW', '٥٠ بوصة', 1,
  12899.0, None, None, [86, 63, 13, 4], 'الطباعة: متوفر أيضًا 50" Smart بـ 12899'),
 (3, 7, 'تليفزيون LED ٣٢ بوصة A4Q', 'تليفزيون إل إي دي 32" / LED TV 32" A4Q — Hisense', '٣٢ بوصة', 1,
  7899.0, 9999.0, 21, [1, 73, 49, 20], 'الطباعة: 32" — 3 HDMI — 2 USB — HD — Hisense'),
 (3, 8, 'تليفزيون LED ٣٢ بوصة UT32SHV6/V5', 'تليفزيون إل إي دي 32" / LED TV 32" UT32SHV6/V5 — ULTRA', '٣٢ بوصة', 1,
  6499.0, 9999.0, 35, [50, 73, 49, 12], 'الطباعة: 32" — 2 HDMI — 2 USB — HD — ULTRA'),
 (3, 9, 'تليفزيون LED ٣٢ بوصة (متوفر أيضًا)', 'تليفزيون إل إي دي / LED TV 32" — ULTRA', '٣٢ بوصة', 1,
  4999.0, None, None, [86, 86, 13, 4], 'الطباعة: متوفر أيضًا 32 بوصة بـ 4999'),
 # ص٤ — ٧ صف (٦ كروت + ١ متوفر أيضًا)
 (4, 1, 'تليفزيون سمارت LED ٤٠ بوصة MF435G', 'تليفزيون إل إي دي 40" / LED TV 40" MF435G (Google) — FRESH', '٤٠ بوصة', 1,
  9799.0, 14999.0, 34, [1, 3, 98, 21], 'الطباعة: 40" — 3 HDMI — 2 USB — Full HD — Google TV — FRESH'),
 (4, 2, 'تليفزيون سمارت LED ٤٣ بوصة MF423C', 'تليفزيون إل إي دي 43" / LED TV 43" MF423C — FRESH', '٤٣ بوصة', 1,
  11499.0, 16450.0, 30, [1, 26, 49, 22], 'الطباعة: 43" — 2 HDMI — 2 USB — Full HD — FRESH'),
 (4, 3, 'تليفزيون سمارت ٤٣ بوصة Tizen JE8126F', 'تليفزيون إل إي دي 43" / LED TV 43" JE8126F — Tizen OS Samsung', '٤٣ بوصة', 1,
  10499.0, 18999.0, 44, [50, 26, 49, 12], 'الطباعة: 43" — Smart Tizen OS — Built in Receiver — JAC'),
 (4, 4, 'تليفزيون ٤٣ بوصة (متوفر أيضًا)', 'تليفزيون إل إي دي / LED TV 43" — JAC', '٤٣ بوصة', 1,
  10999.0, None, None, [86, 40, 13, 4], 'الطباعة: متوفر أيضًا 43 بوصة بـ 10999'),
 (4, 5, 'تليفزيون LED ٤٣ بوصة JE3120FM', 'تليفزيون إل إي دي 43" / LED TV 43" JE3120FM — JAC', '٤٣ بوصة', 1,
  7799.0, 15999.0, 51, [1, 49, 98, 21], 'الطباعة: 43" — 3 HDMI — 2 USB — Full HD — I-CAST — JAC — فقط في كارفور'),
 (4, 6, 'تليفزيون ميني ليد ٤٣ بوصة M60H', 'تليفزيون إل إي دي 43" / LED TV 43" M60H — Samsung', '٤٣ بوصة', 1,
  15999.0, 21599.0, 25, [1, 73, 49, 20], 'الطباعة: 43" — Mini LED — 3 HDMI — 2 USB — Full HD — Samsung'),
 (4, 7, 'تليفزيون كوليد ٤٣ بوصة O5S', 'تليفزيون كوليد 43" / OLED TV 43" O5S — Hisense', '٤٣ بوصة', 1,
  12999.0, 18999.0, 31, [50, 73, 49, 20], 'الطباعة: 43" — 3 HDMI — 2 USB — Full HD — Hisense'),
 # ص٥ — ٧ صف (٦ كروت + ١ متوفر أيضًا)
 (5, 1, 'تليفزيون كوليد ٥٠ بوصة Q5S', 'تليفزيون كوليد / QLED TV 50" Q5S — Hisense', '٥٠ بوصة', 1,
  15999.0, 26999.0, 40, [1, 3, 98, 21], 'الطباعة: 50" — 4K ULTRA HD — Hi-OLED Color — AI Sports Mode — Noise Reduction — NEW 2026 — Hisense'),
 (5, 2, 'تليفزيون كوليد ٥٠ بوصة MFO435G', 'تليفزيون كامل / QLED TV 50" MFO435G — FRESH', '٥٠ بوصة', 1,
  15999.0, 22499.0, 28, [1, 26, 49, 22], 'الطباعة: 50" — 4K ULTRA HD — 3 HDMI — 2 USB — Frameless — FRESH'),
 (5, 3, 'تليفزيون LED ٥٠ بوصة L50HYNDA650', 'تليفزيون إل إي دي / LED TV 50" L50HYNDA650 — HYUNDAI', '٥٠ بوصة', 1,
  14999.0, 22999.0, 34, [50, 26, 49, 22], 'الطباعة: 50" — 4K ULTRA HD — 3 HDMI — 2 USB — Built in Receiver — HYUNDAI'),
 (5, 4, 'تليفزيون سمارت ٥٠ بوصة JE8136F', 'تليفزيون إل إي دي / LED TV 50" JE8136F — JAC', '٥٠ بوصة', 1,
  13899.0, 21999.0, 36, [1, 49, 98, 11], 'الطباعة: 50" — 4K ULTRA HD — Tizen OS — Built in Receiver — JAC — فقط في كارفور'),
 (5, 5, 'تليفزيون سمارت ٥٠ بوصة جوجل', 'تليفزيون سمارت / Smart TV 50" Google — JAC', '٥٠ بوصة', 1,
  13899.0, None, None, [85, 61, 14, 6], 'الطباعة: متوفر أيضًا 50" SMART GOOGLE بـ 13899'),
 (5, 6, 'تليفزيون ميني ليد ٥٠ بوصة M60H', 'تليفزيون إل إي دي / LED TV 50" M60H — Samsung', '٥٠ بوصة', 1,
  18499.0, 25999.0, 28, [1, 73, 49, 20], 'الطباعة: 50" — Mini LED — 3 HDMI — 2 USB — Full HD — Samsung'),
 (5, 7, 'تليفزيون كوليد ٥٠ بوصة 50V37SP', 'تليفزيون كوليد / QLED TV 50" 50V37SP — TOSHIBA', '٥٠ بوصة', 1,
  16999.0, 27999.0, 39, [50, 73, 49, 20], 'الطباعة: 50" — 3 HDMI — 2 USB — Built in Receiver — 4K ULTRA HD — TOSHIBA'),
 # ص٦ — ٦ صف
 (6, 1, 'تليفزيون سمارت LED ٥٥ بوصة C350RP', 'تليفزيون إل إي دي / LED TV 55" C350RP — TOSHIBA', '٥٥ بوصة', 1,
  17999.0, 29999.0, 40, [1, 3, 98, 21], 'الطباعة: 55" — SMART 4K — 4K ULTRA HD — 3 HDMI — 2 USB — Built in Receiver — TOSHIBA'),
 (6, 2, 'تليفزيون سمارت LED ٥٥ بوصة L55HYNDA650', 'تليفزيون إل إي دي / LED TV 55" L55HYNDA650 — HYUNDAI', '٥٥ بوصة', 1,
  17999.0, 25999.0, 30, [1, 26, 49, 22], 'الطباعة: 55" — 4K ULTRA HD — 3 HDMI — 2 USB — Built in Receiver — Magic Remote — HYUNDAI'),
 (6, 3, 'تليفزيون سمارت LED ٥٥ بوصة UT55SUH4', 'تليفزيون إل إي دي / LED TV 55" UT55SUH4 — ULTRA', '٥٥ بوصة', 1,
  16999.0, 23999.0, 29, [50, 26, 49, 22], 'الطباعة: 55" — 4K ULTRA HD — 2 HDMI — 2 USB — Built in Receiver — ULTRA'),
 (6, 4, 'تليفزيون كوليد ٥٥ بوصة O61Q', 'تليفزيون كوليد / OLED TV 55" O61Q — Hisense', '٥٥ بوصة', 1,
  18999.0, 29999.0, 36, [1, 49, 98, 22], 'الطباعة: 55" — 4K ULTRA HD — 4 HDMI — 2 USB — Dolby Vision — Smooth Motion — Hisense'),
 (6, 5, 'تليفزيون كوليد ٥٨ بوصة M450RP', 'تليفزيون كوليد / QLED TV 58" M450RP — TOSHIBA', '٥٨ بوصة', 1,
  19999.0, 32999.0, 39, [1, 73, 49, 20], 'الطباعة: 58" — 4K QLED — REGZA — 3 HDMI — 2 USB — 120Hz — TOSHIBA'),
 (6, 6, 'تليفزيون LED ٥٨ بوصة JE8136F', 'تليفزيون إل إي دي / LED TV 58" JE8136F — JAC', '٥٨ بوصة', 1,
  15999.0, 25999.0, 38, [50, 73, 49, 20], 'الطباعة: 58" — 4K ULTRA HD — Tizen OS — Built in Receiver — JAC — فقط في كارفور'),
 # ص٧ — ٦ صف (٦٥ بوصة)
 (7, 1, 'تليفزيون ميني ليد ٦٥ بوصة M70H', 'تليفزيون مينى ليد / MINI LED TV 65" M70H — Samsung', '٦٥ بوصة', 1,
  26999.0, 53999.0, 50, [1, 3, 98, 21], 'الطباعة: 65" — Mini LED RGB — 4K ULTRA HD — 3 HDMI — USB — RGB — Samsung'),
 (7, 2, 'تليفزيون سمارت LED ٦٥ بوصة UT65SUH2', 'تليفزيون إل إي دي / LED TV 65" UT65SUH2 — ULTRA', '٦٥ بوصة', 1,
  20999.0, 28999.0, 27, [1, 26, 49, 22], 'الطباعة: 65" — 4K ULTRA HD — 2 HDMI — 2 USB — Built in Receiver — ULTRA'),
 (7, 3, 'تليفزيون سمارت LED ٦٥ بوصة JE8135F', 'تليفزيون إل إي دي / LED TV 65" JE8135F — JAC', '٦٥ بوصة', 1,
  18999.0, 31999.0, 40, [50, 26, 49, 22], 'الطباعة: 65" — 4K ULTRA HD — Tizen OS — 3 HDMI — 2 USB — Built in Receiver — JAC — فقط في كارفور'),
 (7, 4, 'تليفزيون سمارت LED ٦٥ بوصة C350RP', 'تليفزيون إل إي دي / LED TV 65" C350RP — TOSHIBA', '٦٥ بوصة', 1,
  22999.0, 36999.0, 37, [1, 49, 98, 22], 'الطباعة: 65" — 4K ULTRA HD — 3 HDMI — 2 USB — Built in Receiver — TOSHIBA'),
 (7, 5, 'تليفزيون كوليد ٦٥ بوصة Q61Q', 'تليفزيون كوليد / OLED TV 65" Q61Q — Hisense', '٦٥ بوصة', 1,
  25499.0, 34999.0, 27, [1, 73, 49, 20], 'الطباعة: 65" — 4K ULTRA HD — 4 HDMI — 2 USB — Hisense — فقط في كارفور'),
 (7, 6, 'تليفزيون LED ٦٥ بوصة H65K80EU', 'تليفزيون إل إي دي / LED TV 65" H65K80EU — Haier', '٦٥ بوصة', 1,
  24999.0, 34999.0, 28, [50, 73, 49, 20], 'الطباعة: 65" — 4K ULTRA HD — Google TV — Bluetooth 5.1 — 4 HDMI — 2 USB — Haier'),
 # ص٨ — ٦ صف (٧٥ بوصة)
 (8, 1, 'تليفزيون نانو فوركي ٧٥ بوصة NUB20B6', 'تليفزيون نانو فوركي / NANO TV 75" NANO 75NUB20B6 — LG', '٧٥ بوصة', 1,
  34999.0, 59999.0, 41, [1, 3, 98, 21], 'الطباعة: 75" — 4K ULTRA HD — Nano Detail Enhancer — a7 Gen 9 — HDR10 Pro — 3 HDMI — USB — LG'),
 (8, 2, 'تليفزيون LED ٧٥ بوصة A6Q', 'تليفزيون إل إي دي / LED TV 75" A6Q — Hisense', '٧٥ بوصة', 1,
  34999.0, 44999.0, 22, [1, 26, 49, 22], 'الطباعة: 75" — 4K ULTRA HD — VIDAA — 4 HDMI — 2 USB — Hisense'),
 (8, 3, 'تليفزيون سمارت LED ٧٥ بوصة UT75SUH2', 'تليفزيون إل إي دي / LED TV 75" UT75SUH2 — ULTRA', '٧٥ بوصة', 1,
  30999.0, 38999.0, 20, [50, 26, 49, 22], 'الطباعة: 75" — 4K ULTRA HD — 2 HDMI — 2 USB — Built in Receiver — ULTRA'),
 (8, 4, 'تليفزيون ميني ليد ٧٥ بوصة M70H', 'تليفزيون مينى ليد / MINI LED TV 75" M70H — Samsung', '٧٥ بوصة', 1,
  39999.0, 62999.0, 36, [1, 49, 98, 22], 'الطباعة: 75" — Mini LED RGB — 4K ULTRA HD — 3 HDMI — USB — RGB — Samsung — فقط في كارفور'),
 (8, 5, 'تليفزيون كوليد ٧٥ بوصة H75S80GUX', 'تليفزيون كوليد / OLED TV 75" H75S80GUX — Haier', '٧٥ بوصة', 1,
  37999.0, 51999.0, 26, [1, 73, 49, 20], 'الطباعة: 75" — 4K ULTRA HD — Google TV — 120Hz — Bluetooth 5.1 — 4 HDMI — 2 USB — Haier'),
 (8, 6, 'تليفزيون LED ٧٥ بوصة U8000H', 'تليفزيون إل إي دي / LED TV 75" U8000H — Samsung', '٧٥ بوصة', 1,
  35999.0, 50999.0, 29, [50, 73, 49, 20], 'الطباعة: 75" — Crystal UHD — 3 HDMI — USB — Built in Receiver — Samsung'),
 # ص٩ — ٤ صف (٣ كروت + ١ متوفر أيضًا)
 (9, 1, 'تليفزيون كوليد ٥٥ بوصة M450RP', 'تليفزيون كوليد / QLED TV 55" M450RP — TOSHIBA', '٥٥ بوصة', 1,
  18999.0, 34999.0, 45, [1, 3, 82, 21], 'الطباعة: 55" — 4K QLED — Dolby Vision Atmos — REGZA Power Audio — 3 HDMI — 2 USB — 120Hz — TOSHIBA — فقط في كارفور'),
 (9, 2, 'تليفزيون كوليد ٦٥ بوصة (متوفر أيضًا)', 'تليفزيون كوليد / QLED TV 65" — TOSHIBA', '٦٥ بوصة', 1,
  25999.0, None, None, [86, 13, 13, 5], 'الطباعة: متوفر أيضًا 65 بوصة QLED بـ 25999'),
 (9, 3, 'تليفزيون QNED ٥٥ بوصة QNED 7FB6T', 'تليفزيون كيونيد / QNED TV 55" QNED 7FB6T — LG', '٥٥ بوصة', 1,
  25499.0, 50999.0, 50, [1, 26, 82, 42], 'الطباعة: 55" — evo AI Mini LED — Dynamic QNED Color Pro — Dolby Atmos — α8 AI Processor Gen3 — 4K ULTRA HD — 4 HDMI — LG'),
 (9, 4, 'تليفزيون أوليد ٥٥ بوصة S85H', 'تليفزيون أوليد / OLED TV 55" S85H — Samsung', '٥٥ بوصة', 1,
  52999.0, 95999.0, 44, [1, 72, 82, 21], 'الطباعة: 55" — OLED — 4K ULTRA HD — 4 HDMI — 2 USB — Built in Receiver — Samsung'),
 # ص١٠ — ٤ صف (منهم باقتين)
 (10, 1, 'تليفزيون كوليد ٦٥ بوصة H65Q80GUX', 'تليفزيون كوليد / QLED TV 65" H65Q80GUX — Haier', '٦٥ بوصة', 1,
  26999.0, 38999.0, 30, [1, 3, 82, 21], 'الطباعة: 65" — Google TV — 120Hz — Game Mode — AI Picture Quality — 4K ULTRA HD — 4 HDMI — Haier'),
 (10, 2, 'تليفزيون QNED ٦٥ بوصة QNED 7FB6T', 'تليفزيون كيونيد / QNED TV 65" QNED 7FB6T — LG', '٦٥ بوصة', 1,
  31599.0, 64999.0, 51, [1, 26, 82, 22], 'الطباعة: 65" — evo AI Mini LED — Dynamic QNED Color Pro — Dolby Atmos — α8 AI Processor Gen3 — 4K ULTRA HD — 4 HDMI — LG'),
 (10, 3, 'تليفزيون أوليد فريم ٦٥ بوصة + مسرح منزلي سامسونج', 'تليفزيون كوليد فريم + مسرح منزلي / OLED FRAME 65" LS03H + MUSIC FRAME — Samsung', '٦٥ بوصة', 1,
  65999.0, 77999.0, 15, [1, 49, 98, 22], 'الطباعة: باقة — OLED FRAME 65" LS03H + MUSIC FRAME — 4K ULTRA HD — 4 HDMI — Samsung'),
 (10, 4, 'تليفزيون أوليد ٦٥ بوصة S85H + ساوند بار B450', 'تليفزيون أوليد + ساوند بار / OLED TV 65" S85H + Sound bar B450 — Samsung', '٦٥ بوصة', 1,
  69999.0, 118999.0, 41, [1, 73, 98, 20], 'الطباعة: باقة — OLED TV 65" S85H + Sound bar Samsung B450 — 4K ULTRA HD — Samsung'),
 # ص١١ — ٤ صف (٧٥/٧٧/٨٣ بوصة — ٣ باقت)
 (11, 1, 'تليفزيون QNED ٧٥ بوصة QNED 7FB6T', 'تليفزيون كيونيد / QNED TV 75" QNED 7FB6T — LG', '٧٥ بوصة', 1,
  42999.0, 79999.0, 46, [1, 3, 82, 21], 'الطباعة: 75" — evo AI Mini LED — Dynamic QNED Color Pro — Dolby Atmos — α8 AI Processor Gen3 — 4K ULTRA HD — 4 HDMI — LG'),
 (11, 2, 'تليفزيون أوليد فريم ٧٥ بوصة + مسرح منزلي سامسونج', 'تليفزيون أوليد فريم + مسرح منزلي / OLED FRAME 75" LS03H + MUSIC FRAME Samsung Sound — Samsung', '٧٥ بوصة', 1,
  79999.0, 112999.0, 29, [1, 26, 98, 22], 'الطباعة: باقة — OLED FRAME 75" LS03H + MUSIC FRAME Samsung Sound — 4K ULTRA HD — 4 HDMI — Samsung'),
 (11, 3, 'تليفزيون أوليد ٧٧ بوصة S85H + مسرح منزلي سامسونج', 'تليفزيون أوليد + مسرح منزلي / OLED TV 77" S85H + MUSIC FRAME Samsung Sound bar — Samsung', '٧٧ بوصة', 1,
  139999.0, 184999.0, 24, [1, 49, 98, 22], 'الطباعة: باقة — OLED TV 77" S85H + MUSIC FRAME Samsung Sound bar — 4K ULTRA HD — Samsung'),
 (11, 4, 'تليفزيون أوليد ٨٣ بوصة S85H + مسرح منزلي سامسونج', 'تليفزيون أوليد + مسرح منزلي / OLED 83" S85H + MUSIC FRAME Samsung Sound bar — Samsung', '٨٣ بوصة', 1,
  179999.0, 249999.0, 28, [1, 73, 98, 20], 'الطباعة: باقة — OLED 83" S85H + MUSIC FRAME Samsung Sound bar — 4K ULTRA HD — 4 HDMI — OLED — Samsung'),
 # ص١٢ — ٤ صف (٨٥ بوصة)
 (12, 1, 'تليفزيون سمارت LED ٨٥ بوصة C350RP', 'تليفزيون إل إي دي / LED TV 85" C350RP — TOSHIBA', '٨٥ بوصة', 1,
  47999.0, 74999.0, 36, [1, 3, 98, 21], 'الطباعة: 85" — SMART TV C350 — REGZA Engine ZR — REGZA Power Audio — AI 4K Clarity — Designed to Japan — TOSHIBA'),
 (12, 2, 'تليفزيون سمارت LED ٨٥ بوصة U8000H', 'تليفزيون إل إي دي / LED TV 85" U8000H — Samsung', '٨٥ بوصة', 1,
  54999.0, 76999.0, 28, [1, 26, 98, 22], 'الطباعة: 85" — Crystal UHD — 4K ULTRA HD — 3 HDMI — 2 USB — Built in Receiver — Samsung'),
 (12, 3, 'تليفزيون كوليد ٨٥ بوصة H85S80GU', 'تليفزيون كوليد / OLED TV 85" H85S80GU — Haier', '٨٥ بوصة', 1,
  58999.0, 79999.0, 26, [1, 49, 98, 22], 'الطباعة: 85" — QLED — Google TV — Game Mode — Gaming-120Hz — AI Picture Quality — Bluetooth 5.1 — 4 HDMI — Haier'),
 (12, 4, 'تليفزيون QNED ٨٥ بوصة QNED 7FB6T', 'تليفزيون كيونيد / QNED TV 85" QNED 7FB6T — LG', '٨٥ بوصة', 1,
  67499.0, 119999.0, 43, [1, 73, 98, 20], 'الطباعة: 85" — evo AI Mini LED — Dynamic QNED Color Pro — Dolby Atmos — α8 AI Processor Gen3 — 4K ULTRA HD — 4 HDMI — LG'),
 # ص١٣ — ٤ صف (٩٨/١٠٠ بوصة — باقتان)
 (13, 1, 'تليفزيون سمارت LED ٩٨ بوصة U9000H', 'تليفزيون إل إي دي / LED TV 98" U9000H — Samsung', '٩٨ بوصة', 1,
  99999.0, 177999.0, 43, [1, 3, 98, 21], 'الطباعة: 98" — Crystal UHD — 4K ULTRA HD — 4 HDMI — 2 USB — Built in Receiver — Samsung'),
 (13, 2, 'تليفزيون ميني ليد ١٠٠ بوصة M90H + مكبر صوت ST40 F', 'تليفزيون كوليد فريم + مكبر صوت / Mini LED 100" M90H + Samsung Sound Tower ST40 F — Samsung', '١٠٠ بوصة', 1,
  179999.0, 216999.0, 17, [1, 26, 98, 22], 'الطباعة: باقة — Mini LED 100" M90H + Samsung Sound Tower ST40 F — 4K ULTRA HD — 4 HDMI — 2 USB — Samsung'),
 (13, 3, 'تليفزيون ميني ليد ١٠٠ بوصة H100S90FUX', 'تليفزيون مينى ليد / MINI LED TV 100" H100S90FUX — Haier', '١٠٠ بوصة', 1,
  199999.0, 329999.0, 39, [1, 49, 98, 22], 'الطباعة: 100" — Mini LED — Google TV — AI Picture Quality — Motion Estimation — Bluetooth 5.1 — 4 HDMI — Haier'),
 (13, 4, 'تليفزيون كيونيد ١٠٠ بوصة QN80H + مكبر صوت ST50', 'تليفزيون كيونيد + مكبر صوت / QNED 100" QN80H + Samsung Sound Tower ST50 — Samsung', '١٠٠ بوصة', 1,
  279999.0, 431999.0, 35, [1, 73, 98, 20], 'الطباعة: باقة — QNED 100" QN80H + Samsung Sound Tower ST50 — Neo QLED — 4K ULTRA HD — 4 HDMI — 2 USB — Samsung'),
 # ص١٤ — ٥ صف (أنظمة صوت)
 (14, 1, 'ساوند بار جي بي إل SB550', 'جي بي إل ساوند بار / JBL SOUNDBAR SB550 WLS BLACK — JBL', '', 1,
  12599.0, 16999.0, 25, [1, 3, 98, 21], 'الطباعة: 3.1-channel cinematic soundbar — 5.25-inch wireless subwoofer — Up to 250W output power — Bluetooth 5.3 — JBL'),
 (14, 2, 'زيروتك سماعة ٨ بوصة P8D', 'زيروتك سماعة خارجية / ZEROTECH SPEAKER 8" P8D — ZEROTECH', '', 1,
  8499.0, 11499.0, 26, [1, 26, 49, 22], 'الطباعة: 8 بوصة — Bluetooth 5.3 — Battery 7000mAh — 50W x2 power output — Dual 8-inch speakers — ضمان ١٨ شهر'),
 (14, 3, 'زيروتك سماعة ٨ بوصة ترولي P8DT', 'زيروتك سماعة خارجية ترولي / ZEROTECH SPEAKER 8" TROLLEY P8DT — ZEROTECH', '', 1,
  9499.0, 12999.0, 26, [50, 26, 49, 22], 'الطباعة: 8 بوصة — Bluetooth 5.3 — 100W output — USB/TF card/AUX/FM radio — Trolley — ضمان ١٨ شهر'),
 (14, 4, 'سماعة جي بي إل جو ٥ الترا', 'جي بي إل سماعة خارجية / JBL GO5 ULTRA — JBL', '', 1,
  2499.0, 3599.0, 30, [1, 73, 49, 20], 'الطباعة: Portable — Bluetooth — up to 10 hours of battery life — JBL — وفيه سعر خاص لعملاء تنجيد ٢١٩٩ مش عرض الكارت'),
 (14, 5, 'إنفينكس سماعة XMS03', 'إنفينكس سماعة خارجية / INFINIX XMS03 SPEAKER — INFINIX', '', 1,
  699.0, 1299.0, 46, [50, 73, 49, 20], 'الطباعة: Wireless Output power 5W — Bluetooth — Battery 500mAh — Portable Speaker — ضمان سنة — INFINIX'),
 # ص١٥ — ٨ صف (سماعات راس وأذن)
 (15, 1, 'سماعة راس جي بي إل T530BT', 'جي بي إل سماعة راس / JBL T530BT WLS — JBL', '', 1,
  2799.0, 3999.0, 30, [1, 3, 49, 22], 'الطباعة: Headphones Wireless — JBL — وفيه سعر خاص لعملاء تنجيد ٢٢٩٩ مش عرض الكارت'),
 (15, 2, 'سماعة راس كاردو AIR', 'كاردو سماعة راس / CARDOO HEADPHONE AIR — CARDOO', '', 1,
  1799.0, 2999.0, 40, [50, 3, 49, 22], 'الطباعة: Headphones Bluetooth 6.0 — 600 mAh — ANC — CARDOO — وفيه سعر خاص لعملاء تنجيد ١٦٩٩ مش عرض الكارت'),
 (15, 3, 'سماعة راس بيت كوينز هولو برو ANC', 'بيت كوينز سماعة راس / BITKOINZ Holo Pro ANC Headset — BITKOINZ', '', 1,
  1399.0, 2099.0, 33, [1, 26, 49, 22], 'الطباعة: Headphones Bluetooth — ANC Mode — HD Microphone — BITKOINZ'),
 (15, 4, 'سماعة راس ريفرسونج EA205', 'ريفرسونج سماعة راس / RIVERSONG BLUETOOTH HEADSET EA205 — RIVERSONG', '', 1,
  899.0, 1399.0, 35, [50, 26, 49, 22], 'الطباعة: Wireless Headphones — Battery 200mAh — up to 6 hours of playback — 1.5 hours charge time — ضمان سنة — RIVERSONG'),
 (15, 5, 'سماعة راس جنوبي H3', 'جنوبي سماعة راس / Jnuobi HEADPHONE H3 — Jnuobi', '', 1,
  499.0, 999.0, 50, [1, 49, 49, 22], 'الطباعة: Wireless Headphones — 36H — Surround Stereo — ضمان سنة — Jnuobi'),
 (15, 6, 'سماعة راس ماجنتك MH-003', 'ماجنتك سماعة راس / MAJENTK HEADPHONE MH-003 — MAJENTK', '', 1,
  749.0, 1299.0, 42, [50, 49, 49, 22], 'الطباعة: Wireless Headphones — 18-Hour Battery — 400mAh rechargeable battery — ضمان سنة — MAJENTK'),
 (15, 7, 'سماعة أذن جنوبي X-2-3-4-5-6', 'سماعة اذن جنوبي / JNUOBI X-2-3-4-5-6 EARPHONE — JNUOBI', '', 1,
  49.0, 129.0, 62, [1, 73, 49, 20], 'الطباعة: Earphone Wired — ضمان سنة — JNUOBI'),
 (15, 8, 'سماعة أذن لافينتو HP667', 'سماعة اذن لافينتو / L\'AVVENTO EARPHON WIRD BLK HP667 — L\'AVVENTO', '', 1,
  159.0, 299.0, 46, [50, 73, 49, 20], 'الطباعة: Earphone Wired — ضمان سنة — L\'AVVENTO'),
 # ص١٦ — ٥ صف (موبايلات)
 (16, 1, 'ايفون ١٨ برو ماكس أسود', 'ايفون ١٨ برو ماكس / IPHONE 18 PRO MAX Black — Apple', '', 1,
  109999.0, 129999.0, 15, [1, 3, 34, 48], 'الطباعة: Hexa Core — 12GB RAM — Storage 256GB — HSPA, LTE, 5G — وفيه سعر خاص لعملاء تنجيد ٩٩٩٩٩ مش عرض الكارت'),
 (16, 2, 'ايفون ١٨ برو ماكس برجندي', 'ايفون ١٨ برو ماكس / IPHONE 18 PRO MAX Burgundy — Apple', '', 1,
  109999.0, None, None, [35, 22, 15, 7], 'الطباعة: متوفر أيضًا iphone 18 pro max burgundy بـ 109999'),
 (16, 3, 'ايفون ١٧ برو ماكس', 'ايفون ١٧ برو ماكس / IPHONE 17 PRO MAX — Apple', '', 1,
  88888.0, 120000.0, 25, [50, 3, 49, 48], 'الطباعة: Hexa Core — 12GB RAM — Storage 256GB — HSPA, LTE, 5G — Apple'),
 (16, 4, 'ايفون ١٦ وردي', 'ايفون ١٦ / IPHONE 16 Pink — Apple', '', 1,
  63999.0, 81999.0, 21, [1, 49, 49, 44], 'الطباعة: Apple A18 Bionic — 8GB RAM — Storage 128GB — HSPA, LTE, 5G — Apple'),
 (16, 5, 'ايفون ١٥', 'ايفون ١٥ / APPLE IPHONE 15 — Apple', '', 1,
  55999.0, 73999.0, 24, [50, 49, 49, 44], 'الطباعة: Apple A16 Bionic (4 nm) — 6GB RAM — Storage 128GB — HSPA, LTE-A, 5G — Apple'),
 # ص١٧ — ٦ صف (سامسونج)
 (17, 1, 'سامسونج Z فولد ٨ الترا', 'سامسونج Z التر / SAMSUNG Z Fold8 Ultra — Samsung', '', 1,
  142999.0, 189999.0, 24, [1, 3, 49, 25], 'الطباعة: Qualcomm SM8850-AD Snapdragon 8 Elite Gen 5 (3 nm) — 12GB RAM — Storage 256GB — HSPA, LTE, 5G — ضمان سنة — Samsung'),
 (17, 2, 'سامسونج S26 الترا', 'سامسونج S26 الترا / SAMSUNG S26 ULTRA — Samsung', '', 1,
  74269.0, 99999.0, 26, [50, 3, 49, 46], 'الطباعة: Qualcomm SM8850-ADP Snapdragon 8 Elite Gen 5 (3 nm) — 12GB RAM — Storage 256GB — HSPA, LTE (CA), 5G — ضمان سنة — Samsung'),
 (17, 3, 'سامسونج A57', 'سامسونج A57 / SAMSUNG A57 — Samsung', '', 1,
  35999.0, 48999.0, 26, [1, 50, 49, 20], 'الطباعة: Octa-core (4x2.9 GHz Cortex-A720 & 4x2.6 GHz Cortex-A520) — 12GB RAM — Storage 256GB — HSPA, LTE (CA), 5G — ضمان سنة — Samsung'),
 (17, 4, 'سامسونج جالاكسي A18', 'سامسونج A18 / GALAXY A18 — Samsung', '', 1,
  15199.0, 19499.0, 22, [50, 50, 49, 20], 'الطباعة: 2x2.4 GHz & 6x2.0 GHz Cortex-A55 — 6GB RAM — Storage 128GB — HSPA, LTE — ضمان سنة — Samsung'),
 (17, 5, 'سامسونج A27', 'سامسونج A27 / SAMSUNG A27 — Samsung', '', 1,
  24699.0, 32999.0, 25, [1, 73, 49, 20], 'الطباعة: Qualcomm SM6475-AB Snapdragon 6 Gen 3 (4 nm) — 8GB RAM — Storage 256GB — HSPA, LTE, 5G — ضمان سنة — Samsung'),
 (17, 6, 'سامسونج A07S', 'سامسونج A07S / SAMSUNG A07S — Samsung', '', 1,
  8699.0, 10999.0, 20, [50, 73, 49, 20], 'الطباعة: Mediatek Helio G99 (6 nm) — 4GB RAM — Storage 64GB — HSPA, LTE — ضمان سنة — Samsung'),
 # ص١٨ — ٤ صف (أوبو)
 (18, 1, 'أوبو رينو 16 إف أبيض', 'اوبو رينو / OPPO RENO16F WHITE — OPPO', '', 1,
  37999.0, 42999.0, 11, [1, 3, 49, 45], 'الطباعة: Mediatek Dimensity 7300 Energy (4 nm) — 12GB RAM — Storage 256GB — HSPA, LTE, 5G — ضمان سنة — OPPO'),
 (18, 2, 'أوبو رينو 15 إف 5G', 'اوبو رينو / RENO 15F 5G — OPPO', '', 1,
  31999.0, 42999.0, 25, [50, 3, 49, 45], 'الطباعة: Qualcomm SM6450 Snapdragon 6 Gen 1 (4 nm) — 8GB RAM — Storage 256GB — HSPA, LTE, 5G — ضمان سنة — OPPO'),
 (18, 3, 'أوبو A7 برو', 'اوبو / OPPO A7 PRO — OPPO', '', 1,
  24999.0, 33999.0, 26, [1, 49, 49, 44], 'الطباعة: Mediatek Dimensity 6360 Max (6 nm) — 6GB RAM — Storage 128GB — HSPA, LTE, 5G — ضمان سنة — OPPO'),
 (18, 4, 'أوبو A6X', 'اوبو / OPPO A6X — OPPO', '', 1,
  11999.0, 13999.0, 14, [50, 49, 49, 44], 'الطباعة: Qualcomm Snapdragon 685 (6 nm) — 4GB RAM — Storage 128GB — HSPA, LTE — ضمان سنة — OPPO'),
 # ص١٩ — ٤ صف (شاومي/ريدمي)
 (19, 1, 'شاومي ريدمي POCO C95 برو', 'شاومي ريدمي / POCO C95 PRO — XIAOMI', '', 1,
  14499.0, 18999.0, 23, [1, 3, 49, 44], 'الطباعة: Mediatek Helio G81 Ultra (12 nm) — 8GB RAM — Storage 256GB — HSPA, LTE — ضمان سنة — وهيدية Power Bank 10000 Xiaomi مجانًا مع الجهاز'),
 (19, 2, 'شاومي ريدمي ١٧', 'شاومي ريدمي ١٧ / REDMI 17 — XIAOMI', '', 1,
  13499.0, 18499.0, 27, [50, 3, 49, 44], 'الطباعة: Mediatek Helio G91 Ultra (12 nm) — 6GB RAM — Storage 256GB — HSPA, LTE — ضمان سنة — Xiaomi'),
 (19, 3, 'شاومي ريدمي A7 برو', 'شاومي ريدمي / XIAOMI REDMI A7 PRO — XIAOMI', '', 1,
  9199.0, 12999.0, 29, [1, 49, 49, 44], 'الطباعة: Octa-core 2x1.8 GHz Cortex-A75 & 6x1.6 GHz Cortex-A55 — 4GB RAM — Storage 128GB — HSPA, LTE — ضمان سنة — Xiaomi'),
 (19, 4, 'شاومي ريدمي A7', 'شاومي ريدمي / XIAOMI REDMI A7 — XIAOMI', '', 1,
  7699.0, 10999.0, 30, [50, 49, 49, 44], 'الطباعة: Octa-core 2x1.8 GHz Cortex-A75 & 6x1.6 GHz Cortex-A55 — 3GB RAM — Storage 64GB — HSPA, LTE — ضمان سنة — Xiaomi'),
 # ص٢٠ — ٦ صف (فيفو)
 (20, 1, 'فيفو Y500', 'فيفو / VIVO Y500 — vivo', '', 1,
  19990.0, 26999.0, 25, [1, 3, 34, 45], 'الطباعة: Octa-core 2x2.2 GHz Cortex-A76 & 6x2.0 GHz Cortex-A55 — 6GB RAM — Storage 256GB — HSPA, LTE — ضمان سنة — وفيه سعر خاص لعملاء تنجيد ١٧٤٩٩ مش عرض الكارت'),
 (20, 2, 'فيفو Y500 8GB+256GB أزرق', 'فيفو / VIVO Y500 8GB+256GB BLUE — vivo', '', 1,
  21990.0, None, None, [35, 22, 15, 7], 'الطباعة: متوفر أيضًا VIVO Y500 8GB+256GB BLUE بـ 21990'),
 (20, 3, 'فيفو Y215G', 'فيفو / VIVO Y215G — vivo', '', 1,
  13999.0, 19499.0, 28, [50, 3, 49, 20], 'الطباعة: Mediatek Dimensity 6300 (6 nm) — 8GB RAM — Storage 128GB — HSPA, LTE, 5G — ضمان سنة — وفيه سعر خاص لعملاء تنجيد ١٢٦٦٦ مش عرض الكارت'),
 (20, 4, 'فيفو Y31D', 'فيفو / VIVO Y31D — vivo', '', 1,
  16999.0, 21990.0, 22, [50, 26, 49, 22], 'الطباعة: Qualcomm Snapdragon 6s 4G Gen 2 — 6GB RAM — Storage 256GB — HSPA, LTE — ضمان سنة — وفيه سعر خاص لعملاء تنجيد ١٥٤٩٩ مش عرض الكارت'),
 (20, 5, 'فيفو Y05', 'فيفو / VIVO Y05 — vivo', '', 1,
  10999.0, 13999.0, 21, [1, 49, 49, 44], 'الطباعة: Unisoc T7225 — 4GB RAM — Storage 128GB — HSPA, LTE — ضمان سنة — وفيه سعر خاص لعملاء تنجيد ٩٦٩٩ مش عرض الكارت'),
 (20, 6, 'فيفو Y05E', 'فيفو / VIVO Y05E — vivo', '', 1,
  8599.0, 10999.0, 21, [50, 49, 49, 44], 'الطباعة: Unisoc T7225 — 4GB RAM — Storage 64GB — HSPA, LTE — ضمان سنة — وفيه سعر خاص لعملاء تنجيد ٧٧٧٧ مش عرض الكارت'),
 # ص٢١ — ٩ صف (هونر — منهم ٢ متوفر أيضًا)
 (21, 1, 'هونر X9E برو', 'هونر / HONOR X9E PRO — HONOR', '', 1,
  29299.0, 39999.0, 26, [1, 3, 60, 27], 'الطباعة: Qualcomm SM6850 Snapdragon 6 Gen 5 (4 nm) — 8GB RAM — Storage 256GB — HSPA, LTE, 5G — ضمان سنة — ومعاه هدية مجانية'),
 (21, 2, 'هونر X7E', 'هونر / HONOR X7E — HONOR', '', 1,
  12999.0, 18500.0, 29, [1, 38, 49, 11], 'الطباعة: Mediatek Helio G81 Ultra (12 nm) — 6GB RAM — Storage 128GB — HSPA, LTE — ضمان سنة — HONOR'),
 (21, 3, 'هونر X7E 256 جيجا', 'هونر / HONOR X7E 256GB — HONOR', '', 1,
  15199.0, None, None, [15, 31, 11, 7], 'الطباعة: متوفر أيضًا HONOR X7E 256GB بـ 15199'),
 (21, 4, 'هونر X6E', 'هونر / HONOR X6E — HONOR', '', 1,
  11799.0, 16599.0, 28, [50, 31, 49, 18], 'الطباعة: Mediatek Helio G81 Ultra (12 nm) — 4GB RAM — Storage 128GB — HSPA, LTE — ضمان سنة — HONOR'),
 (21, 5, 'هونر بلاي 20A', 'هونر / HONOR PLAY20A — HONOR', '', 1,
  7999.0, 11299.0, 29, [1, 57, 49, 12], 'الطباعة: Mediatek Helio G81 Ultra (12 nm) — 4GB RAM — Storage 64GB — HSPA, LTE — ضمان سنة — HONOR'),
 (21, 6, 'هونر بلاي 20A 128 جيجا', 'هونر / HONOR PLAY20A 128GB — HONOR', '', 1,
  8999.0, None, None, [15, 50, 11, 7], 'الطباعة: متوفر أيضًا HONOR PLAY20A 128GB بـ 8999'),
 (21, 7, 'هونر شويس 17 ميني', 'هونر / Honor Choice 17 Mini — HONOR', '', 1,
  4349.0, 5999.0, 27, [50, 49, 49, 20], 'الطباعة: Helio P22 — 3GB RAM — Storage 32GB — 4G — ضمان سنة — HONOR'),
 (21, 8, 'هونر CHOICE F201', 'هونر / HONOR CHOICE F201 — HONOR', '', 1,
  1989.0, 2799.0, 28, [1, 73, 49, 20], 'الطباعة: Feature Phone — Dual-SIM keypad — 64mb+128mb — 4G — ضمان سنة — HONOR'),
 (21, 9, 'هونر CHOICE F101', 'هونر / HONOR CHOICE F101 — HONOR', '', 1,
  799.0, 1099.0, 27, [50, 73, 49, 20], 'الطباعة: Feature Phone — Dual SIM (Dual Standby) — 2G — 10 Days Battery Life — ضمان سنة — HONOR'),
 # ص٢٢ — ٩ صف (إنفينكس/تكنو/هواوي/ريفرسونج — منهم ١ متوفر أيضًا)
 (22, 1, 'انفينكس نوت ٦٠ برو', 'انفينكس نوت / INFINIX NOTE 60 PRO — INFINIX', '', 1,
  27499.0, 39499.0, 30, [1, 3, 49, 27], 'الطباعة: Qualcomm SM7635-AC Snapdragon 7s Gen 4 (4 nm) — 12GB RAM — Storage 256GB — HSPA, LTE, 5G — ضمان سنتين — ومعاه هدية مجانية'),
 (22, 2, 'اتل A200 بلس', 'اتل / ITEL A200 PLUS — itel', '', 1,
  7899.0, 10499.0, 24, [50, 3, 49, 27], 'الطباعة: Unisoc T7250 — 3GB RAM — Storage 128GB — 4G — ضمان سنة — ومعاه هدية مجانية — Only at Carrefour'),
 (22, 3, 'انفينكس نوت إيدج', 'انفينكس نوت / INFINIX NOTE EDGE — INFINIX', '', 1,
  15899.0, 23999.0, 33, [1, 31, 49, 18], 'الطباعة: Mediatek Dimensity 7100 (6 nm) — 8GB RAM — Storage 256GB — HSPA, LTE, 5G — ضمان سنتين — ومعاه هدية مجانية'),
 (22, 4, 'تكنو كامون ٥٠ الترا', 'تكنو كامون / TECNO CAMON 50 ULTRA — TECNO', '', 1,
  25699.0, 32999.0, 22, [50, 31, 49, 18], 'الطباعة: Octa-core 2x2.0 GHz Cortex-A76 & 6x1.8 GHz Cortex-A55 — 12GB RAM — Storage 256GB — HSPA, LTE, 5G — ضمان سنة — ومعاه هدية مجانية'),
 (22, 5, 'انفينكس هوت ٧٠', 'انفينكس هوت / INFINIX HOT70 — INFINIX', '', 1,
  13999.0, 18999.0, 26, [1, 49, 49, 20], 'الطباعة: Mediatek Helio G81 Ultimate (6 nm) — 8GB RAM — Storage 256GB — 4G — ضمان سنتين — ومعاه هدية مجانية'),
 (22, 6, 'هواوي نوفا Y74', 'هواوي نوفا / HUAWEI NOVA Y74 — HUAWEI', '', 1,
  11299.0, 15999.0, 29, [50, 49, 49, 20], 'الطباعة: 2x2.0 GHz & 6x1.8 GHz Cortex-A55 — 8GB RAM — Storage 256GB — HSPA, LTE — ضمان سنة — HUAWEI'),
 (22, 7, 'انفينكس سمارت ٢٠', 'انفينكس سمارت / INFINIX SMART 20 — INFINIX', '', 1,
  9199.0, 12999.0, 29, [1, 80, 49, 13], 'الطباعة: Mediatek Helio G81 Ultimate (12 nm) — 4GB RAM — Storage 128GB — 4G — ضمان سنتين — INFINIX'),
 (22, 8, 'انفينكس سمارت 20C', 'انفينكس سمارت / Infinix Smart 20C 4G — INFINIX', '', 1,
  8888.0, None, None, [15, 73, 11, 7], 'الطباعة: متوفر أيضًا Infinix Smart 20C 4G بـ 8888'),
 (22, 9, 'ريفرسونج ستار 318', 'ريفرسونج / RIVERSONG Phone Star 318 — RIVERSONG', '', 1,
  549.0, 1099.0, 50, [50, 73, 49, 20], 'الطباعة: Feature Phone — Dual SIM — ضمان سنة — RIVERSONG'),
 # ص٢٣ — ٧ صف (ساعات سمارت)
 (23, 1, 'كاردو ساعة سمارت U كلاسيك أوربت', 'كاردو ساعة سمارت / CARDOO WATCH U CLASSIC ORBIT — CARDOO', '', 1,
  4749.0, 6199.0, 23, [1, 3, 49, 27], 'الطباعة: 1.6" AMOLED — Bluetooth — 100+ sports modes — 260 mAh battery — ضمان سنتين — CARDOO — وفيه سعر خاص لعملاء تنجيد ٤٥٢٩ مش عرض الكارت'),
 (23, 2, 'كاردو ساعة سمارت U سبورت أبيكس', 'كاردو ساعة سمارت / CARDOO WATCH U SPORT APEX — CARDOO', '', 1,
  4749.0, 6199.0, 23, [50, 3, 49, 27], 'الطباعة: 2.01-inch AMOLED — Bluetooth 5.3 — 300 mAh polymer — 100+ sports modes — ضمان سنتين — CARDOO — وفيه سعر خاص لعملاء تنجيد ٤٥٢٩ مش عرض الكارت'),
 (23, 3, 'كاردو ساعة سمارت X2 أبيكس', 'كاردو ساعة سمارت / CARDOO WATCH X2 APEX — CARDOO', '', 1,
  3499.0, 4299.0, 18, [1, 31, 49, 18], 'الطباعة: 2.01" curved AMOLED — Bluetooth 5.3 — HD calling — AI Chatting, AI Watch — 7 days typical battery life — ضمان سنتين — CARDOO'),
 (23, 4, 'كاردو ساعة سمارت X2 أوربت', 'كاردو ساعة سمارت / CARDOO WATCH X2 ORBIT — CARDOO', '', 1,
  3499.0, 4299.0, 18, [50, 31, 49, 18], 'الطباعة: 1.6-inch AMOLED — Bluetooth 5.3 — HD calling — AI Chatting, AI Watch — 100+ sports modes — ضمان سنتين — CARDOO'),
 (23, 5, 'بيت كوينز ساعة سمارت كور ٥', 'بيت كوينز ساعة سمارت / BITKOINZ SMART WATCH Core 5 — BITKOINZ', '', 1,
  3299.0, 5999.0, 45, [1, 49, 49, 22], 'الطباعة: 1.43" AMOLED Display — 14 ATM Water resistance — Activity & Health — 350 mAh — ضمان سنة — BITKOINZ — فقط في كارفور'),
 (23, 6, 'بيت كوينز ساعة سمارت فيوتشر AI', 'بيت كوينز ساعة سمارت / BITKOINZ SMART WATCH Future AI — BITKOINZ', '', 1,
  2999.0, 5499.0, 45, [50, 49, 49, 22], 'الطباعة: 1.43" AMOLED Display — AI Powered by ChatGPT — 24/7 Activity & Health — 200 mAh — ضمان سنة — BITKOINZ'),
 (23, 7, 'سمارت جيت ساعة + سماعة ايربودز برو S1L بينك', 'سمارت جيت ساعة + سماعة ايربودز / S-G TWS PURE PRO+WATCH S1L PINK — S-G', '', 1,
  2888.0, 4999.0, 42, [50, 73, 49, 20], 'الطباعة: باقة ساعة + سماعة — 1.32-inch AMOLED display — Bluetooth — 250 mAh battery — up to 15 days standby — ضمان سنة'),
 # ص٢٤ — ٤ صف
 (24, 1, 'ريفرسونج ساعة سمارت Watch 9 MAX', 'ريفرسونج ساعة سمارت / RIVERSONG SMARTWATCH 9 MAX SG — RIVERSONG', '', 1,
  2199.0, 4199.0, 47, [1, 3, 49, 45], 'الطباعة: 1.43" AMOLED display — Bluetooth 5.3 — 300 mAh — roughly 7-10 days — ضمان سنة — RIVERSONG'),
 (24, 2, 'بيت كوينز ساعة سمارت + ايربودز أبيض', 'بيت كوينز ساعة + ايربودز / BITKOINZ SMART WATCH + TWS WHITE — BITKOINZ', '', 1,
  1399.0, 2999.0, 53, [50, 3, 49, 45], 'الطباعة: 2.01" Aluminium Alloy — 100+ Sport Modes — 250 mAh — ضمان سنة — BITKOINZ — فقط في كارفور'),
 (24, 3, 'انفينكس ساعة سمارت XW4', 'انفينكس ساعة سمارت / INFINIX SMART WATCH XW4 — INFINIX', '', 1,
  1249.0, 2099.0, 40, [1, 49, 49, 44], 'الطباعة: 1.39-2.01" display — Bluetooth 5.3 calling — 300 mAh battery — 100+ sports modes — ضمان سنة — INFINIX'),
 (24, 4, 'ريفرسونج ساعة سمارت', 'ريفرسونج ساعة سمارت / RIVERSONG WATCH RIVERSONG — RIVERSONG', '', 1,
  1599.0, 2999.0, 46, [50, 49, 49, 44], 'الطباعة: 1.43" AMOLED — AI Voice ASS — Up to 7 days — ضمان سنة — RIVERSONG'),
]


def row(page, idx, name, printed, size, pack, price, old, badge, box, note):
    return {
        'store': 'كارفور', 'name': name, 'price': price, 'oldPrice': old,
        'startDate': START, 'endDate': END, 'dateText': DATETEXT, 'endType': 'date',
        'category': CAT, 'image': '', 'size': size, 'alsoAt': [],
        'srcPage': '%s/p%02d' % (DIR, page), 'flyerFile': '%s/p%02d.jpg' % (DIR, page),
        'srcBox': box, 'pageNo': page, 'srcWeb': WEB,
        'id': 'carrefour-aae-p%02d-%02d' % (page, idx), 'flyer': FLYER,
        'namePrinted': printed, 'printedDiscount': badge, 'printedSavings': None,
        'sizeNote': note, 'packCount': pack,
        'sizeValue': None, 'sizeUnit': None, 'unitBasis': None, 'unitType': None,
        'unitPrice': None,
        'discountCalc': (round((old - price) / old * 100, 1) if old else None),
    }


def rows():
    return [row(*p) for p in P]


if __name__ == '__main__':
    new = rows()
    if '--apply' in sys.argv:
        data = json.load(open('offers.json', encoding='utf-8'))
        offers = data['offers'] if isinstance(data, dict) else data
        have = {str(r.get('id', '')) for r in offers}
        fresh = [r for r in new if r['id'] not in have]
        print('skipped', len(new) - len(fresh), 'already present')
        offers.extend(fresh)
        if isinstance(data, dict):
            data['offers'] = offers
            payload = data
        else:
            payload = offers
        open('offers.json', 'w', encoding='utf-8').write(json.dumps(payload, ensure_ascii=False, separators=(',', ':')))
        print('appended', len(fresh), 'total', len(offers))
    else:
        for r in new:
            print(r['id'], r['name'], r['price'], '/', r['oldPrice'], '| disc', r['discountCalc'], '| badge', r['printedDiscount'])
