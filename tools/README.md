# tools/

Small, single-purpose scripts the flyer pipeline uses. Each one is plain Python 3 with
no dependencies, so any extraction run can use it without setup.

## categorize.py — the category of an offer

Every offer carries one category. Until 11 Dec 2026 the extractor took the category from
the flyer page: whatever section the page belonged to was stamped on every record of that
page. Store pages are often mixed (a «ورقيات ومنظفات» page holds tissues, detergents and
nappies side by side), so records ended up in the wrong section of the site.

The rule now:

1. **Page header names one section** (بقالة, مشروبات, لحوم …): every record on that page
   takes that section. Homogeneous pages therefore come out exactly as before.
2. **Page header names several sections or none** (ورقيات ومنظفات, منوعات, no header): the
   page is registered as split and each record is classified on its own product by the
   rule table in the script.
3. A record that already carries a category, and is not sitting on the page's umbrella
   default, keeps it: a classification made against the flyer is never thrown away.
4. A record no rule recognises falls back to عروض متنوعة, which is what the page carried
   before, so an unrecognised product is never pushed into a wrong section.

Only category names that already exist in `offers.json` are produced. The rule table is
deliberately conservative: a word that is just as often a flavour or a variant («حليب»
inside a chocolate bar, «كاتشب» inside a crisp's flavour list) needs a context word or is
left out.

### The page registry

`reports/page-categories.json` holds one entry per flyer page:

```json
"royal-house-supermarket/monthly-offers/p38": {
  "header": "ورقيات ومنظفات", "headerCategory": null, "split": true, "records": 28
}
```

`split: true` means the header named several sections, so the page is classified per
product. `split: false` means the header named one section and `headerCategory` is it.
A page read by hand is pinned in the script's `MANUAL` map, which wins over what the data
suggests.

When a new flyer is cut, the extractor records the page's own header in the registry
before assigning categories. Rebuild the rest from the data with `--build-pages`.

### Commands

```bash
python3 tools/categorize.py --category "وفير سائل اطباق ليمون 4 كجم"   # one lookup
python3 tools/categorize.py --audit offers.json                        # impact, per page
python3 tools/categorize.py --audit offers.json --page fl229           # one page, record by record
python3 tools/categorize.py --apply offers.json                        # rewrite categories
python3 tools/categorize.py --build-pages offers.json                  # rebuild the registry
```

`--audit` writes nothing. `--apply` rewrites `offers.json` in place, keeping the file's
single-line JSON shape.

`reports/category-rerun-impact.json` is the last audit, page by page: how many records
would move and from which category to which.
