#!/usr/bin/env python3
"""Source-grounded tests for NO99's inverse-lexicographic rank convention."""
from verify_no99_n25_records import (
    colex_combinadic_rank,
    colex_combinadic_unrank,
)


def test_published_3x3_example() -> None:
    # NO99 §3: in a 3x3 tiling, 111101111 has rank 4.
    assert colex_combinadic_rank("111101111") == 4


def test_author_listing_first_record_round_trip() -> None:
    # Author-hosted n=25 listing, first record.
    bits = "111011111011111011000000111011111011"
    rank = 397_525_108
    assert len(bits) == 36
    assert bits.count("1") == 25
    assert colex_combinadic_rank(bits) == rank
    assert colex_combinadic_unrank(36, 25, rank) == bits


def test_invalid_rank_rejected() -> None:
    try:
        colex_combinadic_unrank(36, 25, 600_805_296)
    except ValueError:
        return
    raise AssertionError("out-of-range rank should be rejected")


if __name__ == "__main__":
    test_published_3x3_example()
    test_author_listing_first_record_round_trip()
    test_invalid_rank_rejected()
    print("PASS: rank/unrank source-grounded tests")
