#!/usr/bin/env python3
"""One page, one upload: the same flyer page must not be in the repo twice.

Why: on 18 December 2026 eighteen offers were live twice because one flyer page
had been uploaded under two file names and both copies were read into offers.json
(fl604/fl494, fl605/fl495, fl608/fl498, fl600/fl490, fl613/fl503, fl664/fl295,
fl675/fl305). The name-based duplicate detector could not see them reliably: the
two copies print the same card, but the extracted names and sizes drifted. The
page itself is the evidence.

How: every image a live row points at gets a 16x16 average hash. Two images with
the same hash inside the SAME edition are one page uploaded twice:

ERROR   two images in one edition are the same page (<= 4 bits apart).
        Exit 1: publishing stops, because one of them is a re-upload.
EYES    two images in one edition are close but not identical (5-20 bits apart).
        Report only: they may be a re-crop of the same page, or two similar pages.

Deliberately NOT flagged: the same image used in two different editions. A flyer
that stays up for a second week is the same page on purpose, not a duplicate.

An edition is the magazine folder (magazines/<store>/<edition>/) for a magazine
page, and the store with the offer's date range for a flat flyer in flyers/,
because flat flyers carry no folder of their own.

Hashes are cached in tools/page-hash-cache.json keyed by the file's sha1, so a
build only decodes the images that are new or changed. Delete the cache file to
rebuild it.

The pairs already known on 18 December 2026 - two whole flyers in the repo twice,
the Othaim 7-19 December one and the Spinneys 3-20 December one, 44 pages - are
listed in tools/dup-pages-baseline.json and do not fail the check while the
cleanup is pending. The file is a debt list, not a permission: when a page pair is
cleaned up, delete its line in the same commit, so the list can only shrink.

Usage: python3 tools/check-duplicate-pages.py [offers.json] [--list] [--rebuild]
"""
import collections, hashlib, json, os, sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
CACHE = os.path.join(HERE, 'page-hash-cache.json')
BASE = os.path.join(HERE, 'dup-pages-baseline.json')
BITS = 16
EXACT = 4          # <= this many bits apart: the same page
NEAR = 20          # <= this many bits apart: look at it


def dhash(path):
    """16x16 difference hash as one integer: one bit per horizontal neighbour pair.

    An average hash was tried first and it was useless here: a magazine page is
    mostly white, so many different pages share one average hash (43 false pairs
    on 18 December). The difference hash separates cleanly - the eight known
    re-uploaded pages land at 0-1 bits apart, while different pages of one edition
    are 41 bits apart or more.
    """
    im = Image.open(path).convert('L').resize((BITS + 1, BITS), Image.LANCZOS)
    px = list(im.getdata())
    out = 0
    i = 0
    for r in range(BITS):
        row = px[r * (BITS + 1):(r + 1) * (BITS + 1)]
        for c in range(BITS):
            if row[c] < row[c + 1]:
                out |= 1 << i
            i += 1
    return out


def load_cache():
    try:
        return json.load(open(CACHE, encoding='utf-8'))
    except (FileNotFoundError, ValueError):
        return {}


def edition_of(row):
    f = str(row.get('flyerFile') or '')
    if f.startswith('magazines/'):
        return os.path.dirname(f)
    if f.startswith('flyers/'):
        return '%s|%s|%s' % (row.get('store'), row.get('startDate'), row.get('endDate'))
    return None


def main(path='offers.json'):
    rows = json.load(open(path, encoding='utf-8'))
    rows = rows['offers'] if isinstance(rows, dict) else rows

    editions = collections.defaultdict(set)      # image -> editions it appears in
    for r in rows:
        f = str(r.get('flyerFile') or '')
        ed = edition_of(r)
        if f and ed:
            editions[f].add(ed)

    cache = {} if '--rebuild' in sys.argv else load_cache()
    new_cache, hashes = {}, {}
    for rel in sorted(editions):
        p = os.path.join(ROOT, rel)
        if not os.path.exists(p):
            continue
        blob = hashlib.sha1(open(p, 'rb').read()).hexdigest()
        hit = cache.get(rel)
        if hit and hit.get('sha1') == blob:
            h = hit['hash']
        else:
            h = dhash(p)
        new_cache[rel] = {'sha1': blob, 'hash': h}
        hashes[rel] = h
    if new_cache != cache:
        json.dump(new_cache, open(CACHE, 'w', encoding='utf-8'), indent=1, sort_keys=True)

    by_hash = collections.defaultdict(list)
    for rel, h in hashes.items():
        by_hash[h].append(rel)
    names = sorted(hashes)
    pairs = []
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            a, b = names[i], names[j]
            d = bin(hashes[a] ^ hashes[b]).count('1')
            if d > NEAR:
                continue
            shared = editions[a] & editions[b]
            if not shared:
                continue
            pairs.append((d, a, b, sorted(shared)[0]))

    try:
        base = {frozenset((e['a'], e['b'])) for e in json.load(open(BASE, encoding='utf-8'))}
    except (FileNotFoundError, ValueError):
        base = set()
    known = [p for p in pairs if frozenset((p[1], p[2])) in base]
    errors = [p for p in pairs if p[0] <= EXACT and frozenset((p[1], p[2])) not in base]
    eyes = [p for p in pairs if EXACT < p[0] <= NEAR]
    for d, a, b, ed in sorted(pairs):
        if d <= EXACT:
            tag = 'base  known re-upload' if frozenset((a, b)) in base else 'ERROR same page twice'
        else:
            tag = 'EYES  near-identical'
        print('%s (%2d bits): %s  %s   [%s]' % (tag, d, a, b, ed))
    live = {frozenset((p[1], p[2])) for p in pairs}
    for stale in sorted(base - live, key=lambda x: sorted(x)):
        print('note: baseline pair no longer a duplicate, drop it from the baseline: %s'
              % ' / '.join(sorted(stale)))
    print('%d images hashed, %d same-page pairs (%d known, %d new), %d near-identical pairs to look at'
          % (len(hashes), len(errors) + len(known), len(known), len(errors), len(eyes)))
    return 1 if errors else 0


if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    sys.exit(main(args[0] if args else 'offers.json'))
