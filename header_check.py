"""Check the first CSV record against a reference header."""
import argparse
import csv
import sys
from collections import Counter


def header(path):
    with open(path, encoding="utf-8-sig", newline="") as source:
        fields = next(csv.reader(source, strict=True), [])
    if not fields or any(not f.strip() for f in fields):
        raise ValueError(f"{path}: empty header or blank column")
    duplicates = [f for f, n in Counter(fields).items() if n > 1]
    if duplicates:
        raise ValueError(f"{path}: duplicate columns {duplicates!r}")
    return fields


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reference")
    parser.add_argument("incoming")
    args = parser.parse_args(argv)
    try:
        expected, actual = header(args.reference), header(args.incoming)
    except (OSError, ValueError, csv.Error) as error:
        print(error, file=sys.stderr)
        return 2
    if expected == actual:
        print("Headers match")
        return 0
    missing = sorted(set(expected) - set(actual))
    added = sorted(set(actual) - set(expected))
    if missing or added:
        print(f"Missing: {missing!r}  Added: {added!r}")
    else:
        print("Column order changed")
    return 1


if __name__ == "__main__":
    sys.exit(main())
