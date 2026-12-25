#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""تطبيع `srcPage` — المصدر الوحيد لتحويل صف إلى مفتاح إصدار.

`srcPage` بييجي في الداتا بشكلين (main، ٢٥ ديسمبر ٢٠٢٦):
    magazines/<store>/<slug>/pNN      ← الأغلبية
    <store>/<slug>/pNN                ← صفوف قديمة/سكربتات بتكتب SLUG من غير البادئة

أي عدّ أو ربط بالفهرس لازم يمرّ من هنا الأول، وإلا الإصدار اللي صفوفه بالشكل الأول
بيطلع «صفر صفوف». الغلط ده حصل فعلاً في جرد ٢٥ ديسمبر وطلّع ٧٦ مفتاح فاضي بدل ٢٨.
"""
PREFIX = 'magazines/'


def norm_src_page(sp):
    """`magazines/store/slug/pNN` و`store/slug/pNN` → `store/slug/pNN`."""
    s = (sp or '').strip()
    while s.startswith(PREFIX):
        s = s[len(PREFIX):]
    return s


def edition_key(sp):
    """مفتاح الإصدار زي مفاتيح `magazines/index.json`: `<store>/<slug>` أو ''."""
    parts = norm_src_page(sp).split('/')
    return parts[0] + '/' + parts[1] if len(parts) >= 2 else ''


def page_no(sp):
    """رقم الصفحة من آخر جزء (`pNN`) أو None."""
    tail = norm_src_page(sp).split('/')[-1]
    digits = ''.join(ch for ch in tail if ch.isdigit())
    return int(digits) if digits else None
