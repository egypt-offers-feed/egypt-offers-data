#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""عروض العثيم (3orood.info) — فحص يومي للكتالوجات الجديدة.

ليه الملف ده موجود (main، ٢٦ ديسمبر ٢٠٢٦): العثيم مصدره خارج wowdeals، وقائمة الفحص
العادية (tools/poll-store-pages.py) بتتبني من srcWeb بتاع الصفوف، فالمتاجر اللي مصدرها
مش wowdeals بتغيب عنها بصمت. صفوف العثيم كانت بتخلص من غير ما حد يلاحظ كتالوج جديد.

المصدر (اتأكد إنه بيتقرا، ٢٦ ديسمبر ٢٠٢٦):
  WordPress REST API على 3orood.info
  - category 90 = «عروض العثيم مصر»  (category 202 = «عروض عبد الله العثيم السعودية»، مش بتاعتنا)
  - /wp-json/wp/v2/posts?categories=90&per_page=N&orderby=date&order=desc&_fields=id,date,link,title,content
  - صور الصفحات جوّه content.rendered كروابط كاملة:
      https://3orood.info/wp-content/uploads/YYYY/MM/IMAGE-####-###.webp
    (النسخ اللي في آخر اسمها -768x1066 هي مصغّرات؛ الصفحة الكاملة هي اللي بلا مقاس)
    ملاحظة للبيلد: الصور webp، فلازم تتحول jpg قبل ما تدخل magazines/.

Usage:
  python3 tools/poll-othaim.py            # الجديد بس + ملخص
  python3 tools/poll-othaim.py --all      # يعرض كل البوستات اللي رجعت من المصدر
الخروج: 0 عادي · 2 لو المصدر رد 429/503 (نستنى للفحص اللي بعده) · 1 لو المصدر اتغيّر.
"""
import datetime as dt
import html
import json
import os
import re
import sys
import urllib.error
import urllib.request

CAT = 90
CAT_NAME = 'عروض العثيم مصر'
API = ('https://3orood.info/wp-json/wp/v2/posts'
       '?categories=%d&per_page=%d&orderby=date&order=desc'
       '&_fields=id,date,link,title,content')
UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120 Safari/537.36'
STATE = '/downloads/sb/othaim-poll'
SEEN = os.path.join(STATE, 'seen.json')
PER_PAGE = 12
CAIRO = dt.timezone(dt.timedelta(hours=2))

MONTHS = {'يناير': 1, 'فبراير': 2, 'مارس': 3, 'أبريل': 4, 'ابريل': 4, 'مايو': 5, 'يونيو': 6,
          'يوليو': 7, 'أغسطس': 8, 'اغسطس': 8, 'سبتمبر': 9, 'أكتوبر': 10, 'اكتوبر': 10,
          'نوفمبر': 11, 'ديسمبر': 12}
MON = '|'.join(MONTHS)


def get(url):
    req = urllib.request.Request(url, headers={'User-Agent': UA})
    return urllib.request.urlopen(req, timeout=45).read().decode('utf-8', 'replace')


def clean(s):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', s or ''))).strip()


def ar_date(d):
    return d.strftime('%Y-%m-%d')


def build_date(day, month, year, post_date):
    """سنة ناقصة؟ خُد سنة البوست، ولو التاريخ طلع قبل البوست بأكتر من ٦٠ يوم زوّد سنة."""
    y = int(year) if year else post_date.year
    try:
        d = dt.date(y, MONTHS[month], int(day))
    except Exception:
        return None
    if not year and (post_date - d).days > 60:
        d = dt.date(y + 1, MONTHS[month], int(day))
    return d


def period(title, post_date):
    """(start, end) من عنوان البوست. end=None لو مفيش تاريخ مقروء."""
    t = title
    m = re.search(r'(\d{1,2})\s*(' + MON + r')\s*(?:-|–|—|إلى|الى)\s*(\d{1,2})\s*(' + MON + r')\s*(\d{4})?', t)
    if m:
        s = build_date(m.group(1), m.group(2), m.group(5), post_date)
        e = build_date(m.group(3), m.group(4), m.group(5), post_date)
        return s, e
    m = re.search(r'(\d{1,2})\s*(?:-|–|—|إلى|الى)\s*(\d{1,2})\s*(' + MON + r')\s*(\d{4})?', t)
    if m:
        s = build_date(m.group(1), m.group(3), m.group(4), post_date)
        e = build_date(m.group(2), m.group(3), m.group(4), post_date)
        return s, e
    m = re.search(r'(?:حتى|لغاية)\s*(\d{1,2})\s*(' + MON + r')\s*(\d{4})?', t)
    if m:
        return None, build_date(m.group(1), m.group(2), m.group(3), post_date)
    m = re.search(r'(\d{1,2})\s*(' + MON + r')\s*(\d{4})', t)
    if m:
        d = build_date(m.group(1), m.group(2), m.group(3), post_date)
        return d, d
    return None, None


def pages(content):
    urls = re.findall(r'https://3orood\.info/wp-content/uploads/[^"\s\']+?\.(?:webp|jpg|jpeg|png)', content or '')
    full = [u for u in urls if not re.search(r'-\d+x\d+\.(?:webp|jpg|jpeg|png)$', u)]
    out, seen = [], set()
    for u in full:
        if u not in seen:
            seen.add(u)
            out.append(u)
    return out


def main():
    today = dt.datetime.now(CAIRO).date()
    try:
        posts = json.loads(get(API % (CAT, PER_PAGE)))
    except urllib.error.HTTPError as e:
        if e.code in (429, 503):
            print('poll %s: source answered %d — backing off until the next check' % (dt.datetime.now(CAIRO).isoformat(timespec='minutes'), e.code))
            return 2
        print('poll %s: HTTP %d from source' % (dt.datetime.now(CAIRO).isoformat(timespec='minutes'), e.code))
        return 1
    except Exception as e:
        print('poll %s: source unreadable: %s' % (dt.datetime.now(CAIRO).isoformat(timespec='minutes'), e))
        return 1
    if not isinstance(posts, list) or (posts and 'title' not in posts[0]):
        print('poll: source shape changed — expected a list of posts with title/date/content')
        return 1

    os.makedirs(STATE, exist_ok=True)
    seen = {}
    if os.path.exists(SEEN):
        try:
            seen = json.load(open(SEEN, encoding='utf-8'))
        except Exception:
            seen = {}

    rows, new = [], []
    for p in posts:
        title = clean(p.get('title', {}).get('rendered', ''))
        post_date = dt.date.fromisoformat(p['date'][:10])
        start, end = period(title, post_date)
        imgs = pages(p.get('content', {}).get('rendered', ''))
        rec = {'date': p['date'][:10], 'title': title, 'start': ar_date(start) if start else None,
               'end': ar_date(end) if end else None, 'images': len(imgs), 'link': p.get('link'),
               'firstImage': imgs[0] if imgs else None}
        rows.append(rec)
        if str(p['id']) not in seen:
            new.append((str(p['id']), rec))

    for pid, r in new:
        seen[pid] = r
    json.dump(seen, open(SEEN, 'w', encoding='utf-8'), ensure_ascii=False, indent=1, sort_keys=True)

    show = rows if '--all' in sys.argv else [r for _, r in new]
    for r in show:
        if r['end']:
            e = dt.date.fromisoformat(r['end'])
            left = (e - today).days
            state = 'ساري، فاضل %d يوم' % (left + 1) if left >= 0 else 'منتهي من %d يوم' % (-left)
        else:
            state = 'مفيش تاريخ مقروء في العنوان'
        print('• %s | %s | %s | صفحات: %d | %s' % (r['date'], r['title'], r['end'] or '—', r['images'], state))
        print('  %s' % (r['link'] or ''))

    live = sum(1 for r in rows if r['end'] and dt.date.fromisoformat(r['end']) >= today)
    print('poll %s: %d post(s) read from %s (category %d), %d new, %d live, %d expired'
          % (dt.datetime.now(CAIRO).isoformat(timespec='minutes'), len(rows), CAT_NAME, CAT,
             len(new), live, len(rows) - live))
    return 0


if __name__ == '__main__':
    sys.exit(main())
