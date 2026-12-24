#!/usr/bin/env node
// NAME against SIZE FIELD, nothing more.
//
// What this catches: one field edited without the other, so a card's name and its size field describe two different
// ranges. What it does NOT catch: a wrong number that was written into BOTH fields - the Crunchy bag was changed to
// «48 - 58» in the size and in the name together, so this guard would have passed it. A misread printed number is
// caught by check-size-ranges.py and by an eye on the flyer crop, not here. Named after what it does so nobody
// mistakes it for a check of the printed flyer (owner's instruction, 15 Dec 2026).
//
// The unit WORD is not compared («جم» and «جرام» are the same gram); the numbers and the unit family are.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const raw = JSON.parse(fs.readFileSync(path.join(ROOT, 'build', 'data', 'offers.json'), 'utf8'));
const rows = Array.isArray(raw) ? raw : raw.offers || [];
const latin = (s) => String(s || '')
  .replace(/[٠-٩]/g, (d) => String(d.charCodeAt(0) - 0x0660))
  .replace(/[۰-۹]/g, (d) => String(d.charCodeAt(0) - 0x06f0));
const FAMILY = { كجم: 'g', كيلو: 'g', جرام: 'g', جم: 'g', لتر: 'ml', مل: 'ml', ملل: 'ml', ملي: 'ml' };
const RANGE = /(\d+(?:[.,]\d+)?)\s*(?:-|–|—|\/|الي|إلى|الى)\s*(\d+(?:[.,]\d+)?)\s*(كجم|كيلو|جرام|جم|لتر|ملل|مل|ملي)(?![\u0621-\u064a])/;
const shape = (m) => `${parseFloat(m[1].replace(',', '.'))}-${parseFloat(m[2].replace(',', '.'))}${FAMILY[m[3]]}`;

let both = 0; let wordDiffers = 0;
const bad = [];
for (const o of rows) {
  const inSize = RANGE.exec(latin(o.size));
  const inName = RANGE.exec(latin(o.name));
  if (!inSize || !inName) continue;
  both++;
  if (inSize[3] !== inName[3]) wordDiffers++;
  if (shape(inSize) !== shape(inName)) bad.push(`${o.id}: size «${o.size}» vs name range «${inName[0].trim()}»`);
}
const note = `${both} rows state a range in both the name and the size field (unit word not compared)`;
if (bad.length) {
  console.log(`name-size-guard: ${bad.length} row(s) disagree between the name and the size field — ${note}`);
  for (const b of bad.slice(0, 20)) console.log('  ' + b);
  process.exit(1);
}
console.log(`name-size-guard: clean (${note}${wordDiffers ? `, ${wordDiffers} write the unit differently, e.g. جم/جرام` : ''})`);
