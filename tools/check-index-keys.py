#!/usr/bin/env python3
"""Pre-commit guard: an index file may not lose keys.

Compares the staged version of each index file with HEAD. If the staged file has
fewer keys/entries than HEAD, the commit stops. offers.json is excluded on
purpose: records are deleted there legitimately (expired offers).

Bypass for a deliberate removal: ALLOW_INDEX_SHRINK=1 git commit ...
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
        d = json.loads(blob)
    except Exception:
        return None
    return len(d)

def show(rev):
    r = subprocess.run(["git", "show", rev], capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else None

def main():
    if os.environ.get("ALLOW_INDEX_SHRINK") == "1":
        return 0
    bad = []
    for path in INDEX_FILES:
        head = count(show("HEAD:" + path))
        staged = count(show(":" + path))
        if head is None or staged is None:
            continue
        if staged < head:
            bad.append((path, head, staged))
    if bad:
        print("BLOCKED: an index file loses keys in this commit.", file=sys.stderr)
        for path, head, staged in bad:
            print(f"  {path}: {head} -> {staged} keys", file=sys.stderr)
        print("Restore the missing keys, or run: ALLOW_INDEX_SHRINK=1 git commit ...", file=sys.stderr)
        return 1
    return 0

if __name__ == "__main__":
    sys.exit(main())
