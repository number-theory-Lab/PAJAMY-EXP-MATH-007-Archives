#!/usr/bin/env python3
"""Reconstruct n=25 boundary assignments and compare them with NO99's 136 records.

Inputs:
  1. user-supplied 25.dat coordinate file
  2. author-hosted '25' rank/binary-string listing

All combinatorial operations are exact. This verifies the 136 listed
representatives against the coordinate-derived D4 boundary-assignment family;
it does NOT reproduce the elimination of the 75,112,674 original combinations.
"""
from __future__ import annotations

import argparse
from fractions import Fraction
from math import comb
from pathlib import Path
import sys

EXPECTED_BITS = 36
EXPECTED_ONES = 25
EXPECTED_LISTED_ROWS = 136
EXPECTED_FOOTER = 75_112_674
EXPECTED_FIRST_RANK = 397_525_108
EXPECTED_FIRST_BITS = "111011111011111011000000111011111011"


def parse_coordinates(path: Path):
    lines = path.read_text(encoding="ascii").splitlines()
    if not lines:
        raise ValueError("empty coordinate file")
    n = int(lines[0].strip())
    points = []
    for line_no, line in enumerate(lines[1:], start=2):
        fields = line.split()
        if len(fields) != 2:
            raise ValueError(f"coordinate line {line_no}: expected x y")
        points.append((Fraction(fields[0]), Fraction(fields[1])))
    if n != len(points):
        raise ValueError(f"coordinate header says {n}, found {len(points)} rows")
    if n != EXPECTED_ONES or len(set(points)) != n:
        raise ValueError("coordinate data must contain 25 distinct points")
    expected = {
        (Fraction(i, 4), Fraction(j, 4))
        for i in range(5) for j in range(5)
    }
    if set(points) != expected:
        raise ValueError("coordinate set is not the complete 5x5 quarter-grid")
    return points


def inverse_lex_rank(bits: str) -> int:
    positions = [i for i, bit in enumerate(bits) if bit == "1"]
    if len(bits) != EXPECTED_BITS or len(positions) != EXPECTED_ONES:
        raise ValueError("rank input must be a 36-bit string with 25 ones")
    return sum(comb(i, j) for j, i in enumerate(positions, start=1))


def parse_author_listing(path: Path):
    lines = [line.strip() for line in path.read_text(encoding="ascii").splitlines()
             if line.strip()]
    if not lines:
        raise ValueError("empty rank/string listing")
    footer_fields = lines[-1].split()
    if len(footer_fields) != 1 or not footer_fields[0].isdigit():
        raise ValueError("missing integer footer on final non-empty line")
    footer = int(footer_fields[0])

    rows = {}
    ranks_seen = set()
    rank_order = []
    for line_no, line in enumerate(lines[:-1], start=1):
        fields = line.split()
        if len(fields) != 2 or not fields[0].isdigit():
            raise ValueError(f"listing line {line_no}: expected rank and binary string")
        rank = int(fields[0])
        bits = fields[1]
        if len(bits) != EXPECTED_BITS or set(bits) - {"0", "1"}:
            raise ValueError(f"listing line {line_no}: invalid binary string")
        if bits.count("1") != EXPECTED_ONES:
            raise ValueError(f"listing line {line_no}: expected 25 one-bits")
        if bits in rows or rank in ranks_seen:
            raise ValueError(f"listing line {line_no}: duplicate rank or bit string")
        if inverse_lex_rank(bits) != rank:
            raise ValueError(f"listing line {line_no}: rank/string mismatch")
        rows[bits] = rank
        ranks_seen.add(rank)
        rank_order.append(rank)

    if len(rows) != EXPECTED_LISTED_ROWS:
        raise ValueError(f"expected 136 listing records, found {len(rows)}")
    if footer != EXPECTED_FOOTER:
        raise ValueError(f"expected footer {EXPECTED_FOOTER}, found {footer}")
    if rank_order != sorted(rank_order):
        raise ValueError("listing rank values are not sorted increasingly")
    return rows, footer


def tile_candidates(value: Fraction):
    # 6x6 equal tiling: of the quarter-grid coordinates, 1/2 is the
    # only internal tile boundary. A boundary point may be assigned to
    # either adjacent tile for a representative combination.
    mapping = {
        Fraction(0): (0,),
        Fraction(1, 4): (1,),
        Fraction(1, 2): (2, 3),
        Fraction(3, 4): (4,),
        Fraction(1): (5,),
    }
    if value not in mapping:
        raise ValueError(f"unexpected coordinate level {value}")
    return mapping[value]


def make_tile_assignments(points):
    """Generate every way to assign each point to one incident 6x6 tile."""
    point_options = []
    for x, y in points:
        options = tuple((col, row)
                        for col in tile_candidates(x)
                        for row in tile_candidates(y))
        point_options.append(options)

    ambiguous = sum(len(opts) > 1 for opts in point_options)
    assignments = set()

    def visit(index, selected):
        if index == len(point_options):
            if len(selected) != len(points):
                raise ValueError("two points were assigned to the same tile")
            assignments.add(frozenset(selected))
            return
        for tile in point_options[index]:
            if tile in selected:
                continue
            selected.add(tile)
            visit(index + 1, selected)
            selected.remove(tile)

    visit(0, set())
    return assignments, ambiguous


def transform_tile(tile, symmetry: int):
    x, y = tile
    transforms = (
        (x, y),          # identity
        (5 - y, x),      # rotate 90 degrees
        (5 - x, 5 - y),  # rotate 180 degrees
        (y, 5 - x),      # rotate 270 degrees
        (5 - x, y),      # reflect vertical axis
        (x, 5 - y),      # reflect horizontal axis
        (y, x),          # reflect main diagonal
        (5 - y, 5 - x),  # reflect anti-diagonal
    )
    return transforms[symmetry]


def bitstring_from_tiles(tiles) -> str:
    bits = ["0"] * 36
    for x, y in tiles:
        index = y * 6 + x
        if bits[index] == "1":
            raise ValueError("duplicate selected tile")
        bits[index] = "1"
    return "".join(bits)


def canonical_representatives(assignments):
    canonical = {}
    fixed = [0] * 8
    for assignment in assignments:
        transformed = []
        for symmetry in range(8):
            image = frozenset(transform_tile(tile, symmetry) for tile in assignment)
            if image == assignment:
                fixed[symmetry] += 1
            bits = bitstring_from_tiles(image)
            transformed.append((inverse_lex_rank(bits), bits))
        rank, bits = min(transformed)
        canonical[bits] = rank
    return canonical, fixed


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("coordinates", type=Path)
    parser.add_argument("author_listing", type=Path)
    args = parser.parse_args()

    try:
        points = parse_coordinates(args.coordinates)
        listed, footer = parse_author_listing(args.author_listing)
        assignments, ambiguous = make_tile_assignments(points)
        canonical, fixed = canonical_representatives(assignments)
    except (OSError, ValueError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 2

    missing = set(canonical) - set(listed)
    extra = set(listed) - set(canonical)
    rank_mismatches = {
        bits: (canonical[bits], listed[bits])
        for bits in set(canonical) & set(listed)
        if canonical[bits] != listed[bits]
    }
    fixed_sum = sum(fixed)
    burnside_orbits = fixed_sum // 8 if fixed_sum % 8 == 0 else None

    lower_bits = bitstring_from_tiles({
        (tile_candidates(x)[0], tile_candidates(y)[0])
        for x, y in points
    })
    lower_rank = inverse_lex_rank(lower_bits)

    print(f"Coordinate points: {len(points)}")
    print(f"Boundary-ambiguous points: {ambiguous}")
    print(f"Distinct tile assignments generated: {len(assignments)}")
    print(f"D4 fixed-assignment counts (id, r90, r180, r270, v, h, d, ad): {fixed}")
    print(f"Burnside fixed-point sum: {fixed_sum}")
    print(f"D4 orbit count by Burnside: {burnside_orbits}")
    print(f"Canonical representatives generated: {len(canonical)}")
    print(f"Author listing records: {len(listed)}")
    print(f"Author footer: {footer}")
    print(f"Canonical records missing from author listing: {len(missing)}")
    print(f"Extra author records outside canonical family: {len(extra)}")
    print(f"Rank mismatches among common records: {len(rank_mismatches)}")
    print(f"Lower-index representative bit string: {lower_bits}")
    print(f"Lower-index representative rank: {lower_rank}")

    if lower_bits != EXPECTED_FIRST_BITS or lower_rank != EXPECTED_FIRST_RANK:
        print("FAIL: lower-index representative does not match p.456 n=25 row")
        return 1
    if len(assignments) != 1024 or ambiguous != 9:
        print("FAIL: unexpected boundary-assignment family size")
        return 1
    if burnside_orbits != 136 or len(canonical) != 136:
        print("FAIL: D4 orbit count is not 136")
        return 1
    if missing or extra or rank_mismatches:
        print("FAIL: author list does not exactly match the canonical family")
        return 1

    print("\nPASS: the 136 author records are exactly the 136 D4-canonical")
    print("representatives of the coordinate-derived boundary-assignment family.")
    print(
        "LIMIT: this reconstructs the surviving optimal-combination family "
        "from the known packing; it does NOT reproduce the elimination of "
        "75,112,674 initial combinations."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
