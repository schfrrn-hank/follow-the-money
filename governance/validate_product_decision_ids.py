#!/usr/bin/env python3
"""Validate unique, exhaustive Product Decision identities in the operative register."""

from collections import Counter
from pathlib import Path
import re
import sys


REPO = Path(__file__).resolve().parents[1]
REGISTER = REPO / "governance" / "PRODUCT_DECISIONS.md"
HEADING = re.compile(r"^## (P-(\d+)) — (.+)$", re.MULTILINE)

EXPECTED_TITLES = {
    "P-12": "Economic Reconstruction operationalisation",
    "P-13": "Leg-level Nature Relationship classification",
    "P-14": "Designated-allocation antecedent test",
    "P-19": "Positive B2.4 Mechanism inapplicability and class/path-specific R1",
    "P-20": "Mechanisms as first-class OSTROM records",
    "P-21": "Batch-1 `F-03` blind re-encode stands; prospective Blind Reader isolation requirements",
    "P-22": "K-3: the Batch-1 record of encoding is a new adjudicated encoding by a non-reader integration owner",
    "P-23": "Post-`F-03` Batch-1 governance and provenance",
}


def main() -> int:
    entries = [(decision_id, int(number), title) for decision_id, number, title in HEADING.findall(REGISTER.read_text(encoding="utf-8"))]
    counts = Counter(decision_id for decision_id, _, _ in entries)
    failures = []

    duplicates = {decision_id: count for decision_id, count in counts.items() if count != 1}
    if duplicates:
        failures.append(f"duplicate/non-singleton IDs: {duplicates}")

    numbers = [number for _, number, _ in entries]
    expected_numbers = list(range(1, 24))
    if numbers != expected_numbers:
        failures.append(f"register order/range {numbers} != {expected_numbers}")

    titles = {decision_id: title for decision_id, _, title in entries}
    for decision_id, expected_title in EXPECTED_TITLES.items():
        if titles.get(decision_id) != expected_title:
            failures.append(f"{decision_id}: {titles.get(decision_id)!r} != {expected_title!r}")

    if failures:
        for failure in failures:
            print(f"FAIL: {failure}")
        return 1

    print("Product Decision ID uniqueness: PASS")
    print("Product Decisions: 23 (P-01 through P-23, each exactly once)")
    print("Corrected identities: P-19/P-20/P-21/P-22/P-23 PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
