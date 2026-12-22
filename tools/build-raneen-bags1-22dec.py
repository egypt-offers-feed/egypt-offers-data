#!/usr/bin/env python3
"""raneen/bags-offers-1 (24-28 Dec 2026) -> extend existing raneen bag rows to 28 Dec.
Every card in the new catalogue matches a live row on product+price+size in the same store,
so per the overlap rule these are date extensions, not new rows. No new rows are created.
"""
import json, sys, io

OFFERS = '/tmp/r2/offers.json'
NEW_END = '2026-12-28'
NEW_TEXT = 'ساري من ٢٢ ديسمبر حتى ٢٨ ديسمبر ٢٠٢٦'
SLUG = 'raneen/bags-offers-1'
SRC_WEB = 'https://www.wowdeals.me/eg/raneen/catalogs/bags-offers-1'
BOX = [0.5, 6.0, 99.0, 92.0]

# card page -> (row id, printed price, printed old price)
MAP = [
 (2,  'raneen-bags22-p11', 1275, 1605),
 (3,  'raneen-bags22-p08', 1349, 1975),
 (3,  'raneen-bags22-p08-2', 1175, 1750),
 (3,  'raneen-bags22-p08-3', 475, 693),
 (4,  'raneen-ktb22-p40-01', 275, 372),
 (5,  'raneen-bags22-p37', 599, 768),
 (6,  'raneen-ktb22-p34-01', 2099, 2385),
 (6,  'raneen-ktb22-p34-02', 1575, 1750),
 (6,  'raneen-ktb22-p34-03', 899, 1243),
 (7,  'raneen-ktb22-p10-01', 2575, 2870),
 (7,  'raneen-ktb22-p10-02', 999, 1378),
 (8,  'raneen-ktb22-p04-01', 1750, 2420),
 (8,  'raneen-ktb22-p04-02', 1550, 2320),
 (8,  'raneen-ktb22-p04-03', 699, 1058),
 (9,  'raneen-bags22-p10', 1599, 2120),
 (10, 'raneen-bags22-p08', 1349, 1975),      # same product+price+size as p03 -> same row
 (10, 'raneen-bags22-p08-2', 1175, 1750),
 (10, 'raneen-bags22-p08-3', 475, 693),
 (11, 'raneen-bags22-p12', 999, 1243),
 (12, 'raneen-bags22-p13', 999, 1293),
 (13, 'raneen-bags22-p14', 975, 1243),
 (14, 'raneen-bags22-p04', 799, 1048),
 (15, 'raneen-bags22-p16', 799, 1048),
 (16, 'raneen-bags22-p17', 775, 958),
 (17, 'raneen-bags22-p19', 675, 843),
 (18, 'raneen-ktb22-p37-01', 675, 843),
 (19, 'raneen-bags22-p21', 649, 843),
 (20, 'raneen-bags22-p20', 649, 843),
 (21, 'raneen-bags22-p22', 449, 568),
 (22, 'raneen-bags22-p23', 299, 387),
 (23, 'raneen-bags22-p24', 799, 958),
 (24, 'raneen-bags22-p25', 449, 618),
 (25, 'raneen-bags22-p26', 449, 568),
 (26, 'raneen-bags22-p27', 349, 493),
 (27, 'raneen-bags22-p29', 275, 327),
 (28, 'raneen-bags22-p31', 275, 387),
 (29, 'raneen-ktb22-p41-01', 225, 292),
 (30, 'raneen-ktb22-p39-01', 225, 292),
 (31, 'raneen-bags22-p33', 149, 267),
 (32, 'raneen-bags22-p34', 799, 1008),
 (33, 'raneen-bags22-p34', 799, 1008),       # second ROVER model, same name+price+size -> same row
 (34, 'raneen-bags22-p38', 499, 663),
 (35, 'raneen-bags22-p39', 375, 493),
 (36, 'raneen-bags22-p40', 299, 387),
 (37, 'raneen-ktb22-p36-01', 825, 1013),
 (38, 'raneen-bags22-p02', 899, 1143),
 (39, 'raneen-bags22-p36', 799, 1008),
 (40, 'raneen-bags22-p42', 499, 618),
 (41, 'raneen-ktb22-p43-01', 449, 618),
 (42, 'raneen-bags22-p05', 349, 443),
 (43, 'raneen-ktb22-p44-01', 375, 483),
 (44, 'raneen-bags22-p45', 99, 137),
 (45, 'raneen-bags22-p44', 225, 322),
]

def main():
    apply = '--apply' in sys.argv
    data = json.load(open(OFFERS))
    idx = {r['id']: r for r in data}
    touched, skipped, missing, bad = [], [], [], []
    seen = set()
    for page, rid, pr, op in MAP:
        r = idx.get(rid)
        if r is None:
            missing.append(rid); continue
        if abs(r['price'] - pr) > 0.001 or abs((r.get('oldPrice') or 0) - op) > 0.001:
            bad.append((rid, r['price'], r.get('oldPrice'), pr, op)); continue
        if rid in seen:
            skipped.append(rid); continue
        seen.add(rid)
        if r['startDate'] > NEW_END:
            bad.append((rid, 'startDate', r['startDate'])); continue
        if apply:
            r['endDate'] = NEW_END
            r['dateText'] = NEW_TEXT
            r['srcPage'] = '%s/p%02d' % (SLUG, page)
            r['pageNo'] = page
            r['flyerFile'] = 'magazines/%s/p%02d.jpg' % (SLUG, page)
            r['srcWeb'] = SRC_WEB
            r['srcBox'] = list(BOX)
        touched.append(rid)
    print('cards:', len(MAP), 'distinct rows touched:', len(set(touched)))
    print('already on/after new end:', len(skipped), sorted(set(skipped)))
    print('missing rows:', missing)
    print('price/size mismatch:', bad)
    print('total offers:', len(data))
    if apply:
        with open(OFFERS, 'w') as f:
            json.dump(data, f, ensure_ascii=False, separators=(',', ':'))
        print('written')

if __name__ == '__main__':
    main()
