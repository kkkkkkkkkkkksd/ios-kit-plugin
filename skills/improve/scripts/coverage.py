"""Count reviewed edit iterations in a private UTF-8 TSV ledger."""

import argparse
import csv
from collections import Counter
from decimal import Decimal
from pathlib import Path


def summarize(rows):
    seen = set()
    counts = Counter()
    for number, row in enumerate(rows, start=2):
        identifier = (row.get("id") or "").strip()
        status = row.get("status")
        if not identifier or identifier in seen:
            raise ValueError(f"line {number}: missing or duplicate id {identifier!r}")
        if status not in {"full", "partial", "unexamined"}:
            raise ValueError(f"line {number}: unknown status {status!r}")
        seen.add(identifier)
        counts[status] += 1
    total = len(seen)
    inspected = counts["full"] + counts["partial"]

    def fraction(numerator):
        if not total:
            return "0/0 (n/a)"
        return f"{numerator}/{total} ({Decimal(numerator) * 100 / total:.1f}%)"

    return (f"Inspected: {fraction(inspected)}\n"
            f"Fully evidenced: {fraction(counts['full'])}\n"
            f"Partial: {counts['partial']}; unexamined: {counts['unexamined']}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ledger", type=Path)
    args = parser.parse_args()
    with args.ledger.open(encoding="utf-8-sig", newline="") as stream:
        rows = csv.DictReader(stream, delimiter="\t")
        if not {"id", "status"}.issubset(rows.fieldnames or ()):
            parser.error("expected TSV header with id and status")
        try:
            print(summarize(rows))
        except ValueError as error:
            parser.error(str(error))


if __name__ == "__main__":
    main()
