#!/usr/bin/env python3
"""An index file may not lose keys.

Three ways to run it:

  python3 tools/check-index-keys.py                     # pre-commit: staged vs HEAD
  python3 tools/check-index-keys.py --range A..B        # CI: every commit in the range
  python3 tools/check-index-keys.py --selftest          # the comparison itself, in memory

Index files are edited one key at a time (see tools/index-add.py). A merged
snapshot pasted over one of them drops every key it does not carry: that is how
10 magazine declarations vanished in ca541e6 and stayed missing for 11 days.

offers.json is excluded on purpose: records are deleted there legitimately when
offers expire.

Bypass a deliberate removal: ALLOW_INDEX_SHRINK=1 git commit ...
"""
import json, os, subprocess, sys

INDEX_FILES = [
    "magazines/index.json", "photos.json", "stores.json", "sources.json",
    "codes.json", "bank-offers.json", "no-source-records.json",
]

def count(blob):
    if blob is None:
        return None
    try:
        return len(json.loads(blob))
    except Exception:
        return None

def lost_keys(head_blob, staged_blob):
    """Keys present in the older version and gone from the newer one.

    None when either side cannot be read as JSON.
    """
    if head_blob is None or staged_blob is None:
        return None
    try:
        head, staged = json.loads(head_blob), json.loads(staged_blob)
    except Exception:
        return None
    if isinstance(head, dict) and isinstance(staged, dict):
        return sorted(set(head) - set(staged))
    if isinstance(head, list) and isinstance(staged, list):
        if len(staged) < len(head):
            return ["<%d entries dropped>" % (len(head) - len(staged))]
    return None

def show(rev):
    r = subprocess.run(["git", "show", rev], capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else None

def git(*args):
    return subprocess.run(["git"] + list(args), capture_output=True, text=True).stdout.split()

def report(bad, where):
    print("BLOCKED: an index file loses keys %s." % where, file=sys.stderr)
    for path, gone, counts in bad:
        print("  %s: %s -> %s keys" % (path, counts[0], counts[1]), file=sys.stderr)
        for n, k in enumerate(gone[:10], 1):
            print("    - %d of %d: %s" % (n, len(gone), k), file=sys.stderr)
    print("Edit the index one key at a time (tools/index-add.py), or run with "
          "ALLOW_INDEX_SHRINK=1 if the removal is intended.", file=sys.stderr)

def check_staged():
    bad = []
    for path in INDEX_FILES:
        head, staged = count(show("HEAD:" + path)), count(show(":" + path))
        if head is None or staged is None or staged >= head:
            continue
        gone = lost_keys(show("HEAD:" + path), show(":" + path)) or []
        bad.append((path, gone, (head, staged)))
    if bad:
        report(bad, "in this commit")
        return 1
    return 0

def check_range(rng):
    before, _, after = rng.partition("..")
    if not after:
        print("--range wants A..B", file=sys.stderr)
        return 2
    commits = git("rev-list", "--reverse", "%s..%s" % (before, after))
    if not commits:
        print("nothing to check in %s" % rng)
        return 0
    bad = []
    for c in commits:
        parents = git("rev-list", "--parents", "-n", "1", c)[1:]
        if not parents:
            continue
        p = parents[0]
        for path in INDEX_FILES:
            a, b = show("%s:%s" % (p, path)), show("%s:%s" % (c, path))
            gone = lost_keys(a, b)
            if gone:
                bad.append(("%s in %s" % (path, c[:7]), gone, (count(a), count(b))))
    if bad:
        report(bad, "in the pushed range %s" % rng)
        return 1
    print("%d commit(s) in %s: every index file kept its keys" % (len(commits), rng))
    return 0

def selftest():
    head = json.dumps({"a": 1, "b": 2, "c": 3})
    ok = [
        (head, head, []),
        (head, json.dumps({"a": 1, "b": 2, "c": 3, "d": 4}), []),
        (head, json.dumps({"a": 9, "b": 8, "c": 7}), []),
    ]
    for h, s, want in ok:
        got = lost_keys(h, s)
        if got != want:
            print("FAIL: expected %r, got %r" % (want, got))
            return 1
    if lost_keys(head, json.dumps({"a": 1, "b": 2})) != ["c"]:
        print("FAIL: dropped key not reported")
        return 1
    if count(json.dumps({"a": 1})) != 1 or count(None) is not None:
        print("FAIL: count()")
        return 1
    print("selftest ok: a lost key is flagged, an edit that keeps every key passes")
    return 0

def main():
    args = sys.argv[1:]
    if "--selftest" in args:
        return selftest()
    if "--range" in args:
        i = args.index("--range")
        return check_range(args[i + 1])
    if os.environ.get("ALLOW_INDEX_SHRINK") == "1":
        return 0
    return check_staged()

if __name__ == "__main__":
    sys.exit(main())
