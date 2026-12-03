#!/usr/bin/env python3
"""Verify the author-hosted n=25 rank/bit-string listing.

This checks record consistency only. It does not rerun the circle-packing
candidate-generation or elimination computation.
"""
from __future__ import annotations

import argparse
from collections import Counter
from math import comb
from pathlib import Path
import re
import sys

EXPECTED_RECORDS = 136
EXPECTED_FOOTER = 75_112_674
EXPECTED_BITS = 36
EXPECTED_ONES = 25
EXPECTED_FIRST_RANK = 397_525_108
EXPECTED_LAST_RANK = 401_151_969


def colex_combinadic_rank(bits: str) -> int:
    """Return sum(C(i_j, j)) for zero-based positions i_j of the 1-bits."""
    positions = [i for i, bit in enumerate(bits) if bit == "1"]
    return sum(comb(i, j) for j, i in enumerate(positions, start=1))


def verify(path: Path) -> int:
    try:
        content = path.read_text(encoding="ascii")
    except (OSError, UnicodeError) as exc:
        print(f"ERROR: cannot read ASCII input: {exc}", file=sys.stderr)
        return 2

    lines = content.splitlines()
    nonempty = [(n, line.strip()) for n, line in enumerate(lines, start=1) if line.strip()]
    last_nonempty_line = nonempty[-1][0] if nonempty else None

    rows: list[tuple[int, str, int, int]] = []
    footer = None
    footer_line = None
    errors: list[str] = []

    for line_number, raw_line in enumerate(lines, start=1):
        line = raw_line.strip()
        if not line:
            continue
        fields = line.split()
        if len(fields) == 1 and re.fullmatch(r"\d+", fields[0]):
            if footer is not None:
                errors.append(f"line {line_number}: duplicate footer")
            else:
                footer = int(fields[0])
                footer_line = line_number
            continue
        if (
            len(fields) != 2
            or not re.fullmatch(r"\d+", fields[0])
            or not re.fullmatch(r"[01]+", fields[1])
        ):
            errors.append(
                f"line {line_number}: expected a decimal rank and a binary string"
            )
            continue
        rank = int(fields[0])
        bits = fields[1]
        rows.append((rank, bits, line_number, colex_combinadic_rank(bits)))

    if footer is None:
        errors.append("missing final single-integer footer")
    elif footer_line != last_nonempty_line:
        errors.append("the footer is not the last non-empty line")
    if len(rows) != EXPECTED_RECORDS:
        errors.append(
            f"record count: expected {EXPECTED_RECORDS}, received {len(rows)}"
        )
    if footer is not None and footer != EXPECTED_FOOTER:
        errors.append(
            f"footer: expected {EXPECTED_FOOTER}, received {footer}"
        )

    rank_counts = Counter(row[0] for row in rows)
    bit_counts = Counter(row[1] for row in rows)
    duplicate_ranks = sorted(rank for rank, count in rank_counts.items() if count > 1)
    duplicate_bits = [bits for bits, count in bit_counts.items() if count > 1]

    if duplicate_ranks:
        errors.append(f"duplicate ranks: {duplicate_ranks}")
    if duplicate_bits:
        errors.append(f"duplicate binary strings: {len(duplicate_bits)}")

    for rank, bits, line_number, calculated_rank in rows:
        if len(bits) != EXPECTED_BITS:
            errors.append(
                f"line {line_number}: expected {EXPECTED_BITS} bits, received {len(bits)}"
            )
        if bits.count("1") != EXPECTED_ONES:
            errors.append(
                f"line {line_number}: expected {EXPECTED_ONES} one-bits, "
                f"received {bits.count('1')}"
            )
        if rank != calculated_rank:
            errors.append(
                f"line {line_number}: rank mismatch: printed={rank}, "
                f"calculated={calculated_rank}"
            )

    ranks = [row[0] for row in rows]
    if any(a >= b for a, b in zip(ranks, ranks[1:])):
        errors.append("rank column is not strictly increasing")
    if rows and ranks[0] != EXPECTED_FIRST_RANK:
        errors.append(
            f"first rank: expected {EXPECTED_FIRST_RANK}, received {ranks[0]}"
        )
    if rows and ranks[-1] != EXPECTED_LAST_RANK:
        errors.append(
            f"last rank: expected {EXPECTED_LAST_RANK}, received {ranks[-1]}"
        )

    rank_matches = all(row[0] == row[3] for row in rows)
    print(f"Input: {path}")
    print(f"Records: {len(rows)} (expected {EXPECTED_RECORDS})")
    print(f"Bit lengths: {dict(Counter(len(row[1]) for row in rows))}")
    print(f"One-bit counts: {dict(Counter(row[1].count('1') for row in rows))}")
    print(f"Unique ranks: {len(rank_counts)} / {len(rows)}")
    print(f"Unique bit strings: {len(bit_counts)} / {len(rows)}")
    print(f"All ranks match colex combinadic formula: {rank_matches}")
    print(f"First/last ranks: {ranks[0] if rows else 'N/A'} / "
          f"{ranks[-1] if rows else 'N/A'}")
    print(f"Footer: {footer}")

    if errors:
        print("\nFAIL")
        for error in errors:
            print(f"- {error}")
        return 1

    print("\nPASS: all record-level checks succeeded.")
    print(
        "LIMIT: this is not a reproduction of the 75,112,674-combination "
        "search and does not prove that this list is exhaustive."
    )
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "input",
        nargs="?",
        type=Path,
        default=Path(__file__).with_name("NO99_25_records.txt"),
        help="a copy of the author-hosted text file named 25",
    )
    return verify(parser.parse_args().input)


if __name__ == "__main__":
    raise SystemExit(main())
