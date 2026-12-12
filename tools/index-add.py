#!/usr/bin/env python3
"""Add or change one key in an index file without ever dropping another.

Why: an index file (magazines/index.json, photos.json, stores.json ...) was twice
rewritten from a snapshot built outside the repo, and keys disappeared silently.
A stale copy is easy to paste over the real file; this tool makes that impossible
because it only ever reads the repo's current file and changes the one key you
name.

Usage
  python3 tools/index-add.py magazines/index.json "store/slug" '{"pages": 8, "dir": "magazines/store/slug"}'
  python3 tools/index-add.py photos.json othaim-abc123 "photos/othaim-abc123.webp" --update
  python3 tools/index-add.py magazines/index.json "store/slug" '{"pages": 1, "dir": "..."}' --before "other/key"

Refuses when:
  * the key already exists and --update was not given
  * the result would lose any existing key (never expected, checked anyway)
  * the value is not valid JSON
"""
import argparse, json, os, sys
from collections import OrderedDict

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("key")
    ap.add_argument("value", help="JSON for the value, e.g. '{\"pages\": 8, \"dir\": \"...\"}'")
    ap.add_argument("--update", action="store_true", help="allow replacing an existing key")
    ap.add_argument("--before", help="insert before this existing key instead of appending")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()

    if not os.path.exists(a.file):
        print("no such file: %s" % a.file, file=sys.stderr)
        return 1
    try:
        value = json.loads(a.value)
    except Exception as e:
        print("value is not valid JSON: %s" % e, file=sys.stderr)
        return 1

    with open(a.file, encoding="utf-8") as f:
        cur = json.load(f, object_pairs_hook=OrderedDict)
    if not isinstance(cur, dict):
        print("%s is not a JSON object of keys" % a.file, file=sys.stderr)
        return 1

    exists = a.key in cur
    if exists and not a.update:
        print("key already exists: %s (pass --update to change it)" % a.key, file=sys.stderr)
        return 1

    new = OrderedDict()
    inserted = False
    for k, v in cur.items():
        if a.before and k == a.before and not inserted:
            new[a.key] = value
            inserted = True
        if k == a.key:
            new[k] = value          # in-place change keeps the original position
        else:
            new[k] = v
    if not inserted and a.before:
        print("--before key not found: %s" % a.before, file=sys.stderr)
        return 1
    if not inserted and not exists:
        new[a.key] = value

    lost = sorted(set(cur) - set(new))
    if lost:
        print("REFUSED: this would drop %d key(s): %s" % (len(lost), ", ".join(lost[:10])), file=sys.stderr)
        return 1

    print("%s: %d -> %d keys%s" % (a.file, len(cur), len(new),
          "" if exists else " (+%s)" % a.key))
    if a.dry_run:
        print("dry run, nothing written")
        return 0
    with open(a.file, "w", encoding="utf-8") as f:
        f.write(json.dumps(new, ensure_ascii=False, indent=1))
    print("written")
    return 0

if __name__ == "__main__":
    sys.exit(main())
