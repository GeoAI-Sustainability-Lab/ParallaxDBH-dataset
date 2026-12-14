# -*- coding: utf-8 -*-
"""Check the photographs of an unpacked ParallaxDBH release against metadata/photos.csv (presence, size and SHA-256).

Usage:
    python verify_release.py RELEASE_DIR [--independent]
RELEASE_DIR holds metadata/ and images/. With --independent the edited copies (column duplicate_of not empty) are not expected,
for users who keep only the independent captures."""
import csv, hashlib, os, sys


def main():
    root = sys.argv[1]
    independent = "--independent" in sys.argv[2:]
    rows = list(csv.DictReader(open(os.path.join(root, "metadata", "photos.csv"), encoding="utf-8")))
    if independent:
        rows = [r for r in rows if not r["duplicate_of"]]
    missing, bad = [], []
    for i, r in enumerate(rows, 1):
        p = os.path.join(root, r["path"])
        if not os.path.exists(p):
            missing.append(r["path"])
            continue
        h = hashlib.sha256()
        with open(p, "rb") as fh:
            for chunk in iter(lambda: fh.read(1 << 22), b""):
                h.update(chunk)
        if os.path.getsize(p) != int(r["bytes"]) or h.hexdigest() != r["sha256"]:
            bad.append(r["path"])
        if i % 500 == 0:
            print(f"{i}/{len(rows)} checked", flush=True)
    print(f"expected {len(rows)}, missing {len(missing)}, mismatched {len(bad)}")
    for p in missing[:20] + bad[:20]:
        print("  ", p)
    sys.exit(1 if missing or bad else 0)


if __name__ == "__main__":
    main()
