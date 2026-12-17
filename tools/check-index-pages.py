#!/usr/bin/env python3
"""magazines/index.json: every recorded page count must match the files on disk.

Why: metro/surprise-savings-16-to-31-december was registered as 49 pages while the
source catalogue has 61, because the count was taken from the files that happened
to download (11 pages failed silently) instead of from the source. A wrong page
count makes a magazine look complete when it is not.

Checks, per key in magazines/index.json:
  * value["dir"] exists
  * the number of p<NN>.jpg files equals value["pages"]
  * the page numbers are contiguous from 1 (no gaps, no duplicates)
  * the cover file named in value["cover"], when present, exists
Also reports folders under magazines/<store>/<slug>/ that no index key covers.

Exit 1 on ERROR only.
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IDX = os.path.join(ROOT, 'magazines', 'index.json')


def pages_in(d):
    out = []
    for f in os.listdir(d):
        m = re.fullmatch(r'p(\d+)\.jpg', f)
        if m:
            out.append(int(m.group(1)))
    return sorted(out)


def main():
    idx = json.load(open(IDX, encoding='utf-8'))
    errors = 0
    covered = set()
    for key, val in idx.items():
        d = os.path.join(ROOT, val.get('dir', ''))
        if not os.path.isdir(d):
            print('ERROR %s: dir missing %s' % (key, val.get('dir')))
            errors += 1
            continue
        covered.add(os.path.normpath(d))
        got = pages_in(d)
        want = val.get('pages')
        if want != len(got):
            print('ERROR %s: index says %s pages, %d files on disk (%s)'
                  % (key, want, len(got), 'gaps at ' + ','.join(
                      str(n) for n in range(1, max(got or [1]) + 1) if n not in got) if got else 'no files'))
            errors += 1
        elif got and got != list(range(1, len(got) + 1)):
            print('ERROR %s: page numbers not contiguous: %s' % (key, got))
            errors += 1
        cov = val.get('cover')
        if cov and not os.path.exists(os.path.join(d, cov)):
            print('ERROR %s: cover %s missing' % (key, cov))
            errors += 1

    for store in sorted(os.listdir(os.path.join(ROOT, 'magazines'))):
        sd = os.path.join(ROOT, 'magazines', store)
        if not os.path.isdir(sd) or store in ('__pycache__',):
            continue
        for slug in sorted(os.listdir(sd)):
            d = os.path.normpath(os.path.join(sd, slug))
            if os.path.isdir(d) and d not in covered and pages_in(d):
                print('ERROR unindexed folder: %s/%s (%d pages)' % (store, slug, len(pages_in(d))))
                errors += 1

    print('%d magazines in index, %d errors' % (len(idx), errors))
    return 1 if errors else 0


if __name__ == '__main__':
    sys.exit(main())
