#!/bin/bash
# pre-push-guards.sh — the publish guards, run BEFORE a data push instead of after a 10-minute build.
# Owner's rule (24 Dec 2026): a refusal must happen at the data, not at the publish.
#
#   tools/pre-push-guards.sh                     # check the offers.json this site last built from
#   tools/pre-push-guards.sh /path/offers.json   # check a candidate file (a data-repo checkout)
#
# Exit 0 = every guard is green. Exit 1 = at least one refused; the ids and the reason are printed.
set -u
OFFERS="${1:-}"
# The guards must read origin/main, never a snapshot left on disk (owner's order, 24 Dec 2026): a row fixed on main
# was still being refused here, and every publish attempt paid 10 minutes for a row that no longer existed.
REPO_SLUG="${DATA_REPO:-egypt-offers-feed/egypt-offers-data}"
BRANCH="${DATA_BRANCH:-main}"
fetch_head_offers() {
  local sha tmp
  sha=$(curl -s "https://api.github.com/repos/$REPO_SLUG/commits?sha=$BRANCH&per_page=1" \
    | python3 -c "import sys,json;d=json.load(sys.stdin);print(d[0]['sha'] if isinstance(d,list) and d else '')")
  [ -n "$sha" ] || sha=$(curl -s "https://github.com/$REPO_SLUG/commits/$BRANCH.atom" | grep -o "commit/[0-9a-f]\{40\}" | head -1 | cut -d/ -f2)
  [ -n "$sha" ] || return 1
  tmp="/tmp/pre-push-offers-$sha.json"
  [ -f "$tmp" ] || curl -s -o "$tmp" "https://raw.githubusercontent.com/$REPO_SLUG/$sha/offers.json"
  [ -s "$tmp" ] || return 1
  echo "$tmp"
  echo "pre-push-guards: reading origin/$BRANCH at ${sha:0:8}" >&2
}
if [ -z "$OFFERS" ]; then
  OFFERS=$(fetch_head_offers) || { echo "pre-push-guards: could not read origin/$BRANCH — not checking a stale snapshot"; exit 2; }
fi
ROOT="${AWFAR_ROOT:-$HOME/.awfar}"
cd "$ROOT" || { echo "pre-push-guards: no $ROOT"; exit 2; }
BACKUP=/tmp/pre-push-guards-backup-$$.json
restore() { [ -f "$BACKUP" ] && cp "$BACKUP" "$ROOT/build/data/offers.json" && rm -f "$BACKUP"; }
trap restore EXIT
if [ -n "$OFFERS" ]; then
  [ -f "$OFFERS" ] || { echo "pre-push-guards: no such file $OFFERS"; exit 2; }
  mkdir -p "$ROOT/build/data"
  cp "$ROOT/build/data/offers.json" "$BACKUP" 2>/dev/null || true
  cp "$OFFERS" "$ROOT/build/data/offers.json"
fi
fail=0
run() {
  local name="$1"; shift
  local out rc
  out=$("$@" 2>&1); rc=$?
  if [ $rc -ne 0 ]; then
    echo "── $name: REFUSED"
    printf '%s\n' "$out" | grep -E "^  |^magazines/|refus|anomal|disagree|overlap" | head -20
    fail=1
  else
    echo "── $name: ok"
  fi
}
run store-name-guard    python3 tools/check-store-names.py
run quantity-guard      node scripts/quantity-guard.mjs
run name-size-guard     node scripts/name-size-guard.mjs
run box-overlap-guard   node scripts/box-overlap-guard.mjs
run size-guard          node scripts/size-guard.mjs
run printed-sum-guard   python3 tools/check-printed-sum.py
run unit-anomaly-guard  node scripts/unit-anomaly-guard.mjs
run enddate-span-guard python3 tools/check-enddate-span.py
if [ $fail -eq 0 ]; then echo "pre-push-guards: all guards green"; else echo "pre-push-guards: push would be refused at publish — fix the rows above"; fi
exit $fail
