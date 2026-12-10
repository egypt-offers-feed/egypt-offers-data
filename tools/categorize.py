#!/usr/bin/env python3
"""Pick an offer's category from the product it actually is, not from its flyer page.

Why: the flyer extractor used to stamp one page-level category on every record of a
page. Store pages are often mixed (a "ورقيات ومنظفات" page holds tissues, detergents
and nappies), so records landed in the wrong section of the site.

How it decides, per flyer page (see reports/page-categories.json):
  * The store's page header named one section (بقالة, مشروبات, لحوم ...): every record
    on that page takes that section. Homogeneous pages therefore come out exactly as
    the old extractor produced them.
  * The header named several sections or none (ورقيات ومنظفات, منوعات, or no header):
    the page is registered as split, and each record is classified on its own product
    by the rule table below. A record no rule recognises falls back to عروض متنوعة.

Only category names that already exist in offers.json are ever produced.

Usage
  python3 tools/categorize.py --build-pages offers.json      # regenerate the page registry
  python3 tools/categorize.py --audit offers.json            # what a re-run would change
  python3 tools/categorize.py --audit offers.json --page p38 # one page, record by record
  python3 tools/categorize.py --apply offers.json            # rewrite categories
  python3 tools/categorize.py --category "سائل اطباق 3 لتر"   # one-off lookup
"""
import argparse, json, re, collections, os

HERE = os.path.dirname(os.path.abspath(__file__))
REGISTRY = os.path.join(HERE, '..', 'reports', 'page-categories.json')

# Categories that exist in offers.json. Nothing outside this list is ever produced.
CATEGORIES = {
    'لحوم ودواجن وأسماك', 'مشروبات', 'ألبان وأجبان', 'العناية الشخصية', 'معلبات وعطارة',
    'منظفات المنزل', 'بقالة', 'سكر وحلويات', 'مناديل وورقيات', 'مكرونة وأرز ودقيق',
    'مجمدات', 'منزل وأجهزة', 'لحوم باردة', 'زيوت وسمن', 'حاجات الأطفال',
    'خضار وفاكهة', 'ملابس', 'مخبوزات', 'عروض متنوعة', 'أخرى (غير محددة)',
}
FALLBACK = 'عروض متنوعة'
UMBRELLA = {None, '', 'عروض متنوعة', 'أخرى (غير محددة)'}


def fold(s):
    """Arabic letter folding, applied to product names and to the rule patterns alike."""
    s = s or ''
    s = re.sub('[\u064B-\u0652\u0670\u0640]', '', s)          # harakat, tatweel
    s = re.sub('[إأآا]', 'ا', s)
    s = s.replace('ى', 'ي').replace('ة', 'ه').replace('ؤ', 'و').replace('ئ', 'ي')
    s = re.sub('[٠-٩]', lambda m: str(ord(m.group()) - 0x0660), s)
    s = re.sub('[۰-۹]', lambda m: str(ord(m.group()) - 0x06F0), s)
    return s


def norm(s):
    """Normalised product name: folded, lower-cased, padded with spaces.

    Bracketed flavour lists stay in the name on purpose: the guards on flavour-prone
    words (كريم, جبنة, زبدة, حليب, فراولة) are what keep them out of the wrong section,
    while real product words sometimes sit in the brackets (مسحك, مساحك).
    """
    return ' ' + re.sub(r'\s+', ' ', fold(s)).strip().lower() + ' '


# Ordered rules. First match wins, so the specific cases come first.
#
# These rules only ever run on a page whose header named no single section, so they are
# deliberately conservative: a word that is just as often a flavour, a variant or a
# seasoning ("حليب" inside a chocolate bar, "كاتشب" inside a crisp's flavour list) is
# left out. A name no rule recognises falls back to عروض متنوعة, which is what the page
# carried before, so an unrecognised product never gets pushed into a wrong section.
RULES = [
    # --- kids, before anything else that mentions زيت / شامبو / حفاضات
    ('حاجات الأطفال', [
        r'\bحفاضات اطفال\b', r'\bحفاظات\b', r'\bحفاضات\b(?! نسائ)', r'\bبامبرز\b', r'\bبامبير\b',
        r'\bبيبي جوي\b', r'\bبيبي جوى\b', r'\bبيجوي\b', r'\bمولفيكس\b', r'\bبي بم\b',
        r'\bفاين بيبي\b', r'\bبيبي لينو\b',
        r'\bشامبو اطفال\b', r'\bزيت اطفال\b', r'\bلوشن اطفال\b', r'\bكريم اطفال\b',
        r'\bتك شعر\b', r'\bرضاع', r'\bببرون\b', r'\bبودره اطفال\b',
        r'\bمناديل مبلله اطفال\b', r'\bمناديل بيبي\b',
    ]),
    # --- personal care (cream/soap only with a care context, never as a flavour)
    ('العناية الشخصية', [
        r'\bحفاضات نسائيه\b', r'\bفوط صحيه\b', r'\bفوط نسائيه\b', r'\bاولويز\b',
        r'\bشامبو\b', r'\bبلسم شعر\b', r'\bمعجون اسنان\b', r'\bفرشاه اسنان\b',
        r'\bغسول\b', r'\bمزيل عرق\b', r'\bشفره حلاقه\b', r'\bجيليت\b', r'\bماكينه حلاقه\b',
        r'\bبرفان\b', r'\bعطر\b(?! جو)', r'\bكولونيا\b',
        r'\bكريم\b(?=.*(بشره|وجه|يدين|ليل|نهار|ترطيب|واقي|شمس|اساس|مكياج|شعر|جسم|قدمين))',
        r'\bلوشن\b(?=.*(جسم|بشره|يدين|وجه))', r'\bمرطب\b', r'\bسيروم\b', r'\bماسك شعر\b',
        r'\bصبغه شعر\b', r'\bزيت شعر\b', r'\bبديل الزيت\b', r'\bجل شعر\b',
        r'\bقطن طبى\b',
    ]),
    # --- household cleaning
    ('منظفات المنزل', [
        r'\bسائل اطباق\b', r'\bسائل غسيل اطباق\b', r'\bغسيل اطباق\b', r'\bسائل مطبخ\b',
        r'\bاقراص غساله\b', r'\bاقراص ليمون\b', r'\bغساله الاطباق\b',
        r'\bمسحوق اتوماتيك\b', r'\bمسحوق غسيل\b', r'\bجل غسيل\b', r'\bجيل غسيل\b',
        r'\bجل ملابس\b', r'\bجيل اوتوماتيك\b', r'\bجل اوتوماتيك\b', r'\bاوتوماتيك\b',
        r'\bبرسيل\b', r'\bاريال\b', r'\bاوكسي\b', r'\bبرفول\b', r'\bبيرفول\b',
        r'\bمنظف\b', r'\bمنظفات\b', r'\bمطهر\b', r'\bكلور\b', r'\bكلوروكس\b', r'\bكلوركس\b',
        r'\bكلوريل\b', r'\bديتول\b', r'\bديفاتول\b',
        r'\bمعطر جو\b', r'\bمعطر الجو\b', r'\bمعطر للجو\b', r'\bمعطر منسوجات\b',
        r'\bمعطر مفروشات\b', r'\bمزيل بقع\b', r'\bمزيل شحوم\b', r'\bمزيل دهون\b',
        r'\bمنظف دهون\b', r'\bملمع\b', r'\bفينيش\b',
        r'\bصابون\b(?=.*(سائل|غسيل|قطعه|بار|صابونه|يدين|جلسرين|نعناع|ليمون|بابونج))',
        r'\bبلسم غسيل\b', r'\bفابريك\b',
        r'\bفريدا\b(?=.*(معطر|منظف|فابريك|جو))', r'\bجلاسي\b', r'\bرينول\b', r'\bماديرا\b',
        r'\bموشن\b(?=.*(معطر|منظف|مطهر))', r'\bبروتكتول\b', r'\bفيبا\b', r'\bبريل\b',
    ]),
    # --- paper products
    ('مناديل وورقيات', [
        r'\bمناديل\b', r'\bمنديل\b', r'\bتواليت\b', r'\bفوط مطبخ\b', r'\bفوطه مطبخ\b',
        r'\bمسحك\b', r'\bمساحك\b', r'\bرول\b(?! قرفه)', r'\bكلينكس\b',
        r'\bاكياس قمامه\b', r'\bاكياس زباله\b',
        r'\bكلاسي\b', r'\bفاميليا\b', r'\bبابيا\b', r'\bفريش دايز\b', r'\bبرايفت ليلي\b',
    ]),
    # --- cold cuts, before fresh meat
    ('لحوم باردة', [
        r'\bلانشون\b', r'\bبسطرمه\b', r'\bسلامي\b', r'\bهوت دوج\b', r'\bبرجر بارد\b',
        r'\bروست بيف\b', r'\bتركي مدخن\b', r'\bرومي\b(?=.*(مدخن|صدور|لانشون|شرائح))',
        r'\bلحوم بارده\b',
    ]),
    # --- frozen
    ('مجمدات', [
        r'\bمجمد\b', r'\bمجمده\b', r'\bناجتس\b', r'\bاستربس\b', r'\bستربس\b',
        r'\bبوم فريت\b', r'\bبريكه\b', r'\bاطياب\b', r'\bكوكتيل بقري\b',
        r'\bملوخيه مجمده\b', r'\bبانيه\b', r'\bشيش طاووق\b',
    ]),
    # --- dates first: "تمر سكري" is produce, not sugar
    ('خضار وفاكهة', [
        r'\bبلح\b', r'\bرطب\b', r'\bتمر\b', r'\bمجدول\b',
    ]),
    # --- sweets and snacks
    ('سكر وحلويات', [
        r'\bبسكويت\b', r'\bبسكوت\b', r'\bشيبسي\b', r'\bشيبس\b', r'\bشيبسى\b', r'\bويفر\b',
        r'\bشوكولاته\b', r'\bشيكولاته\b', r'\bشكولاته\b', r'\bشوكو\b',
        r'\bحلاوه\b', r'\bحلوى\b', r'\bجيلي\b', r'\bكراميل\b', r'\bمعمول\b',
        r'\bسكر\b(?! (نباتي|ذره|عباد))', r'\bعسل\b', r'\bمربى\b', r'\bبودينج\b',
        r'\bكيك\b', r'\bتوينكيز\b', r'\bهوهوز\b', r'\bسنيكرز\b', r'\bكادبوري\b',
        r'\bاولكر\b', r'\bبونبون\b', r'\bملبس\b', r'\bطحينيه\b', r'\bنوتيلا\b',
        r'\bكوكيز\b', r'\bبريتزل\b', r'\bبروتين بار\b', r'\bام علي\b',
    ]),
    # --- fresh meat, poultry, fish
    ('لحوم ودواجن وأسماك', [
        r'\bلحم\b', r'\bلحمه\b', r'\bبقري\b', r'\bكندوز\b', r'\bضاني\b', r'\bجاموس\b',
        r'\bدجاج\b(?<!مرقه )(?<!شوربه )(?<!نكهه )', r'\bدجاجه\b', r'\bفراخ\b', r'\bدواجن\b',
        r'\bاوراك\b', r'\bصدور\b', r'\bشيش\b', r'\bكبده\b', r'\bكفته\b',
        r'\bبرجر\b(?<!حواوشي )(?<!نكهه )', r'\bسمك\b', r'\bسمكه\b', r'\bجمبري\b',
        r'\bبوري\b', r'\bبلطي\b', r'\bسالمون\b', r'\bسي فود\b', r'\bفيليه\b', r'\bشنيتزل\b',
        r'\bديك رومي\b', r'\bكبد\b', r'\bقوانص\b',
    ]),
    # --- dairy (no bare حليب / لبن: they are flavour words in sweets)
    ('ألبان وأجبان', [
        r'\bجبن\b', r'\bجبنه\b', r'\bقريش\b', r'\bشيدر\b', r'\bجودا\b', r'\bموتزاريلا\b',
        r'\bمثلثات\b', r'\bزبادي\b', r'\bزيادي\b', r'\bقشطه\b', r'\bبيض\b',
        r'\bحليب\b', r'\bلبن\b', r'\bزبده\b',
        r'\bرايب\b', r'\bلبنه\b',
        r'\bبندا\b(?=.*(جبن|حليب|زبادي|قشطه|كريمه|كاسات))',
        r'\bدومتي\b(?=.*(جبن|حليب|زبادي|قشطه|كريمه|كاسات))',
        r'\bجهينه\b(?=.*(جبن|حليب|زبادي|قشطه|كريمه|لبن|كاسات))',
        r'\bالبنيتا\b(?=.*(جبن|حليب|زبادي|قشطه|كريمه))',
        r'\bبريمو\b(?=.*(جبن|حليب|زبادي|قشطه|كريمه))', r'\bزبده\b(?=.*(فول سوداني|سوداني|مملح|طبيعي|بقري))',
    ]),
    # --- pasta, rice, flour, cereals
    ('مكرونة وأرز ودقيق', [
        r'\bارز\b', r'\bمكرونه\b', r'\bميكرونه\b', r'\bدقيق\b', r'\bشوفان\b',
        r'\bكورن فليكس\b', r'\bفريك\b', r'\bشعيريه\b', r'\bلسان عصفور\b', r'\bسميد\b',
        r'\bنودلز\b', r'\bيودلز\b', r'\bمعكرونه\b', r'\bاسباجتي\b', r'\bبسمتي\b',
    ]),
    # --- oils and ghee
    ('زيوت وسمن', [
        r'\bزيت\b(?! اطفال)', r'\bسمن\b', r'\bسمنه\b', r'\bعباد\b',
        r'\bدوار الشمس\b', r'\bزيتون\b(?=.*زيت)',
    ]),
    # --- the rest of the produce
    ('خضار وفاكهة', [
        r'\bموز\b', r'\bتفاح\b', r'\bمانجو\b', r'\bمانجا\b', r'\bفراوله\b(?=.*(طبق|كيلو|كجم|جم|صندوق))',
        r'\bيوسفي\b', r'\bبرتقال\b', r'\bكنتالوب\b', r'\bبطيخ\b', r'\bعنب\b', r'\bخوخ\b',
        r'\bكمثري\b', r'\bاناناس\b', r'\bكيوي\b',
        r'\bطماطم\b', r'\bخيار\b', r'\bبصل\b', r'\bكرفس\b', r'\bجزر\b',
        r'\bجرجير\b', r'\bخس\b', r'\bبقدونس\b',
    ]),
    # --- bakery
    ('مخبوزات', [
        r'\bتوست\b', r'\bخبز\b', r'\bباجيت\b', r'\bكرواسون\b', r'\bفوكاتشيا\b',
        r'\bبقسماط\b', r'\bباتيه\b', r'\bمخبوزات\b', r'\bتورتيلا\b', r'\bرول قرفه\b',
        r'\bدونات\b',
    ]),
    # --- home and appliances
    ('منزل وأجهزة', [
        r'\bحله\b', r'\bغلايه\b', r'\bمقلايه\b', r'\bمكنسه\b', r'\bتلفزيون\b', r'\bشاشه\b',
        r'\bلمبه\b', r'\bسرير\b', r'\bكنبه\b', r'\bطاوله\b', r'\bكرسي\b', r'\bدفايه\b',
        r'\bمروحه\b', r'\bسكاكين\b', r'\bمبشره\b', r'\bبطانيه\b', r'\bلحاف\b',
        r'\bملاءه\b', r'\bوساده\b', r'\bمخده\b', r'\bسجاده\b', r'\bستاره\b',
        r'\bترابيزه\b', r'\bخلاط\b', r'\bتوستر\b', r'\bميكروويف\b', r'\bبوتاجاز\b',
        r'\bسخان\b', r'\bمكواه\b', r'\bشفاط\b', r'\bعلبه تخزين\b', r'\bled\b',
        r'\bbuilt in\b', r'\bبوصه\b',
    ]),
    # --- clothes
    ('ملابس', [
        r'\bبنطلون\b', r'\bتيشيرت\b', r'\bسويت شيرت\b', r'\bهودي\b', r'\bجاكيت\b',
        r'\bبلوفر\b', r'\bبدله\b', r'\bبليزر\b', r'\bقميص\b', r'\bفستان\b', r'\bجيبه\b',
        r'\bشراب\b', r'\bحذاء\b', r'\bشبشب\b', r'\bهاف بوت\b', r'\bاسبدرين\b',
        r'\bبيجاما\b', r'\bكارديجان\b', r'\bحريمي\b', r'\bرجالي\b', r'\bاولادي\b',
        r'\bبناتي\b',
    ]),
    # --- beverages
    ('مشروبات', [
        r'\bعصير\b', r'\bشاى\b', r'\bشاي\b', r'\bقهوه\b', r'\bنسكافيه\b', r'\bنسكافية\b',
        r'\bاسبريسو\b', r'\bكوفى\b', r'\bكابتشينو\b', r'\bمياه\b', r'\bماء\b',
        r'\bكانز\b', r'\bكوكاكولا\b', r'\bكولا\b', r'\bبيبسي\b', r'\bسبرايت\b',
        r'\bفانتا\b', r'\bميرندا\b', r'\bشويبس\b', r'\bمشروب\b', r'\bشراب\b',
        r'\bموهيتو\b', r'\bشعير\b', r'\bتمر هندي\b', r'\bعرقسوس\b', r'\bكركديه\b',
        r'\bبيوريه\b',
    ]),
    # --- canned goods and spices
    ('معلبات وعطارة', [
        r'\bفول مدمس\b', r'\bفول\b(?=.*(مدمس|ساده|بالزيت|معلب))', r'\bصلصه\b', r'\bكاتشب\b',
        r'\bمايونيز\b', r'\bمسترده\b', r'\bزيتون\b', r'\bمخلل\b', r'\bطرشي\b',
        r'\bبهار\b', r'\bبهارات\b', r'\bتوابل\b', r'\bكمون\b', r'\bفلفل اسود\b',
        r'\bقرفه\b', r'\bزعتر\b', r'\bخل\b', r'\bسردين\b', r'\bانشوجه\b', r'\bعطاره\b',
        r'\bعدس\b', r'\bلوبيا\b', r'\bفاصوليا\b', r'\bحمص\b', r'\bفشار\b',
        r'\bتون\b(?=.*(معلب|قطع|مفتته|بارد|سهل الفتح|قطعه))',
    ]),
]


COMPILED = [(cat, [(p, re.compile(fold(p))) for p in pats]) for cat, pats in RULES]


def classify(name):
    """Category for one product from its name alone, or None when no rule matches."""
    n = norm(name)
    for cat, pats in COMPILED:
        for src, rx in pats:
            if rx.search(n):
                return cat, 'rule ' + src
    return None, 'no rule'


# ---------------------------------------------------------------------------
# Page registry: which pages are split, and what section a single-section page is.
def load_registry(path=REGISTRY):
    with open(path, encoding='utf-8') as f:
        return json.load(f)['pages']


# Pages whose header was read by hand. A header that names several sections must be
# split even when the stored data happens to look like one section (p38 was stamped
# عروض متنوعة, then corrected by hand, so the data no longer shows the mixed header).
MANUAL = {
    'royal-house-supermarket/monthly-offers/p38': {
        'header': 'ورقيات ومنظفات', 'headerCategory': None, 'split': True,
    },
}


def build_registry(offers, min_share=0.9):
    """Derive the registry from a data file.

    A page is split only when the stored records give no single section: the dominant
    category is an umbrella (عروض متنوعة / أخرى / empty). Anything else was a page whose
    own header named one section, and that section stays. Pages read by hand (MANUAL)
    win over what the data suggests.
    """
    pages = collections.defaultdict(list)
    for i in offers:
        pages[i.get('srcPage') or '(none)'].append(i)
    reg = {}
    for p, rows in pages.items():
        known = [r.get('category') for r in rows if r.get('category') not in (None, '')]
        dom = share = None
        if known:
            dom, n = collections.Counter(known).most_common(1)[0]
            share = n / len(rows)
        if dom and dom not in UMBRELLA:
            entry = {'headerCategory': dom, 'split': False, 'records': len(rows)}
            if share < min_share:
                entry['dominantShare'] = round(share, 3)
                entry['note'] = 'header named one section; a few records were classified by hand'
            reg[p] = entry
        else:
            reg[p] = {'headerCategory': None, 'split': True, 'records': len(rows),
                      'dominant': dom, 'dominantShare': round(share or 0, 3)}
    # A page already registered as split stays split. Once the data has been classified,
    # the records no longer show that the header was mixed, so a blind rebuild would put
    # the page back on one section and undo the split.
    try:
        previous = load_registry()
    except (OSError, KeyError, ValueError):
        previous = {}
    for p, entry in previous.items():
        if entry.get('split') and p in reg:
            reg[p] = {**reg[p], 'split': True, 'headerCategory': None,
                      'note': 'kept split from the earlier registry'}
    for p, entry in MANUAL.items():
        if p in reg:
            reg[p] = {**reg[p], **entry}
    return reg


def assign(rows, page_entry):
    """Category for every record on one page, with the reason.

    Single-section page: a record that already carries a category keeps it (a human
    decision made against the flyer is never thrown away); a new record gets the page's
    section. Split page: every record is classified on its own product.
    """
    if page_entry and not page_entry.get('split'):
        cat = page_entry['headerCategory']
        return [((r.get('category') or cat), 'page header') for r in rows]
    out = []
    for r in rows:
        if r.get('category') not in UMBRELLA:
            out.append((r['category'], 'kept: already classified by hand'))
            continue
        cat, why = classify(r.get('name'))
        out.append((cat, why) if cat else (FALLBACK, 'fallback: no rule matched'))
    return out


def group_by_page(offers):
    pages = collections.defaultdict(list)
    for i in offers:
        pages[i.get('srcPage') or '(none)'].append(i)
    return pages


def audit(offers, registry, only_page=None):
    pages = group_by_page(offers)
    changes, detail = collections.Counter(), collections.defaultdict(list)
    for p, rows in pages.items():
        if only_page and p != only_page:
            continue
        for r, (cat, why) in zip(rows, assign(rows, registry.get(p))):
            if cat != r.get('category'):
                changes[p] += 1
                detail[p].append((r.get('id'), r.get('name'), r.get('category'), cat, why))
    return pages, changes, detail


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('file', nargs='?', default='offers.json')
    ap.add_argument('--build-pages', action='store_true')
    ap.add_argument('--audit', action='store_true')
    ap.add_argument('--apply', action='store_true')
    ap.add_argument('--page')
    ap.add_argument('--category')
    ap.add_argument('--top', type=int, default=40)
    ap.add_argument('--registry', default=REGISTRY)
    a = ap.parse_args()

    if a.category:
        print(classify(a.category))
        return

    offers = json.load(open(a.file, encoding='utf-8'))

    if a.build_pages:
        reg = build_registry(offers)
        doc = {
            'note': ('Page-level category registry for the flyer extractor. split=false: the store '
                     'header named one section, so every record on the page takes headerCategory. '
                     'split=true: the header named several sections or none (ورقيات ومنظفات, منوعات, '
                     'or no header), so each record is classified on its own product by '
                     'tools/categorize.py. Rebuild with tools/categorize.py --build-pages.'),
            'generatedFrom': os.path.basename(a.file),
            'pages': dict(sorted(reg.items())),
        }
        json.dump(doc, open(a.registry, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        print(f'{a.registry}: {len(reg)} pages, '
              f'{sum(1 for v in reg.values() if v["split"])} split, '
              f'{sum(1 for v in reg.values() if not v["split"])} single-section')
        return

    registry = load_registry(a.registry)
    pages, changes, detail = audit(offers, registry, a.page)

    if a.page:
        rows = detail.get(a.page, [])
        entry = registry.get(a.page, {})
        print(f'{a.page}: {len(pages[a.page])} records, '
              f'{"split by product" if entry.get("split") else "one section: " + str(entry.get("headerCategory"))}, '
              f'{len(rows)} would change')
        for rid, name, old, new, why in rows:
            print(f'  {old} -> {new}  | {name[:70]}  [{why}]')
        return

    total = len(offers)
    print(f'{total} records on {len(pages)} pages; {len(changes)} pages would change, '
          f'{sum(changes.values())} records ({sum(changes.values())/total:.0%})')
    print('\ntop pages by changes:')
    for p, n in changes.most_common(a.top):
        entry = registry.get(p, {})
        kind = 'split' if entry.get('split') else 'single:' + str(entry.get('headerCategory'))
        print(f'  {n:4d}/{len(pages[p]):4d}  {kind:24s} | {p}')

    if a.apply:
        for p, rows in pages.items():
            for r, (cat, _) in zip(rows, assign(rows, registry.get(p))):
                r['category'] = cat
        json.dump(offers, open(a.file, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
        print(f'\napplied: {a.file} rewritten')


if __name__ == '__main__':
    main()
