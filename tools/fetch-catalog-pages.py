#!/usr/bin/env python3
"""Download every page of a wowdeals catalogue, driven by the source page list.

Why: metro/surprise-savings-16-to-31-december was stored with 49 of 61 pages
because pages were fetched one by one and failures were not noticed, and the
index took its page count from the files that landed. This tool takes the page
list from the catalogue page itself (the JSON-escaped cdn URLs in the HTML), so
a missing page is a download error you see, not a magazine that looks complete.

Usage
  python3 tools/fetch-catalog-pages.py <catalogue-url> <target-dir> [--dry-run]

It prints: source page count, files before, downloaded, failed, files after, and
the numbers that are still missing. Exit 1 when any page is missing afterwards.
"""
import argparse, json, os, re, subprocess, sys, urllib.request

UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126 Safari/537.36'


def fetch(url):
    req = urllib.request.Request(url, headers={'User-Agent': UA})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode('utf-8', 'replace')


def page_urls(html):
    html = html.replace('\\/', '/')
    # Current reader: the page list sits in a JSON array inside <script id="catalog-sources">
    # (checked 19 Dec 2026 - the old /pages/<n>-<n>.jpg URLs are no longer emitted).
    m = re.search(r'id="catalog-sources"[^>]*>(.*?)</script>', html, re.S)
    if m:
        try:
            srcs = json.loads(m.group(1))
            out = {}
            for i, u in enumerate(srcs, 1):
                # page names come in three shapes on this CDN: 1.jpg,
                # page_01.jpg (carrefour share-member-prices, 24 Dec 2026) and
                # <issue>-1.jpg. The first shape only was matched until
                # 24 Dec 2026, so a catalogue whose pages are page_0N.jpg
                # reported "no page list found" instead of its real page count.
                mm = re.search(r'/(?:page_)?(?:\d+-)?(\d+)\.jpg$', u)
                n = int(mm.group(1))
                out[n] = u
            if out:
                return out
        except Exception:
            pass
    urls = set(re.findall(r'https://cdn\.wowdeals\.me/uploads/catalogues/issues/\d+/\d+/pages/\d+-(\d+)\.jpg', html))
    full = set(re.findall(r'https://cdn\.wowdeals\.me/uploads/catalogues/issues/\d+/\d+/pages/\d+-\d+\.jpg', html))
    out = {}
    for u in full:
        n = int(re.search(r'-(\d+)\.jpg$', u).group(1))
        out[n] = u
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('url')
    ap.add_argument('dir')
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args()

    pages = page_urls(fetch(a.url))
    if not pages:
        print('no page list found on %s' % a.url, file=sys.stderr)
        return 1
    os.makedirs(a.dir, exist_ok=True)
    have = {int(m.group(1)) for m in (re.fullmatch(r'p(\d+)\.jpg', f) for f in os.listdir(a.dir)) if m}
    todo = [n for n in sorted(pages) if n not in have]
    print('source pages: %d (%d..%d)' % (len(pages), min(pages), max(pages)))
    print('files before: %d, missing: %d -> %s' % (len(have), len(todo), todo))
    if a.dry_run:
        return 0
    failed = []
    for n in todo:
        dst = os.path.join(a.dir, 'p%02d.jpg' % n)
        rc = subprocess.call(['curl', '-sL', '--max-time', '60', '-A', UA, pages[n], '-o', dst])
        if rc != 0 or not os.path.exists(dst) or os.path.getsize(dst) < 5000:
            failed.append(n)
            if os.path.exists(dst):
                os.remove(dst)
    after = {int(m.group(1)) for m in (re.fullmatch(r'p(\d+)\.jpg', f) for f in os.listdir(a.dir)) if m}
    still = [n for n in sorted(pages) if n not in after]
    print('downloaded: %d, failed: %s' % (len(todo) - len(failed), failed))
    print('files after: %d, still missing: %s' % (len(after), still))
    return 1 if still else 0


if __name__ == '__main__':
    sys.exit(main())
