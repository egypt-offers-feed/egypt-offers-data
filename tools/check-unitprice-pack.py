#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""فحص: صف `size` فيه «× N» و`unitPrice` مش محسوب على عدد الباكت.

القاعدة (main، ٢٣ ديسمبر ٢١:٤٧): لو المقاس المطبوع هو مقاس الوحدة الواحدة، سعر
الوحدة = السعر ÷ (مقاس الوحدة × عدد الباكت). الرقم المخزّن على مقاس الوحدة بس
بيطلع × N على الموقع.

`sizeValue` مش على عُرف واحد في الداتا: في صفوف هو مقاس الوحدة (١٠٥ جم × ٦ → 105)
وفي صفوف تانية هو الإجمالي (١٢٠ جم × ٤ قطع → 480). الفحص بيفرّق بينهم:
لو sizeValue = المقاس المطبوع × عدد الباكت يبقى إجمالي والمخزّن سليم → يتخطى.

يشتغل على offers.json في الريبو الحالي. يخرج بكود ١ لو فيه مخالفة.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AR = str.maketrans('٠١٢٣٤٥٦٧٨٩', '0123456789')
TOK = re.compile(r'([0-9٠-٩]+(?:[.,][0-9٠-٩]+)?)\s*'
                 r'(كجم|كيلو جرام|كيلو|جم|جرام|مللي|مل|لتر|قطعة|قطع|ظرف|رول|كوب|منديل|حفاضة|ق)')
MUL = re.compile(r'×\s*([0-9٠-٩]+)')
TOL = 0.06


def cls(u):
    if u in ('كجم', 'كيلو', 'كيلو جرام'): return 'g', 1000.0
    if u in ('جم', 'جرام'): return 'g', 1.0
    if u == 'لتر': return 'ml', 1000.0
    if u in ('مل', 'مللي'): return 'ml', 1.0
    return 'pcs', 1.0


def toks(text, want):
    s = (text or '').translate(AR).replace(',', '.')
    out = []
    for m in TOK.finditer(s):
        try:
            v = float(m.group(1))
        except ValueError:
            continue
        c, f = cls(m.group(2))
        if c == want:
            out.append(v * f)
    return out


def main():
    p = os.path.join(HERE, 'offers.json')
    d = json.load(open(p, encoding='utf-8'))
    bad, unsure, checked = [], [], 0
    for r in d:
        size = r.get('size') or ''
        m = MUL.search(size)
        up, sv, pc, u = r.get('unitPrice'), r.get('sizeValue'), r.get('packCount'), r.get('sizeUnit')
        if not m or not up or not sv or not pc or pc <= 1 or not u:
            continue
        if '+' in size or 'هدية' in size or '=' in size or sv == pc:
            continue
        checked += 1
        exp = r['price'] * 1000.0 / (sv * pc) if u in ('g', 'ml') else r['price'] / (sv * pc)
        if abs(exp - up) <= TOL:
            continue                                  # الحساب مظبوط
        vals = toks(size, u)
        if any(abs(v * pc - sv) <= max(0.51, sv * 0.01) for v in vals):
            continue                                  # sizeValue إجمالي (الوحدة × الباكت)، المخزّن سليم
        if any(abs(v - sv) <= max(0.51, sv * 0.01) for v in vals):
            bad.append((r['id'], size, r['price'], pc, up, round(exp, 2)))
        else:
            unsure.append(r['id'])
    print('%d rows with "× N" checked, %d unitPrice ignoring packCount, %d unclear'
          % (checked, len(bad), len(unsure)))
    for b in bad:
        print('  %-30s %-22s price=%-8s pack=%-3s stored=%-9s expected=%s' % b)
    if unsure:
        print('  unclear (first %d of %d): ' % (min(15, len(unsure)), len(unsure)) + ', '.join(unsure[:15]))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
