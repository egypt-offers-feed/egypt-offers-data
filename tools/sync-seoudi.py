#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""سعودي ماركت — مزامنة كاملة مع GraphQL المتجر (main، ٢٥ ديسمبر ٢٠٢٦).

المصدر: https://mcprod.seoudisupermarket.com/graphql (pull.py → /tmp/seoudi/seoudi-offers.json)
اللي بيعمله:
  1) يضيف كل عرض لايف (بتاريخ انتهاء) مش عندنا صف.
  2) يصلّح السعر / السعر القديم / البداية / النهاية / dateText للصفوف اللي اتغيرت.
  3) يشيل الصفوف اللي مش لايف عند المتجر.
  4) صف السعر القديم = السعر الجديد (مش خصم) → oldPrice فاضي.
  5) يحسب size / sizeValue / unitPrice من الاسم الإنجليزي بحذر: وزن أو حجم واحد
     مطبوع → سعر وحدة؛ تعبير باك («Pack of N» / «N × حجم» / «N pieces») → الإجمالي؛
     أدوات وأجهزة → من غير مقاس ومن غير سعر وحدة.
  6) يحمّل صور المنتجات ويحطها في شيتات sprite جديدة (12×11 خانة، 512 بكسل).

Usage:
  python3 tools/sync-seoudi.py            # dry: الأرقام بس
  python3 tools/sync-seoudi.py --apply    # يكتب offers.json + الشيتات الجديدة
"""
import io, json, os, re, sys, datetime, urllib.request, concurrent.futures as cf
from PIL import Image

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIVE = '/tmp/seoudi/seoudi-offers.json'
THUMBS = '/tmp/seoudi/thumbs3'
TODAY = datetime.date.today().isoformat()
STORE = 'سعودي ماركت'
CAT = 'عروض متنوعة'
COLS, ROWS, CELL = 12, 11, 512
# main (١ يناير ٢٠٢٧): داتا المتجر فيها قلب يوم/شهر. بريكس ٩٥٠ مل بترجع ٢٠٢٧-١٢-١١
# و٣١ SKU من نفس الحملة بينتهوا ٢٠٢٧-٠١-١١ — التصحيح هنا عشان يعيش في مسار الاستيراد.
DATE_FIX = {
    '6223014210164': '2027-01-11',
    '6223014211956': '2027-01-11',
}
DATE_FIX_NOTE = ('داتا المتجر بترجّع ٢٠٢٧-١٢-١١ — قلب يوم/شهر؛ اتظبط على نهاية الحملة '
                 '١١ يناير زي ٣١ SKU من نفس الحملة')
DATE_SPAN_MAX = 60   # أي endDate أبعد من كده على عرض سوبرماركت = مراجعة، مش نشر
PER = COLS * ROWS

SZ = re.compile(r'(\d+(?:\.\d+)?)\s*(kg|kgs|kilo|kilogram|g|gm|gr|grams?|ml|l|lt|liters?|litres?|liter|litre)\b', re.I)
U = {'kg': ('kg', 'كجم', 'كجم'), 'kgs': ('kg', 'كجم', 'كجم'), 'kilo': ('kg', 'كجم', 'كجم'),
     'kilogram': ('kg', 'كجم', 'كجم'), 'g': ('g', 'جم', 'كجم'), 'gm': ('g', 'جم', 'كجم'),
     'gr': ('g', 'جم', 'كجم'), 'gram': ('g', 'جم', 'كجم'), 'grams': ('g', 'جم', 'كجم'),
     'ml': ('ml', 'مل', 'لتر'), 'l': ('l', 'لتر', 'لتر'), 'lt': ('l', 'لتر', 'لتر'),
     'liter': ('l', 'لتر', 'لتر'), 'liters': ('l', 'لتر', 'لتر'), 'litre': ('l', 'لتر', 'لتر'),
     'litres': ('l', 'لتر', 'لتر')}
UNIT_TYPE = {'kg': 'وزن', 'g': 'وزن', 'ml': 'حجم', 'l': 'حجم'}
PACK_A = re.compile(r'pack\s*of\s*(\d+)\s*\+\s*(\d+)', re.I)
PLUSP = re.compile(r'(\d+)\s*\+\s*(\d+)\s*(?:pieces|pcs|rolls|pads|sheets|diapers|tablets|capsules|bags)', re.I)
PACK_B = re.compile(r'pack\s*of\s*(\d+)', re.I)
TIMES_A = re.compile(r'(\d+)\s*[x×]\s*(\d+(?:\.\d+)?)\s*(kg|kgs|g|gm|gr|grams?|ml|l|lt|liters?|litres?|liter|litre)\b', re.I)
TIMES_B = re.compile(r'(\d+(?:\.\d+)?)\s*(kg|g|gm|gr|grams?|ml|l|lt|liters?|litres?|liter|litre)\s*[x×]\s*(\d+)\b', re.I)
COUNT = re.compile(r'(\d+)\s*(pieces|pcs|sheets|diapers|capsules|bags|rolls|pads)\b', re.I)
# مش مستهلك: أدوات وأجهزة ومستلزمات — الحجم فيها مواصفة، مش كمية
DURABLE = re.compile(r'watt|blender|kettle|frying pan|\bpan\b|\biron\b|toaster|mixer|vacuum|heater|'
                     r'\bfan\b|microwave|oven|refrigerator|washer|dryer|\bpot\b|cooker|scale\b|thermos|'
                     r'rack|squeegee|mug|plate|tray|\bset\b|cartridge|filter|holder|hanger|games?|'
                     r'\bpark\b|\d+\s*cm|metres?|meters?|assorted colours|assorted colors|drying|'
                     r'toy|doll|ball\b|battery|batteries|bulb|lamp|towel|sheets?\b.*bed', re.I)


def ar(n):
    """رقم لاتيني → أرقام عربية-هندية بلا كسور زايدة"""
    s = ('%.2f' % n).rstrip('0').rstrip('.')
    return s.translate(str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩'))


def parse_size(name, price):
    """(size, sizeValue, sizeUnit, unitBasis, unitType, unitPrice, packCount)"""
    s = re.sub(r'\s+', ' ', name or '')
    if DURABLE.search(s):
        return '', None, None, None, None, None, None
    per = count = None
    m = TIMES_A.search(s)               # 6 x 500 ml
    if m:
        per, u = float(m.group(2)), U.get(m.group(3).lower())
        count = int(m.group(1))
    else:
        m = TIMES_B.search(s)           # 500 ml x 6
        if m:
            per, u = float(m.group(1)), U.get(m.group(2).lower())
            count = int(m.group(3))
    if per is None:
        m = PACK_A.search(s)            # Pack of 9+3
        if m:
            count = int(m.group(1)) + int(m.group(2))
        else:
            m = PLUSP.search(s)         # «200 ml - 2 + 1 Pieces»
            if m:
                count = int(m.group(1)) + int(m.group(2))
        if m and count:
            pass
        else:
            m = PACK_B.search(s)
            if m:
                count = int(m.group(1))
        sz = None
        for sz in SZ.finditer(s):
            pass
        if sz is None:
            return '', None, None, None, None, None, (count if count and count > 1 else None)
        per, u = float(sz.group(1)), U.get(sz.group(2).lower())
        if count is None:
            c = COUNT.search(s)         # 20 Pieces
            if c:
                count = int(c.group(1))
    if per is None or u is None:
        # عدد قطع مطبوع من غير وزن (زي «٥ + ١ رول») → packCount بس، من غير مقاس
        return '', None, None, None, None, None, (count if count and count > 1 else None)
    code, ar_unit, basis = u
    factor = 1.0 if code in ('g', 'ml') else 1000.0     # → g / ml
    total = per * factor * (count or 1)
    if total <= 0:
        return '', None, None, None, None, None, None
    size = '%s %s' % (ar(per), ar_unit) + (' × %s' % ar(count) if count and count > 1 else '')
    unit = 'g' if factor == 1.0 else ('ml' if code == 'ml' else 'g')
    if code in ('kg',):
        unit = 'g'
    if code in ('l',):
        unit = 'ml'
    up = round(price * 1000.0 / total, 2)
    return size, total, unit, basis, UNIT_TYPE[code], up, (count if count and count > 1 else None)


def ar_date(ds):
    MONTHS = ["يناير", "فبراير", "مارس", "أبريل", "مايو", "يونيو", "يوليو", "أغسطس",
              "سبتمبر", "أكتوبر", "نوفمبر", "ديسمبر"]
    y, m, d = [int(x) for x in ds[:10].split('-')]
    return '%d %s %d' % (d, MONTHS[m - 1], y)


def dtext(start, end):
    if not start:
        return 'حتى %s' % ar_date(end)
    return 'من %s حتى %s' % (ar_date(start), ar_date(end))


def start_of(o, cur=''):
    """تاريخ البداية من المتجر بس لو في الدورة الحالية (٢٠٢٦).

    المتجر بيبعت بدايات قديمة جدًا (٢٠١١ / ٢٠٢٠ / ٢٠٢٢) لعروض مستمرة من سنين،
    ولو دخلت الداتا هتسحب «بداية النسخة» في الموقع لسنة ٢٠٢٠ (app.js: e.start).
    """
    st = (o.get('startDate') or '')[:10]
    return st if st.startswith('2026') else cur


def fetch(r):
    os.makedirs(THUMBS, exist_ok=True)
    p = os.path.join(THUMBS, '%s.img' % r['id'])
    if os.path.exists(p) and os.path.getsize(p) > 500:
        try:
            Image.open(p).verify(); return (r['id'], 'cached', p)
        except Exception:
            pass
    if not r.get('thumb'):
        return (r['id'], 'nothumb', None)
    try:
        req = urllib.request.Request(r['thumb'], headers={'User-Agent': 'Mozilla/5.0', 'Accept': 'image/*'})
        data = urllib.request.urlopen(req, timeout=30).read()
        open(p, 'wb').write(data)
        Image.open(io.BytesIO(data)).verify()
        return (r['id'], 'ok', p)
    except Exception as e:
        return (r['id'], 'fail:%s' % type(e).__name__, None)


def main():
    apply = '--apply' in sys.argv
    keep_missing = '--keep-missing' in sys.argv   # main (31 Dec): don't drop rows the store no longer lists
    live = json.load(open(LIVE, encoding='utf-8'))
    for o in live:
        fx = DATE_FIX.get(o.get('sku') or '')
        if fx and o.get('endDate') != fx:
            print('date-fix %s %s -> %s' % (o['sku'], o['endDate'], fx))
            o['endDate'] = fx
            o['dateText'] = dtext(start_of(o, ''), fx)
    data = json.load(open(os.path.join(HERE, 'offers.json'), encoding='utf-8'))
    cur = [r for r in data if r['store'] == STORE]
    by_sku = {r['sku']: r for r in cur if r.get('sku')}
    live_by_sku = {}
    for o in live:
        if not o.get('sku') or not o.get('endDate'):
            continue
        live_by_sku[o['sku']] = o

    # حارس المدى (main، ١ يناير): تاريخ انتهاء بعيد جدًا = مراجعة قبل أي كتابة
    far = []
    for o in live_by_sku.values():
        try:
            span = (datetime.date.fromisoformat(o['endDate']) - datetime.date.fromisoformat(TODAY)).days
        except Exception:
            continue
        if span > DATE_SPAN_MAX:
            far.append((span, o))
    if far:
        print('!! endDate أبعد من %d يوم — مراجعة مطلوبة قبل أي كتابة:' % DATE_SPAN_MAX)
        for span, o in sorted(far, key=lambda x: -x[0]):
            print('   %s %s | %s | %s' % (o.get('sku'), o['name'][:55], o['endDate'], span))
        sys.exit(3)

    live_today = [o for o in live_by_sku.values() if o['endDate'] >= TODAY]
    expired = [o for o in live_by_sku.values() if o['endDate'] < TODAY]
    future = [o for o in live_today if o.get('startDate') and o['startDate'] > TODAY]
    # main (27 Dec): the store sometimes gives the same product a new sku (and a new
    # URL) while the old sku stays live - the sync then added a duplicate row. Match on
    # the product itself too: same normalised name and same price = already carried.
    def nname(x):
        return re.sub(r'[^0-9a-z\u0600-\u06ff]+', '', str(x).lower())
    carried = {(nname(r['name']), round(float(r['price']), 2)) for r in cur}
    alias = [o for o in live_today if o['sku'] not in by_sku and (nname(o['name']), round(float(o['price']), 2)) in carried]
    alias_sku = {o['sku'] for o in alias}
    new = [o for o in live_today if o['sku'] not in by_sku and o['sku'] not in alias_sku]
    new = sorted(new, key=lambda x: x['name'])
    gone = [r for s, r in by_sku.items() if s not in live_by_sku]
    print('live dated %d | live today %d | expired at source %d | future start %d'
          % (len(live_by_sku), len(live_today), len(expired), len(future)))
    print('new to add %d | in data not live %d | same name+price already carried %d'
          % (len(new), len(gone), len(alias)))

    # ---- تغييرات الصفوف الموجودة
    changed = []
    for s, r in by_sku.items():
        o = live_by_sku.get(s)
        if not o:
            continue
        newp, newold = float(o['price']), (float(o['oldPrice']) if o.get('oldPrice') else None)
        if newold is not None and newold <= newp:
            newold = None            # مش خصم
        st = start_of(o, r.get('startDate') or '')
        tgt = dict(price=newp, oldPrice=newold, startDate=st, endDate=o['endDate'],
                   dateText=dtext(st, o['endDate']))
        diff = {k: (r.get(k), v) for k, v in tgt.items() if r.get(k) != v}
        if not diff:
            continue
        r.update(tgt)
        if r.get('sizeValue') and r.get('unitPrice') is not None:
            mult = 1000.0 if r.get('sizeUnit') in ('g', 'ml') else 1.0
            r['unitPrice'] = round(newp * mult / r['sizeValue'], 2)
        changed.append((r['id'], diff))
    print('changed rows %d' % len(changed))

    # ---- صور + شيتات للصفوف الجديدة
    next_sheet = 0
    need = [o for o in new]
    nsheets, first = (len(need) + PER - 1) // PER, 0
    if apply:
        with cf.ThreadPoolExecutor(max_workers=10) as ex:
            res = list(ex.map(fetch, need))
        from collections import Counter
        print('thumbs', Counter(x[1].split(':')[0] for x in res))
        tmap = {x[0]: x[2] for x in res if x[2]}
        nums = [int(re.sub(r'\D', '', f)) for f in os.listdir(os.path.join(HERE, 'sheets'))
                if re.fullmatch(r's\d+\.webp', f)]
        first = (max(nums) + 1) if nums else 0
        sheets = [Image.new('RGB', (COLS * CELL, ROWS * CELL), (255, 255, 255)) for _ in range(nsheets)]
        for idx, o in enumerate(need):
            p = tmap.get(o['id'])
            if not p:
                continue
            si, cell = divmod(idx, PER)
            col, row = cell % COLS, cell // COLS
            im = Image.open(p).convert('RGB')
            im.thumbnail((CELL - 32, CELL - 32), Image.LANCZOS)
            sheets[si].paste(im, (col * CELL + (CELL - im.width) // 2,
                                  row * CELL + (CELL - im.height) // 2))
        for si, sh in enumerate(sheets):
            out = os.path.join(HERE, 'sheets', 's%d.webp' % (first + si))
            sh.save(out, 'WEBP', quality=88, method=4)
            print('wrote', out, sh.size)
        next_sheet = first + nsheets

    # ---- باك-فيل صور للصفوف القديمة اللي من غير صورة (main، ١ يناير ٢٠٢٧):
    # الصف اللي المصدر بقى له صورة حقيقية بيتسحب تلقائيًا بدل البلاسهولدر.
    backfilled = []
    if apply:
        lacks = [r for r in cur if not r.get('imgSheet') and r.get('sku') in live_by_sku]
        cand = []
        for r in lacks:
            t = (live_by_sku[r['sku']] or {}).get('thumb') or r.get('thumb') or ''
            if t:
                cand.append({'id': r['id'], 'thumb': t, '_row': r})
        if cand:
            with cf.ThreadPoolExecutor(max_workers=10) as ex:
                res = list(ex.map(fetch, cand))
            tmap = {x[0]: x[2] for x in res if x[2]}
            ok = []
            for o in cand:
                fp = tmap.get(o['id'])
                if not fp:
                    continue
                try:
                    im = Image.open(fp).convert('RGB')
                except Exception:
                    continue
                g = im.convert('L').resize((64, 64))
                px = list(g.getdata())
                mean = sum(px) / float(len(px))
                var = sum((v - mean) ** 2 for v in px) / float(len(px))
                if mean > 242 and var ** 0.5 < 12:
                    continue      # بلاسهولدر: شعار باهت على أبيض
                ok.append((o['_row'], im))
            if ok:
                nsh = (len(ok) + PER - 1) // PER
                sheets = [Image.new('RGB', (COLS * CELL, ROWS * CELL), (255, 255, 255)) for _ in range(nsh)]
                for idx, (row, im) in enumerate(ok):
                    si, cell = divmod(idx, PER)
                    col, rr = cell % COLS, cell // COLS
                    im.thumbnail((CELL - 32, CELL - 32), Image.LANCZOS)
                    sheets[si].paste(im, (col * CELL + (CELL - im.width) // 2,
                                          rr * CELL + (CELL - im.height) // 2))
                for si, sh in enumerate(sheets):
                    outp = os.path.join(HERE, 'sheets', 's%d.webp' % (next_sheet + si))
                    sh.save(outp, 'WEBP', quality=88, method=4)
                    print('wrote', outp, sh.size)
                for idx, (row, im) in enumerate(ok):
                    si, cell = divmod(idx, PER)
                    row['imgSheet'] = 'sheets/s%d.webp' % (next_sheet + si)
                    row['imgCol'] = cell % COLS
                    row['imgRow'] = cell // COLS
                    row['thumb'] = live_by_sku[row['sku']].get('thumb') or row.get('thumb')
                    backfilled.append(row['id'])
                print('image backfill %d: %s' % (len(backfilled), ', '.join(backfilled)))

    # ---- الصفوف الجديدة
    recs = []
    for idx, o in enumerate(new):
        si, cell = divmod(idx, PER)
        col, row = cell % COLS, cell // COLS
        size, sv, su, ub, ut, up, pc = parse_size(o['name'], o['price'])
        old = float(o['oldPrice']) if o.get('oldPrice') else None
        if old is not None and old <= float(o['price']):
            old = None
        rec = {
            'id': o['id'], 'store': STORE, 'name': o['name'],
            'price': float(o['price']), 'oldPrice': old,
            'startDate': start_of(o), 'endDate': o['endDate'],
            'dateText': dtext(start_of(o), o['endDate']),
            'endType': 'date', 'category': CAT, 'image': '',
            'srcWeb': o['srcWeb'], 'srcPage': '', 'alsoAt': [], 'sku': o['sku'],
            'thumb': o.get('thumb') or '',
            'imgSheet': 'sheets/s%d.webp' % (first + si), 'imgCol': col, 'imgRow': row,
            'srcBox': [0, 0, 100, 100],
        }
        if pc:
            rec['packCount'] = pc
        if size:
            rec['size'] = size
            rec['sizeValue'] = float(sv)
            rec['sizeUnit'] = su
            rec['unitBasis'] = ub
            rec['unitType'] = ut
            rec['unitPrice'] = up
        recs.append(rec)
    print('new rows built %d | with size %d | with unitPrice %d'
          % (len(recs), sum(1 for r in recs if r.get('size')), sum(1 for r in recs if r.get('unitPrice'))))

    if not apply:
        for r in recs[:12]:
            print('  ', r['name'][:55], '|', r['price'], '|', r.get('size'), '|', r.get('unitPrice'))
        return

    drop = [] if keep_missing else [g['sku'] for g in gone]
    dropset = set(drop)
    out = [r for r in data if r['store'] != STORE or (r.get('sku') or '') not in dropset]
    last = max(i for i, x in enumerate(out) if x['store'] == STORE)
    out = out[:last + 1] + recs + out[last + 1:]
    open(os.path.join(HERE, 'offers.json'), 'w', encoding='utf-8').write(
        json.dumps(out, ensure_ascii=False, separators=(',', ':')))
    # سجل التصحيحات
    try:
        cl = json.load(open(os.path.join(HERE, 'reports', 'data-corrections.json'), encoding='utf-8'))
    except Exception:
        cl = []
    for rid, diff in changed:
        for f, (o, n) in diff.items():
            cl.append({'date': TODAY, 'kind': 'fix', 'id': rid, 'store': STORE, 'field': f,
                       'old': o, 'new': n, 'srcPage': '', 'source': 'Seoudi GraphQL feed',
                       'note': 'مزامنة سعودي من الفيد الرسمي'})
    for rec in recs:
        cl.append({'date': TODAY, 'kind': 'add', 'id': rec['id'], 'store': STORE,
                   'field': 'row', 'old': None, 'new': rec['price'], 'srcPage': '',
                   'source': 'Seoudi GraphQL feed', 'note': 'عرض جديد من الفيد الرسمي'})
    open(os.path.join(HERE, 'reports', 'data-corrections.json'), 'w', encoding='utf-8').write(
        json.dumps(cl, ensure_ascii=False, indent=1) + '\n')
    print('corrections logged %d' % (sum(len(d) for _, d in changed) + len(recs)))
    print('removed %d | added %d | total %d | seoudi now %d'
          % (len(gone), len(recs), len(out), sum(1 for x in out if x['store'] == STORE)))
    for g in gone:
        print('  removed', g['id'], g['name'][:50])


if __name__ == '__main__':
    main()
