#!/usr/bin/env python3
"""Warn when Arabic-Indic digits look like they were read as Latin letters.

Why: on 17 Dec 2026 the Tamara tissues row (othaim-fda18fe260) was stored as
"تمارا مناديل EEE 3 اكياس" - the printed ٤٤٤ had been read as "EEE". Two more
rows carried the same damage in their size text ("3L أو 4 أو EE ق",
"EE أو 3E ق"). Arabic-Indic ٤ looks like a Latin E, ٠ like O, ١ like I, ٧ like L,
so an OCR pass can produce letters where digits belong.

This is a warning, not a gate: it prints the suspect rows and exits 0 so it can
sit in the build without blocking a publish. English-only text is skipped -
"OLIVE OIL", "EL BAWADI", "5L" are real words, not misreads.

Usage
  python3 tools/check-latin-digit-misread.py            # report suspects
  python3 tools/check-latin-digit-misread.py --fail      # exit 1 when any suspect
"""
import json,os,re,sys

here=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ARABIC=re.compile(r'[\u0600-\u06FF]')
LATIN_RUN=re.compile(r'\b[EOIL]{2,}\b')
DIGIT_LETTER=re.compile(r'\b(?:[٠-٩0-9]+[EOIL]{1,2}|[EOIL]{1,2}[٠-٩0-9]+)\b')

rows=json.load(open(os.path.join(here,'offers.json'),encoding='utf-8'))
suspects=[]
for r in rows:
    for field in ('name','size'):
        v=r.get(field) or ''
        # bilingual rows are "عربي / English": the English half is a real product
        # name, so only the Arabic half is checked ("EL BAWADI", "OLIVE OIL", "5L")
        v=v.split('/')[0]
        if not ARABIC.search(v):        # English-only: not a misread
            continue
        for tok in sorted(set(LATIN_RUN.findall(v))|set(DIGIT_LETTER.findall(v))):
            suspects.append((r.get('id'),r.get('store'),field,tok,v[:70]))
for s in suspects:
    print(f'{s[0]:24s} {str(s[1]):14s} {s[2]:4s} {s[3]:5s} | {s[4]}')
print(f'{len(rows)} rows checked, {len({s[0] for s in suspects})} rows with a latin-letter/digit suspect')
if '--fail' in sys.argv and suspects:
    sys.exit(1)
