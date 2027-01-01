#!/usr/bin/env python3
"""تنزيل صفحات كتالوج wowdeals.

الطريقة (اتأكدت ٢٧ ديسمبر ٢٠٢٦): صفحة الكتالوج العادية فيها مسارات الصور
`uploads/catalogues/issues/<a>/<b>/pages/<ts>-<N>.jpg` جوه JSON مضفّر،
فبنقرا الـHTML الخام ونستخرج المسارات وننزّل.
"""
import re, sys, os, json, urllib.request

UA = ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 '
      '(KHTML, like Gecko) Chrome/158.0 Safari/537.36')
CDN = 'https://cdn.wowdeals.me/uploads/catalogues/'
PAGE = 'https://www.wowdeals.me/eg/%s/catalogs/%s'


def get(url, binary=False):
    req = urllib.request.Request(url, headers={'User-Agent': UA})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read() if binary else r.read().decode('utf-8', 'replace')


def page_urls(store, slug):
    html = get(PAGE % (store, slug))
    html = html.replace('\\/', '/')
    hits = re.findall(r'issues/(\d+)/(\d+)/pages/(\d+)-(\d+)\.(?:jpg|jpeg|jfif|png|webp)', html)
    seen = {}
    for a, b, ts, n in hits:
        seen[int(n)] = '%sissues/%s/%s/pages/%s-%d.jpg' % (CDN, a, b, ts, int(n))
    if not seen:
        # 28 Dec 2026: newer issues publish a `catalog-sources` JSON list of
        # issues/<a>/<b>/1800x1800/<NN>.jpg instead of inline page paths.
        import json as _json
        m = re.search(r'<script[^>]*id="catalog-sources"[^>]*>(.*?)</script>', html, re.S)
        if m:
            for i, u in enumerate(_json.loads(m.group(1)), 1):
                seen[i] = u
    return [seen[k] for k in sorted(seen)]


def main():
    store, slug = sys.argv[1], sys.argv[2]
    out = os.path.join('magazines', store, slug)
    os.makedirs(out, exist_ok=True)
    urls = page_urls(store, slug)
    if not urls:
        print('NO PAGES FOUND', store, slug)
        return 2
    for i, u in enumerate(urls, 1):
        dst = os.path.join(out, 'p%02d.jpg' % i)
        if os.path.exists(dst) and os.path.getsize(dst) > 1000:
            continue
        with open(dst, 'wb') as f:
            f.write(get(u, binary=True))
    sizes = [os.path.getsize(os.path.join(out, 'p%02d.jpg' % i)) for i in range(1, len(urls) + 1)]
    print(json.dumps({'store': store, 'slug': slug, 'pages': len(urls),
                      'min_bytes': min(sizes), 'max_bytes': max(sizes)}, ensure_ascii=False))
    return 0


if __name__ == '__main__':
    sys.exit(main())
