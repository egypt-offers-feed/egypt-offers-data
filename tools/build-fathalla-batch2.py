"""Merge Fathalla batch 2 (pages 43-49 of the 15 Dec catalogue) into offers.json.

Rules:
- add new rows only, filtered by (store + edition); never full replacement
- printedDiscount / printedSavings are never stored (computed from the two prices downstream)
- unit price = price per kg / per litre, recomputed from the printed size; care items <= 50 g/ml get none
- every row below was re-read from a magnified half-page crop of the flyer
"""
import hashlib
import json

SRC = "/downloads/offers_fathalla_15dec-b741a0d6.json"
OUT = "offers.json"
STORE = "فتح الله ماركت"

# id -> corrected fields read from the flyer
FIX = {
    # p43 CARE & MORE: 10 cards, no old price anywhere on the page
    "fathalla-35d94b2b": {"size": "٥٠٠ مل", "sizeValue": 500.0, "sizeUnit": "ml"},
    "fathalla-d10fb5df": {"size": "٧٥ مل", "sizeValue": 75.0, "sizeUnit": "ml"},
    "fathalla-6352d778": {"size": "٧٥ مل", "sizeValue": 75.0, "sizeUnit": "ml"},
    "fathalla-b20fb59f": {"size": "١٥٠ مل", "sizeValue": 150.0, "sizeUnit": "ml"},
    "fathalla-1cd3df45": {"size": "٢٠٠ مل", "sizeValue": 200.0, "sizeUnit": "ml"},
    "fathalla-bd3752fc": {"size": "١٠٠ مل", "sizeValue": 100.0, "sizeUnit": "ml"},
    "fathalla-6b53aca1": {"size": "١٥٠ مل", "sizeValue": 150.0, "sizeUnit": "ml"},
    "fathalla-4c66be29": {"size": "٢٥٠ مل", "sizeValue": 250.0, "sizeUnit": "ml"},
    "fathalla-68229f27": {"size": "٢٥ مل", "sizeValue": 25.0, "sizeUnit": "ml"},
    # 96-125 ml is a 30% spread: sizeValue = the smallest, no unit price
    "fathalla-46c1371a": {"size": "٩٦-١٢٥ مل", "sizeValue": 96.0, "sizeUnit": "ml", "no_unit": True},
    # p44 KAL hair mist 150 ml
    "fathalla-dff37499": {"size": "١٥٠ مل", "sizeValue": 150.0, "sizeUnit": "ml"},
    "fathalla-d21158c3": {"size": "١٥٠ مل", "sizeValue": 150.0, "sizeUnit": "ml"},
    "fathalla-e71decea": {"size": "١٥٠ مل", "sizeValue": 150.0, "sizeUnit": "ml"},
    # p45 oxi
    "fathalla-474d4981": {"size": "٩ كجم", "sizeValue": 9000.0, "sizeUnit": "g"},
    "fathalla-47100f1e": {"size": "٦ كجم", "sizeValue": 6000.0, "sizeUnit": "g"},
    "fathalla-fffc2e65": {"size": "٢٫٥ كجم", "sizeValue": 2500.0, "sizeUnit": "g"},
    "fathalla-89333bc2": {"size": "٢ لتر", "sizeValue": 2000.0, "sizeUnit": "ml"},
    "fathalla-50f52439": {"size": "١ لتر", "sizeValue": 1000.0, "sizeUnit": "ml"},
    "fathalla-6d697001": {"size": "١٫٥ لتر", "sizeValue": 1500.0, "sizeUnit": "ml"},
    "fathalla-5ca67ca4": {"size": "١ لتر", "sizeValue": 1000.0, "sizeUnit": "ml"},
    # p46
    "fathalla-a0459b29": {"size": "٢٫٥ كجم", "sizeValue": 2500.0, "sizeUnit": "g"},
    "fathalla-455cc79c": {"size": "١ لتر", "sizeValue": 1000.0, "sizeUnit": "ml"},
    "fathalla-bdf0c03f": {"size": "٦٠٠ مل", "sizeValue": 600.0, "sizeUnit": "ml"},
    "fathalla-900fe9e7": {"size": "٣٠ كبسولة", "sizeValue": None, "sizeUnit": None},
    "fathalla-7a70977e": {"size": "٢٠ كبسولة", "sizeValue": None, "sizeUnit": None},
    "fathalla-91f5cd32": {"size": "٤ كجم", "sizeValue": 4000.0, "sizeUnit": "g"},
    "fathalla-13049b77": {"size": "٢ لتر", "sizeValue": 2000.0, "sizeUnit": "ml"},
    "fathalla-d0e21ce7": {"size": "٧٢٠ مل", "sizeValue": 720.0, "sizeUnit": "ml"},
    "fathalla-c81b90b1": {"size": "٤ لتر", "sizeValue": 4000.0, "sizeUnit": "ml"},
    "fathalla-19a61058": {"size": "٥٠٠ مل", "sizeValue": 500.0, "sizeUnit": "ml"},
    "fathalla-c2322789": {"size": "٧٠٠ مل", "sizeValue": 700.0, "sizeUnit": "ml"},
    "fathalla-f0ae28b2": {"size": "٤٥٠ مل", "sizeValue": 450.0, "sizeUnit": "ml"},
    "fathalla-89eaa97c": {"size": "٩٥٠ مل", "sizeValue": 950.0, "sizeUnit": "ml"},
    "fathalla-8734ba46": {"size": "٩٥٠ مل", "sizeValue": 950.0, "sizeUnit": "ml"},
    "fathalla-21b91f75": {"size": "١ لتر", "sizeValue": 1000.0, "sizeUnit": "ml"},
    "fathalla-fdbd595a": {"size": "٥٠٠ جم", "sizeValue": 500.0, "sizeUnit": "g"},
    # p47 joy / dr clean
    "fathalla-a464b27d": {"size": "١ لتر", "sizeValue": 1000.0, "sizeUnit": "ml"},
    "fathalla-8279b480": {"size": "٤٥٠ مل", "sizeValue": 450.0, "sizeUnit": "ml"},
    "fathalla-79481eff": {"size": "٢٥٠ مل", "sizeValue": 250.0, "sizeUnit": "ml"},
    "fathalla-5c46dea6": {"size": "٣٣٠ جم", "sizeValue": 330.0, "sizeUnit": "g"},
    "fathalla-e27a01d6": {"size": "٤٤٠ جم", "sizeValue": 440.0, "sizeUnit": "g"},
    "fathalla-a8664c85": {"size": "٥٥٠ مل", "sizeValue": 550.0, "sizeUnit": "ml"},
    "fathalla-d1720103": {"size": "٤٥٠ مل", "sizeValue": 450.0, "sizeUnit": "ml"},
    "fathalla-52541023": {"size": "٢٠٠ مل", "sizeValue": 200.0, "sizeUnit": "ml"},
    "fathalla-4fe5f520": {"size": "٨٥ جم", "sizeValue": 85.0, "sizeUnit": "g"},
    "fathalla-515d3903": {"size": "٤٨٠ جم", "sizeValue": 480.0, "sizeUnit": "g"},
    # p48 peros pods
    "fathalla-2ffff4a1": {"size": "١٧ كبسولة", "sizeValue": None, "sizeUnit": None},
    "fathalla-4d33830c": {"size": "٢٦ كبسولة", "sizeValue": None, "sizeUnit": None},
    # p49 always (counts, not weights)
    "fathalla-5577f513": {"size": "٢٤ فوطة (٢٠+٤)", "sizeValue": None, "sizeUnit": None},
    "fathalla-b66a8106": {"size": "٢٦ فوطة (٢٢+٤)", "sizeValue": None, "sizeUnit": None},
    "fathalla-4cc8ae3c": {"size": "٤٤ فوطة", "sizeValue": None, "sizeUnit": None},
    "fathalla-f781ca6c": {"size": "٤٠ فوطة", "sizeValue": None, "sizeUnit": None},
    "fathalla-9a5fabd5": {"size": "٤٠ فوطة", "sizeValue": None, "sizeUnit": None},
    "fathalla-681c6191": {"size": "٤٠ + ٢٠ هدية (٦٠ فوطة)", "sizeValue": None, "sizeUnit": None},
}

# the two Oxi Soft 2 L rows share one id in the extractor file; keep both, second gets its own id
DUP_ID = "fathalla-89333bc2"

# names the extractor misread (checked against the p49 flyer crop)
NAME_FIX = {
    "fathalla-9a5fabd5": "الويز فوط يومية ٤٠ فوطة",
    "fathalla-681c6191": "الويز يومي ٤٠ + ٢٠ هدية (٦٠ فوطة)",
}


def unit_fields(price, sv, su):
    if not sv or not su or sv <= 0:
        return None, None
    if sv <= 50:  # care items 50 g/ml or less keep no unit price
        return None, None
    per = 1000.0 if su in ("g", "ml") else 1.0
    basis = {"g": "كجم", "ml": "لتر"}.get(su)
    if not basis:
        return None, None
    return round(price / (sv / per), 2), basis


def main():
    cur = json.load(open(OUT, encoding="utf-8"))
    src = json.load(open(SRC, encoding="utf-8"))
    have = {r["id"] for r in cur}
    store_rows = [r for r in cur if r["id"].startswith("fathalla-")]

    add = [dict(r) for r in src if r["id"] not in have]
    seen = set()
    for r in add:
        rid = r["id"]
        if rid in seen:
            h = hashlib.sha1((r["name"] + str(r["price"]) + str(r["srcBox"])).encode()).hexdigest()[:8]
            r["id"] = "fathalla-" + h
        seen.add(rid)

    rejected = []
    for r in add:
        rid = r["id"]
        f = FIX.get(rid) or FIX.get(DUP_ID if r["name"].startswith("اوكسي سوفت منعم الاقمشة ٢ لتر") else "")
        if not f:
            rejected.append((rid, r["name"], "no flyer-verified size"))
            continue
        r.update(f)
        r["size"] = (r.get("size") or "").replace("\u066b", ".")
        r["name"] = (r.get("name") or "").replace("\u066b", ".")
        if rid in NAME_FIX:
            r["name"] = NAME_FIX[rid]
        up, basis = unit_fields(r["price"], r["sizeValue"], r["sizeUnit"])
        if f.get("no_unit"):
            up, basis = None, None
        if r["category"] == "العناية الشخصية" and (r["sizeValue"] or 0) <= 50:
            up, basis = None, None
        r["unitPrice"], r["unitBasis"] = up, basis
        r["printedDiscount"] = None
        r["printedSavings"] = None
        r["store"] = STORE
        r["image"] = r.get("image") or ""
        r["alsoAt"] = r.get("alsoAt") or []

    add = [r for r in add if r["id"] not in {x[0] for x in rejected}]
    add.sort(key=lambda r: (r["pageNo"], r["srcBox"][1], r["srcBox"][0]))
    cur.extend(add)
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(cur, fh, ensure_ascii=False, separators=(",", ":"))
    print(f"added {len(add)} rejected {len(rejected)} total {len(cur)} fathalla {len(store_rows)+len(add)}")
    for x in rejected:
        print("  REJECTED", x)


if __name__ == "__main__":
    main()
