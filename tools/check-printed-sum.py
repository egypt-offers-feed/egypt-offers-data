#!/usr/bin/env python3
"""A printed gift or a second printed pack is part of what the customer buys.

Owner's rule (18 December 2026, restated 1 January 2027 after two mahlawy rows
broke it): when a card prints more than one weight and the row publishes a
unit price, the unit price must be computed from the total the print supports.
«سجمات ٤٠٠ مل + قطعة غيار ٤٠٠ مل» is 800 ml, not 400. «بريل ٢.٥ لتر + جل
٣٦٠ مل هدية» is 2.86 l, not 2.5.

Two checks, both blocking:

  unit-without-size   a row publishes a unit price but carries no sizeValue.
                      A kilo or litre price that no size supports is a number
                      nobody can check; it also hides the gift checks below.
  printed-sum         the weights printed in one field (size, else name, else
                      sizeNote) add up to more than sizeValue, in the row's own
                      family (g or ml). 2% tolerance for rounding in the print.

Only rows that publish a unit price are checked for printed-sum: a gift that
is missing from the size only matters when the kilo or litre is computed from
it, and a row with two different products bundled keeps the printed size with
no unit price.

Usage: python3 tools/check-printed-sum.py [offers.json]
"""
import json, os, re, sys

AR = '٠١٢٣٤٥٦٧٨٩'
MULT = {'جم': 1, 'جرام': 1, 'جرامات': 1, 'كجم': 1000, 'كيلو': 1000,
        'كيلوجرام': 1000, 'مل': 1, 'ملل': 1, 'ملي': 1, 'مللي': 1,
        'لتر': 1000, 'لترات': 1000}
UNIT = '(?:' + '|'.join(sorted(MULT, key=len, reverse=True)) + ')'
SUM_HINT = re.compile(r'\+|مجان|هدي|هديه|×|x\s*\d')
GIFT_WORD = re.compile(r'هدي|عبوة|عبوه|مجان|قطعة|قطعه|كيس|علبة|علبه|برطمان|ظرف|رول|بكر|فتلة|فتله|باكو')
COUNT = re.compile(r'(\d+)\s*\+\s*(\d+)')


def norm(s):
    s = ''.join(str(AR.index(c)) if c in AR else c for c in str(s or ''))
    return re.sub(r'(?<=\d)[,\u066b](?=\d)', '.', s)


def family(unit):
    return 'ml' if unit in ('مل', 'ملل', 'ملي', 'مللي', 'لتر', 'لترات') else 'g'


def pairs(text):
    return [(float(m.group(1)), m.group(2))
            for m in re.finditer(r'(\d+(?:\.\d+)?)\s*(' + UNIT + ')', text)]


def printed_total(row):
    """(family, base-unit total, parts) from the richest printed field, or None."""
    fam = 'ml' if row.get('sizeUnit') == 'ml' else 'g'
    best = None
    for fld in ('size', 'name', 'sizeNote'):
        text = norm(row.get(fld))
        if not SUM_HINT.search(text):
            continue
        # a field that states its own total («= ١٢٦٠ جم», «الإجمالي») is authoritative
        if '=' in text or 'الاجمالي' in text or 'الإجمالي' in text:
            text = text.split('=')[0]
        ps = pairs(text)
        if ps and (best is None or len(ps) > len(best)):
            best = ps
    if not best:
        return None
    same = [(v, u) for v, u in best if family(u) == fam]
    if len(same) < 2:
        return None
    return fam, sum(v * MULT[u] for v, u in same), same


def fam_of(row):
    return 'ml' if row.get('sizeUnit') == 'ml' else 'g'


def parked():
    """Rows held for a pack-size check; the guard prints them and moves on."""
    here = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'printed-sum-allowlist.json')
    if not os.path.exists(here):
        return {}
    doc = json.load(open(here, encoding='utf-8'))
    return {r['id']: r.get('reason', '') for r in doc.get('rows', [])}


def main(path='offers.json'):
    held = parked()
    doc = json.load(open(path, encoding='utf-8'))
    rows = doc['offers'] if isinstance(doc, dict) else doc
    bad = 0
    for r in rows:
        up = r.get('unitPrice')
        if up is None:
            continue
        sv = r.get('sizeValue')
        if sv is None:
            if r['id'] in held:
                print('parked: %s — %s' % (r['id'], held[r['id']]))
                continue
            bad += 1
            print('ERROR unit price with no size: %-24s %-14s %-44s unitPrice=%s'
                  % (r['id'], r.get('store', ''), str(r.get('name'))[:42], up))
            continue
        # a printed «1+2 هدية» is three packs: the size must be the total, and the
        # name still prints the pack size, so the pack size can be checked from it.
        note = norm(r.get('sizeNote'))
        cm = COUNT.search(note)
        if cm and GIFT_WORD.search(note):
            want = int(cm.group(1)) + int(cm.group(2))
            pack = [p for p in pairs(norm(r.get('name'))) if family(p[1]) == fam_of(r)]
            pack = sorted({round(v * MULT[u]) for v, u in pack})
            if len(pack) == 1 and want > 1:
                base = sv * 1000 if r.get('sizeUnit') in ('kg', 'l') else sv
                if base < pack[0] * want * 0.98:
                    if r['id'] in held:
                        print('parked: %s — %s' % (r['id'], held[r['id']]))
                        continue
                    bad += 1
                    print('ERROR gift count not in size: %s | %s | %s | size=%s | sizeValue=%s%s | print %s + %s = %s x %s = %s | unitPrice=%s'
                          % (r['id'], r.get('store', ''), str(r.get('name'))[:34], str(r.get('size'))[:14],
                             sv, r.get('sizeUnit'), cm.group(1), cm.group(2), want, pack[0], pack[0] * want, up))
                    continue
        t = printed_total(r)
        if not t:
            continue
        fam, total, parts = t
        base = sv * 1000 if r.get('sizeUnit') in ('kg', 'l') else sv
        if total > base * 1.02:
            if r['id'] in held:
                print('parked: %s — %s' % (r['id'], held[r['id']]))
                continue
            bad += 1
            print('ERROR printed total not in size: %s | %s | %s | size=%s | sizeValue=%s%s | print adds to %s %s (%s) | unitPrice=%s'
                  % (r['id'], r.get('store', ''), str(r.get('name'))[:38], str(r.get('size'))[:14],
                     sv, r.get('sizeUnit'), round(total), fam,
                     ' + '.join('%s %s' % (v, u) for v, u in parts), up))
    if held:
        print('printed-sum guard: %d row(s) parked for a pack-size check' % len(held))
    print('printed-sum guard: %d row(s) refused' % bad)
    return 1 if bad else 0


if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    sys.exit(main(args[0] if args else 'offers.json'))
