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
run precommit      python3 tools/precommit-check.py
run unit-total     python3 tools/check-unit-total.py
run size-ranges    python3 tools/check-size-ranges.py
run index-keys     python3 tools/check-index-keys.py
run duplicates     python3 tools/check-duplicates.py
run old-price      python3 tools/check-old-price.py
run quantity       python3 tools/check-quantity.py
run srcbox         python3 tools/check-srcbox.py
run printed-size   python3 tools/check-printed-size.py
# build agent's five guards (quantity, name-size, box-overlap, size, unit-anomaly)
GUARDS="${PRE_PUSH_GUARDS:-$HOME/.awfar/tools/pre-push-guards.sh}"
if [ -f "$GUARDS" ]; then
  run pre-push-guards bash "$GUARDS" offers.json
else
  echo "== pre-push-guards: SKIPPED - not installed at $GUARDS"
fi
# informational only: known pre-existing violations on lulu-rs23 pages
echo "-- srcbox-area (informational, not blocking): $(python3 tools/check-srcbox-area.py 2>&1 | tail -1)"
if [ $fail -ne 0 ]; then
  echo "PUSH BLOCKED - fix the failures above, then re-run"
  exit 1
fi
git push "$@" origin main || { echo "PUSH FAILED"; exit 1; }
echo "-- remote: $(git ls-remote origin main)"
