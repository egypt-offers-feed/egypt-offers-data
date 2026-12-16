# -*- coding: utf-8 -*-
"""Add fathalla pages 50-58 from the extractor's final full file (add-only, filtered on store+edition)."""
import json, re

SRC = "/downloads/offers_fathalla_15dec-06943903.json"
OUT = "offers.json"
STORE = "فتح الله ماركت"
EDITION = ("2026-12-15", "2026-12-31")
CATMAP = {"ورقيات": "مناديل وورقيات", "منظفات": "منظفات المنزل", "مستلزمات": "منزل وأجهزة",
          "العناية الشخصية": "العناية الشخصية"}
AR = str.maketrans("٠١٢٣٤٥٦٧٨٩", "0123456789")


def normalise(size):
    s = (size or "").replace("\u066b", ".").translate(AR)
    if not s or "+" in s or "×" in s or "مجان" in s:
        return None, None
    m = re.match(r"^\s*(\d+(?:\.\d+)?)\s*(مل|لتر|ل|جم|جرام|كجم|كيلو|كيلوجرام)\s*$", s)
    if not m:
        return None, None
    v, u = float(m.group(1)), m.group(2)
    if u == "مل":
        return v, "ml"
    if u in ("لتر", "ل"):
        return v * 1000.0, "ml"
    if u in ("جم", "جرام"):
        return v, "g"
    return v * 1000.0, "g"


def main():
    src = json.load(open(SRC, encoding="utf-8"))
    rows = json.load(open(OUT, encoding="utf-8"))
    have = {r["id"] for r in rows}
    new = [r for r in src if r["pageNo"] >= 50 and r["id"] not in have]
    added = 0
    for r in new:
        sv, su = normalise(r.get("size"))
        up = basis = None
        if sv and sv > 50:
            basis = "لتر" if su == "ml" else "كجم"
            up = round(r["price"] / (sv / 1000.0), 2)
        rec = dict(r)
        rec["category"] = CATMAP.get(r["category"], r["category"])
        rec["sizeValue"], rec["sizeUnit"] = sv, su
        rec["unitPrice"], rec["unitBasis"] = up, basis
        rec["printedDiscount"] = None
        rec["printedSavings"] = None
        rows.append(rec)
        added += 1
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(rows, fh, ensure_ascii=False, separators=(",", ":"))
    ed = sum(1 for r in rows if r["store"] == STORE and (r["startDate"], r["endDate"]) == EDITION)
    print("added %d, total %d, fathalla edition rows %d" % (added, len(rows), ed))


if __name__ == "__main__":
    main()
