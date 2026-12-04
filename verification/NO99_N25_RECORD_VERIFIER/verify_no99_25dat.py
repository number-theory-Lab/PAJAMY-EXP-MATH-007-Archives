#!/usr/bin/env python3
"""Exact verifier for a 25-point coordinate witness in the unit square.

Uses Fraction arithmetic and checks only the supplied coordinate witness;
it does not reproduce the NO99 elimination search or global proof.
"""
from __future__ import annotations

import argparse
from fractions import Fraction
from itertools import combinations
from math import isqrt
from pathlib import Path
import hashlib
import sys

EXPECTED_N = 25
EXPECTED_MIN_DISTANCE_SQUARED = Fraction(1, 16)
EXPECTED_GRID = {
    (Fraction(i, 4), Fraction(j, 4))
    for i in range(5)
    for j in range(5)
}


def exact_sqrt(value: Fraction) -> Fraction | None:
    """Return an exact rational square root, or None if it is irrational."""
    if value < 0:
        return None
    numerator = isqrt(value.numerator)
    denominator = isqrt(value.denominator)
    if numerator * numerator == value.numerator and denominator * denominator == value.denominator:
        return Fraction(numerator, denominator)
    return None


def parse_points(path: Path):
    raw = path.read_bytes()
    try:
        lines = raw.decode("ascii").splitlines()
    except UnicodeDecodeError as exc:
        raise ValueError("input is not ASCII text") from exc
    if not lines:
        raise ValueError("empty input")
    try:
        n = int(lines[0].strip())
    except ValueError as exc:
        raise ValueError("first line must be an integer point count") from exc

    points = []
    for line_no, line in enumerate(lines[1:], start=2):
        fields = line.split()
        if len(fields) != 2:
            raise ValueError(f"line {line_no}: expected exactly two coordinates")
        try:
            x, y = map(Fraction, fields)
        except (ValueError, ZeroDivisionError) as exc:
            raise ValueError(f"line {line_no}: invalid coordinate") from exc
        points.append((x, y))

    if n != len(points):
        raise ValueError(f"header says {n} points but {len(points)} coordinate rows found")
    return raw, n, points


def verify(path: Path) -> int:
    try:
        raw, n, points = parse_points(path)
    except (OSError, ValueError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 2

    errors = []
    if n != EXPECTED_N:
        errors.append(f"expected n={EXPECTED_N}, found n={n}")
    if len(set(points)) != len(points):
        errors.append("duplicate coordinates found")
    if any(not (0 <= x <= 1 and 0 <= y <= 1) for x, y in points):
        errors.append("one or more points lie outside the unit square")

    pair_distances = [
        ((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2, i, j)
        for (i, p), (j, q) in combinations(enumerate(points), 2)
    ]
    min_d2 = min((record[0] for record in pair_distances), default=None)
    min_d = exact_sqrt(min_d2) if min_d2 is not None else None
    min_pair_count = sum(record[0] == min_d2 for record in pair_distances)

    if len(pair_distances) != n * (n - 1) // 2:
        errors.append("unexpected number of unordered pairs")
    if min_d2 is None or min_d2 < EXPECTED_MIN_DISTANCE_SQUARED:
        errors.append(f"minimum squared distance {min_d2} is below 1/16")

    all_quarter_grid = all(
        (x * 4).denominator == 1 and (y * 4).denominator == 1
        for x, y in points
    )
    full_grid = set(points) == EXPECTED_GRID

    # For point spread d=1/4, NO99's correspondence gives circle radius
    # r=d/(2d+2)=1/10. The affine map shrinks [0,1]^2 to [r,1-r]^2.
    d = Fraction(1, 4)
    radius = d / (2 * d + 2)
    mapped = [
        (radius + (1 - 2 * radius) * x,
         radius + (1 - 2 * radius) * y)
        for x, y in points
    ]
    mapped_d2 = min(
        ((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2
         for p, q in combinations(mapped, 2)),
        default=None
    )
    mapped_d = exact_sqrt(mapped_d2) if mapped_d2 is not None else None
    centers_inside = all(
        radius <= x <= 1 - radius and radius <= y <= 1 - radius
        for x, y in mapped
    )
    circle_nonoverlap = mapped_d2 is not None and mapped_d2 >= (2 * radius) ** 2

    if not all_quarter_grid:
        errors.append("not all points lie on the quarter grid")
    if not full_grid:
        errors.append("point set is not exactly the full 5x5 quarter-grid")
    if not centers_inside:
        errors.append("mapped circle centres violate boundary margins")
    if not circle_nonoverlap:
        errors.append("mapped circles are not pairwise non-overlapping")

    print(f"Input: {path}")
    print(f"Bytes: {len(raw)}")
    print(f"SHA-256: {hashlib.sha256(raw).hexdigest()}")
    print(f"Points: {n}; unique: {len(set(points))}")
    print(f"Unordered pairs checked: {len(pair_distances)}")
    print(f"Minimum squared point distance: {min_d2}")
    print(f"Minimum point distance: {min_d if min_d is not None else 'not a rational square root'}")
    print(f"Pairs attaining minimum: {min_pair_count}")
    print(f"All points inside unit square: {all(0 <= x <= 1 and 0 <= y <= 1 for x, y in points)}")
    print(f"All points on quarter grid: {all_quarter_grid}")
    print(f"Exactly the full 5x5 quarter-grid: {full_grid}")
    print(f"Circle radius via NO99 correspondence: {radius}")
    print(f"Mapped minimum centre distance: {mapped_d}")
    print(f"Mapped centres inside [r,1-r]^2: {centers_inside}")
    print(f"Mapped circles pairwise non-overlapping: {circle_nonoverlap}")

    if errors:
        print("\nFAIL")
        for error in errors:
            print(f"- {error}")
        return 1

    print("\nPASS: exact coordinate-witness checks succeeded.")
    print(
        "LIMIT: this validates the supplied 25-point witness, not the global "
        "upper bound, the 136-combination list, or the NO99 search."
    )
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    return verify(parser.parse_args().input)


if __name__ == "__main__":
    raise SystemExit(main())
