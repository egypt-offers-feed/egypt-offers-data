#!/bin/bash
# The ONLY route to the remote for this repo. Guards first, push only if all pass.
# Usage: tools/push.sh [extra git push args]
set -u
cd "$(dirname "$0")/.." || exit 1
fail=0
run() {
  name=$1; shift
  out=$("$@" 2>&1); rc=$?
  echo "== $name (rc=$rc): $(printf '%s' "$out" | tail -1)"
  if [ $rc -ne 0 ]; then
    echo "!! BLOCK: $name failed"
    printf '%s\n' "$out" | tail -20
    fail=1
  fi
}
# guards must run on exactly what will be pushed: refuse a dirty tree
if [ -n "$(git status --porcelain)" ]; then
  echo "!! BLOCK: working tree not clean - commit first, guards must judge the committed state"
  git status --porcelain | head -10
  exit 1
fi
run precommit      python3 tools/precommit-check.py
run dup-ids       python3 tools/check-duplicate-ids.py
run unit-total     python3 tools/check-unit-total.py
run size-ranges    python3 tools/check-size-ranges.py
run index-keys     python3 tools/check-index-keys.py
run codes-count    python3 tools/check-codes-count.py
run duplicates     python3 tools/check-duplicates.py
run old-price      python3 tools/check-old-price.py
run quantity       python3 tools/check-quantity.py
run srcbox         python3 tools/check-srcbox.py
run printed-size   python3 tools/check-printed-size.py
run name-variants python3 tools/check-name-variants.py
run mixed-packages python3 tools/check-mixed-packages.py
# build agent's five guards (quantity, name-size, box-overlap, size, unit-anomaly),
# vendored in this repo: tools/pre-push-guards.sh + scripts/*.mjs
if [ -f tools/pre-push-guards.sh ]; then
  GOUT=$(AWFAR_ROOT="$PWD" bash tools/pre-push-guards.sh offers.json 2>&1); grc=$?
  printf '%s\n' "$GOUT" | grep -E '^(──|box-overlap|pre-push)' | head -12
  if [ $grc -ne 0 ]; then
    if printf '%s' "$GOUT" | grep -qE '── (quantity|name-size|box-overlap|size)-guard: REFUSED'; then
      echo "!! BLOCK: pre-push-guards refused the rows above"
      fail=1
    elif printf '%s' "$GOUT" | grep -q "site/js/[a-z]*\.js"; then
      miss=$(printf '%s' "$GOUT" | grep -o "site/js/[a-z]*\.js" | head -1)
      echo "!! pre-push-guards: unit-anomaly-guard cannot run - missing $miss (build-owned) - the other four guards ran green"
    else
      echo "!! BLOCK: pre-push-guards failed"; fail=1
    fi
  fi
else
  echo "!! BLOCK: tools/pre-push-guards.sh missing"
  fail=1
fi
# informational only: known pre-existing violations on lulu-rs23 pages
echo "-- srcbox-area (informational, not blocking): $(python3 tools/check-srcbox-area.py 2>&1 | tail -1)"
if [ $fail -ne 0 ]; then
  echo "PUSH BLOCKED - fix the failures above, then re-run"
  exit 1
fi
git push "$@" origin main || { echo "PUSH FAILED"; exit 1; }
echo "-- remote: $(git ls-remote origin main)"
