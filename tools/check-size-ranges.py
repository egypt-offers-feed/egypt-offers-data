#!/usr/bin/env python3
"""Printed size on a card: one size, a two-number range, or several sizes.

Owner's rule, 15 December 2026:
  size        keeps the printed size as text, e.g. "48 - 80 جم"
  sizeValue   = the smallest number in a two-number range (times the pack
                count when the card says "x 3")
  unitPrice   = price / smallest quantity, but ONLY when the spread is small:
                  spread = (largest - smallest) / smallest
                  spread > 10%   -> unitPrice, unitBasis, pricePer100g are null
                  spread <= 10%  -> unitPrice on the smallest quantity

Three cases, and the checker must tell them apart:
  1 number    -> nothing to check (a single printed size)
  2 numbers   -> the range rule above; a missing or wrong sizeValue, or a unit
                 price on a wide spread, is an ERROR
  3+ numbers  -> the offer covers several pack sizes ("40 - 90 - 100 جم"), so
                 there is no single size: sizeValue and unitPrice must be null.
                 This is NOT a range and NOT an error.

ERROR  = any row that breaks its case. There is no warning level: a permanent
         warning gets ignored, so a row that prints a size must carry the right
         sizeValue and unit price, or the build fails.

Exit 1 on ERROR only.

Usage: python3 tools/check-size-ranges.py [offers.json]
"""
import json, re, sys

AR = '٠١٢٣٤٥٦٧٨٩'
UNIT = r'(?:جم|جرام|كجم|كيلو|كيلوجرام|مل|لتر|قطعة|قطعه)'
SEP = r'(?:-|–|—|الى|إلى|حتى)'
NUM = r'\d+(?:\.\d+)?'
# a chain of numbers joined by a dash, immediately followed by a unit
CHAIN = re.compile(r'((?:' + NUM + r')(?:\s*' + SEP + r'\s*' + NUM + r')+)\s*' + UNIT)


def norm(s):
    for i, ch in enumerate(AR):
        s = s.replace(ch, str(i))
    s = s.replace('٫', '.')
    # a comma between two digits is the decimal separator on these flyers
    # («١,٩٥ لتر» = 1.95 l), not a thousands separator
    s = re.sub(r'(?<=\d),(?=\d)', '.', s)
    return s.replace(',', '')


# Owner's rule, 16 December 2026: a NON-FOOD product sized 50 g or 50 ml or
# less carries no unit price. Nobody compares a 10 ml concealer by the litre,
# and the number reads as a mistake to the customer. Food keeps its unit price
# even at 40-50 g, because the per-kg number is the comparison the site exists
# for. A category token list is used instead of one exact string because the
# data carries variants: العناية الشخصية / عناية شخصية, منظفات المنزل / منظفات,
# منزل وأجهزة / أجهزة منزلية / أدوات منزلية.
NONFOOD_TOKENS = ('عناية', 'منظف', 'منزل', 'أجهزة', 'أدوات', 'مناديل', 'ملابس',
                  'مفروشات', 'إلكترونيات', 'كريسماس', 'عطور', 'تجميل')


def is_nonfood(category):
    cat = str(category or '')
    return any(tok in cat for tok in NONFOOD_TOKENS)


def main(path='offers.json'):
    data = json.load(open(path))
    rows = data['offers'] if isinstance(data, dict) else data
    errors = []
    multi = []
    for r in rows:
        name, size = norm(str(r.get('name') or '')), norm(str(r.get('size') or ''))
        m = CHAIN.search(name) or CHAIN.search(size)
        if not m:
            continue
        nums = [float(x) for x in re.findall(NUM, m.group(1))]
        if len(nums) < 2:
            continue
        sv, up = r.get('sizeValue'), r.get('unitPrice')
        if len(nums) > 2:
            # several pack sizes on one card: no single size, so no unit price
            multi.append(r['id'])
            if sv is not None:
                errors.append((r['id'], 'several sizes %s but sizeValue is %g'
                               % ('-'.join('%g' % x for x in nums), sv)))
            if up is not None:
                errors.append((r['id'], 'several sizes %s but unitPrice is %s'
                               % ('-'.join('%g' % x for x in nums), up)))
            continue
        lo, hi = nums[0], nums[1]
        if lo >= hi or lo == 0:
            continue
        spread = (hi - lo) / lo * 100
        if sv is None:
            errors.append((r['id'], 'range %g-%g with no sizeValue' % (lo, hi)))
            continue
        mult = max(1.0, round(float(sv) / lo))
        if abs(float(sv) - hi) < 0.01 and abs(float(sv) - lo) > 0.01:
            errors.append((r['id'], 'sizeValue is the largest number (%g) of %g-%g' % (sv, lo, hi)))
        elif abs(float(sv) - lo * mult) > 0.01:
            errors.append((r['id'], 'sizeValue %g is neither end of %g-%g' % (sv, lo, hi)))
        if spread > 10 and up is not None:
            errors.append((r['id'], 'unitPrice %s set although the spread is %.1f%%' % (up, spread)))
        if spread <= 10 and up is None:
            errors.append((r['id'], 'unitPrice missing although the spread is %.1f%%' % spread))
    # Owner's rule, 16 Dec 2026: when the name prints a pack split ("5+1",
    # "8+1", "2+1") and the size divides exactly by that split, the pack count
    # is printed on the card and must be filled. An empty packCount here is how
    # a row publishes with no quantity the customer can compare.
    split = re.compile(r'(\d+)\s*\+\s*(\d+)')
    for r in rows:
        if r.get('packCount') or r.get('unitPrice') is None:
            continue
        m = split.search(norm(str(r.get('name') or '')))
        sv = r.get('sizeValue')
        if not m or not sv:
            continue
        tot = int(m.group(1)) + int(m.group(2))
        if tot and abs(float(sv) / tot - round(float(sv) / tot)) < 1e-9:
            errors.append((r['id'], 'name prints %s and sizeValue %g divides by it, but packCount is empty'
                           % (m.group(0), sv)))
    small_pc = 0
    for r in rows:
        if not is_nonfood(r.get('category')):
            continue
        sv, su, up = r.get('sizeValue'), r.get('sizeUnit'), r.get('unitPrice')
        ub = str(r.get('unitBasis') or '').strip()
        if not sv or su not in ('g', 'ml') or float(sv) > 50:
            continue
        # The site recomputes a per-unit figure from sizeValue whenever unitBasis is
        # present (site/js/model.js canShowUnit), so an empty unitPrice with a basis is
        # just as wrong as a written one: it is the same absurd number, computed later.
        if up is not None:
            errors.append((r['id'], 'non-food %s at %g %s carries a unit price %s'
                           % (r.get('category'), sv, su, up)))
        elif ub:
            errors.append((r['id'], 'non-food %s at %g %s carries unitBasis %r with no unit price - '
                           'the site would recompute one' % (r.get('category'), sv, su, ub)))
        else:
            small_pc += 1
    errors.extend(extra_checks(rows))
    for e in errors:
        print('ERROR', e)
    print('%d rows, %d errors, %d rows print several sizes (no single size), %d non-food rows at 50 g/ml or less correctly without a unit price'
          % (len(rows), len(errors), len(multi), small_pc))
    return 1 if errors else 0


# ---------------------------------------------------------------------------
# فحصان أضافهما main بعد بلوكر النشر (٢٥ ديسمبر ٢٠٢٦، الصف seoudi-5df2401317):
#   1) `sizeUnit` لازم يطابق وحدة المقاس المطبوع: «١٥ مل» مع sizeUnit 'g' كان
#      بيعدّي من غير ما حد يشوفه.
#   2) سعر الوحدة المشتق لازم يبقى في نطاق معقول: ١٦٬١٩٦ ج/لتر على كريم عين
#      ١٥ مل هو رقم مستحيل، ومعناه إن الحقول متناقضة مش إن السعر غالي.
# ---------------------------------------------------------------------------
UNIT_TOKEN = re.compile(r'(\d+(?:[.,]\d+)?)\s*(مل|ملى|مللي|ml|لتر|l|كجم|كيلو|kg|جم|جرام|g)(?![\u0621-\u064a])', re.I)
TOKEN_FAMILY = {'مل': 'volume', 'ملى': 'volume', 'مللي': 'volume', 'ml': 'volume',
                'لتر': 'volume', 'l': 'volume',
                'كجم': 'mass', 'كيلو': 'mass', 'kg': 'mass',
                'جم': 'mass', 'جرام': 'mass', 'g': 'mass'}
UNIT_FAMILY = {'ml': 'volume', 'l': 'volume', 'g': 'mass', 'kg': 'mass'}
UNIT_CAP = {'food': 8000.0, 'other': 8000.0, 'nonfood': 10000.0}


def printed_family(size_text):
    """عائلة الوحدة المطبوعة، من رقم متبوع بوحدة بس.

    الرقم شرط: «٢٠ فلتر» عدد فلاتر مش ٢٠ لتر، و«كامل» مش «مل».
    مقاس مخلوط (كيلو + لتر) مالوش عائلة واحدة -> None.
    """
    t = norm(str(size_text or ''))
    fams = {TOKEN_FAMILY[tok.lower()] for _, tok in UNIT_TOKEN.findall(t)}
    return fams.pop() if len(fams) == 1 else None


def extra_checks(rows):
    out = []
    for r in rows:
        fam = printed_family(r.get('size'))
        su = r.get('sizeUnit')
        # sizeUnit 'pcs' يعني البيع بالقطعة، والمقاس المطبوع (١٥٠ مللي) مواصفة للطبق
        # نفسه مش كمية معروضة — مش تعارض.
        if fam and su in UNIT_FAMILY and UNIT_FAMILY[su] != fam:
            out.append((r['id'], 'sizeUnit %r but the printed size %r is %s - the site would show the wrong unit'
                        % (su, r.get('size'), fam)))
        up = r.get('unitPrice')
        ub = str(r.get('unitBasis') or '').strip()
        if up is not None and ub in ('كجم', 'لتر'):
            kind = 'nonfood' if is_nonfood(r.get('category')) else 'other'
            if float(up) > UNIT_CAP[kind]:
                out.append((r['id'], 'unitPrice %s per %s is out of range - the fields disagree with the price'
                            % (up, ub)))
    return out


if __name__ == '__main__':
    sys.exit(main(*sys.argv[1:2]))


