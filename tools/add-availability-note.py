#!/usr/bin/env python3
"""Add availabilityNote (the printed "حتى نفاد الكمية" wording) to offer rows.

The flyer is the source, not our own endType classification: `dateText` is what the
card says, and a row whose dateText prints "حتى نفاد الكمية" gets that printed
wording in `availabilityNote` even when `endType` says something else (785 rows
disagree today; that inconsistency is logged in STATE.md and is not fixed here).

What this does NOT touch: price, oldPrice, size, sizeValue, unitPrice, endDate,
dateText, endType. Only `availabilityNote` (and `branchNote` where the same printed
line carries a branch scope such as "فروع القاهرة وشبين الكوم" - that is a branch
scope, not an availability condition, so it stays out of availabilityNote).

Royal House is excluded on purpose: its 572 rows carry endType=until_stock but the
printed text is not on their dateText, so there is no evidence to write.

Usage: python3 tools/add-availability-note.py STORE [STORE ...] [--dry-run] [--force]

A branchNote already on the row is kept unless --force: a hand-written wording that
names the branch scope («فروع شرم الشيخ فقط») must not be replaced by the shorter
phrase derived from dateText («فروع شرم الشيخ»).
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATH = os.path.join(ROOT, 'offers.json')

PHRASE = 'حتى نفاد الكمية'
EXCLUDED = {'رويال هاوس'}
KEEP = ('price', 'oldPrice', 'size', 'sizeValue', 'sizeUnit', 'unitPrice',
        'unitBasis', 'endDate', 'dateText', 'endType')


def note_for(row):
    """(availabilityNote, branchNote) from the printed dateText, or (None, None).

    Branch scope and the stock condition are independent printed facts, so each is
    read on its own. Reading the branch only when «نفاد» appeared was a bug: it left
    all 237 rows of a Sharm-El-Sheikh-only catalogue and all 486 rows of a
    Cairo-only one with no branchNote, though their covers print the branch scope
    (fixed 27 Dec 2026).
    """
    text = row.get('dateText') or ''
    note = None
    if 'نفاد' in text:
        note = PHRASE
        if 'الكمية محدودة' in text:
            note = PHRASE + ' (الكمية محدودة)'
    branch = None
    i = text.find('فروع')
    if i >= 0:
        branch = text[i:].strip(' —-')
        branch = branch.split('—')[0].strip(' -')
    return note, branch


def main(argv):
    dry = '--dry-run' in argv
    force = '--force' in argv
    stores = [a for a in argv if not a.startswith('--')]
    rows = json.load(open(PATH, encoding='utf-8'))
    done, skipped = [], []
    for r in rows:
        if r.get('store') not in stores:
            continue
        if r.get('store') in EXCLUDED:
            skipped.append((r['id'], 'excluded store'))
            continue
        note, branch = note_for(r)
        if not note and not branch:
            skipped.append((r['id'], 'no printed phrase'))
            continue
        before = tuple(r.get(k) for k in KEEP)
        if note:
            r['availabilityNote'] = note
        wrote = None
        if branch and (force or not r.get('branchNote')):
            r['branchNote'] = branch
            wrote = branch
        after = tuple(r.get(k) for k in KEEP)
        assert before == after, r['id']
        done.append((r['id'], note, wrote))
    if not dry:
        open(PATH, 'w', encoding='utf-8').write(
            json.dumps(rows, ensure_ascii=False, separators=(',', ':')))
    from collections import Counter
    print('stores: %s' % ', '.join(stores))
    print('filled %d rows, skipped %d' % (len(done), len(skipped)))
    print('notes: %s' % dict(Counter(n for _, n, _ in done)))
    print('branchNote: %s' % dict(Counter(b for _, _, b in done if b)))
    print('skipped: %s' % dict(Counter(why for _, why in skipped)))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
