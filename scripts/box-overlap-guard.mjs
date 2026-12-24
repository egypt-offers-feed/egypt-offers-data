#!/usr/bin/env node
// No two product boxes on one flyer page may sit on top of each other (owner's report, 16 Dec 2026, after three
// separate days of a crop that carried the neighbouring card).
//
// Every row carries srcBox [x, y, w, h] in percent of its flyer page. Two boxes on the same page that overlap by more
// than OVERLAP of the smaller one describe the same paper twice: at least one of them is wrong, and the crop shows a
// product that is not the one in the row. This is geometric, needs no picture and no OCR, and it is the check that was
// missing while the area guard only looked at one box at a time.
//
// Existing overlaps are recorded in scripts/box-overlap-baseline.json so the site can keep publishing what is already
// live; a NEW overlapping pair refuses the publish and goes to the review list instead.
//
//   node scripts/box-overlap-guard.mjs                  # exit 1 on a pair that is not in the baseline
//   node scripts/box-overlap-guard.mjs --accept-baseline  # record today's pairs (only when they were reviewed)
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
// The accepted pairs live in the repo (data/box-overlap-baseline.json) so the site guard and the data repo read the
// same list: the list used to sit in this environment only, and the data agent's guard counted every reviewed pair as
// a new defect while this one counted none (owner's order, 19 Dec 2026). The old scripts/ file is still read when the
// repo file is absent, and a run with neither says so instead of silently passing everything.
const BASELINE_REPO = path.join(ROOT, 'build', 'data', 'box-overlap-baseline.json');
const BASELINE = fs.existsSync(BASELINE_REPO) ? BASELINE_REPO : path.join(ROOT, 'scripts', 'box-overlap-baseline.json');
const OVERLAP = 0.20;   // share of the smaller box that counts as a real overlap (padding touches a neighbour; a box straddling two cards overlaps it by far more)
const LIGHT = 0.05;     // a lighter touch than this is padding; between LIGHT and OVERLAP the pair is recorded, not blocking (owner, 17 Dec 2026)
const SAME_CELL = 0.98; // at or above this the two rows share ONE printed cell (variant rows), which is not an error

const raw = JSON.parse(fs.readFileSync(path.join(ROOT, 'build', 'data', 'offers.json'), 'utf8'));
const rows = Array.isArray(raw) ? raw : (raw.offers || []);
const pages = new Map();
for (const o of rows) {
  const b = o.srcBox;
  if (!o.flyerFile || !Array.isArray(b) || b.length !== 4 || !b.every((n) => Number.isFinite(n) && n >= 0)) continue;
  if (!pages.has(o.flyerFile)) pages.set(o.flyerFile, []);
  pages.get(o.flyerFile).push({ id: o.id, name: String(o.name || '').slice(0, 40), b });
}

const pairs = [];
const light = [];
let sameCell = 0;
for (const [file, list] of pages) {
  for (let i = 0; i < list.length; i++) {
    for (let j = i + 1; j < list.length; j++) {
      const a = list[i], c = list[j];
      const x = Math.max(0, Math.min(a.b[0] + a.b[2], c.b[0] + c.b[2]) - Math.max(a.b[0], c.b[0]));
      const y = Math.max(0, Math.min(a.b[1] + a.b[3], c.b[1] + c.b[3]) - Math.max(a.b[1], c.b[1]));
      if (!x || !y) continue;
      const inter = x * y;
      const small = Math.min(a.b[2] * a.b[3], c.b[2] * c.b[3]);
      if (!(small > 0)) continue;
      const share = inter / small;
      if (share >= SAME_CELL) { sameCell++; continue; } // two rows on one printed cell: legitimate variants
      if (share > OVERLAP) pairs.push({ key: `${file}|${a.id}|${c.id}`, file, share: Math.round(share * 1000) / 1000, a: a.id, c: c.id, name: a.name });
      else if (share > LIGHT) light.push({ file, share: Math.round(share * 1000) / 1000, a: a.id, c: c.id, name: a.name });
    }
  }
}

const base = (() => {
  try {
    const j = JSON.parse(fs.readFileSync(BASELINE, 'utf8'));
    // Two shapes: the repo file lists pairs as objects, the older one a list of "file|a|b" keys.
    if (Array.isArray(j.pairs)) return { accepted: j.pairs.map((p) => `${p.file || p.page}|${p.a}|${p.b}`) };
    return j;
  } catch {
    console.error('box-overlap-guard: no baseline file found — every overlap over 20% will refuse the publish');
    return { accepted: [] };
  }
})();
if (process.argv.includes('--accept-baseline')) {
  fs.writeFileSync(BASELINE, JSON.stringify({ note: 'Overlapping boxes accepted on review; a pair NOT listed here refuses the publish.', accepted: pairs.map((p) => canon(p.key)).sort() }, null, 2) + '\n');
  console.log(`box-overlap-guard: baseline written (${pairs.length} pair(s) on ${pages.size} pages, ${sameCell} same-cell pairs ignored)`);
  process.exit(0);
}
// A pair is the same two boxes whichever row was read first, so the key is canonicalised before comparing:
// an id pair whose order flipped with the row order must not read as a new overlap (found 17 Dec 2026, when a
// page-by-page data push reordered rows and 28 already-accepted pairs came back as "new").
const canon = (key) => { const [file, a, b] = key.split('|'); return [file, ...[a, b].sort()].join('|'); };
const known = new Set((base.accepted || []).map(canon));
const fresh = pairs.filter((p) => !known.has(canon(p.key)));
// The light touches are a LEARNING list, never a publish stop (owner, 17 Dec 2026): they say where a box is a little
// wide, so the next read of that page can tighten it. The severe ones above still refuse the publish.
try {
  fs.mkdirSync(path.join(ROOT, 'reports'), { recursive: true });
  fs.writeFileSync(path.join(ROOT, 'reports', 'box-overlap-light.json'),
    JSON.stringify({ generatedAt: new Date().toISOString(), threshold: LIGHT, count: light.length, pairs: light }, null, 2) + '\n');
} catch { /* the report is a convenience, never a reason to fail the build */ }
if (fresh.length) {
  console.log(`box-overlap-guard: ${fresh.length} new overlapping box pair(s) — publish refused (${pairs.length} known)`);
  for (const p of fresh.slice(0, 25)) console.log(`  ${p.file} | ${p.a} ~ ${p.c} | ${Math.round(p.share * 100)}% of the smaller box | ${p.name}`);
  if (fresh.length > 25) console.log(`  … and ${fresh.length - 25} more`);
  process.exit(1);
}
console.log(`box-overlap-guard: clean (${pages.size} pages, ${pairs.length} overlapping pair(s) all in the baseline, ${sameCell} pair(s) share one printed cell, ${light.length} light touch(es) recorded in reports/box-overlap-light.json)`);
