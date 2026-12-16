# -*- coding: utf-8 -*-
"""Guard: a printed old price (struck-through) must always be higher than the current price.
Any row where oldPrice <= price is a misread (swapped figures or a non-price), not an offer.
Exit 1 on violation. Optional --store to scope the check to one store."""
import json, sys

rows = json.load(open("offers.json", encoding="utf-8"))
store = None
if "--store" in sys.argv:
    store = sys.argv[sys.argv.index("--store") + 1]
bad = [r for r in rows
       if r.get("oldPrice") is not None
       and (store is None or r.get("store") == store)
       and r["oldPrice"] <= r["price"]]
for r in bad:
    print("ERROR %s | %s | price %s | oldPrice %s | %s" % (r["id"], r["store"], r["price"], r["oldPrice"], r["name"]))
print("%d rows checked, %d with oldPrice <= price" % (len(rows), len(bad)))
sys.exit(1 if bad else 0)
