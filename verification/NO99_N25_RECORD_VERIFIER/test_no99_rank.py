#!/usr/bin/env python3
"""Small source-grounded tests for the NO99 rank convention."""
from verify_no99_n25_records import colex_combinadic_rank


def test_published_3x3_example() -> None:
    # NO99 §3: in a 3x3 tiling, 111101111 has rank 4.
    assert colex_combinadic_rank("111101111") == 4


def test_author_listing_first_record() -> None:
    # Author-hosted n=25 listing, first record.
    bits = "111011111011111011000000111011111011"
    assert len(bits) == 36
    assert bits.count("1") == 25
    assert colex_combinadic_rank(bits) == 397_525_108


if __name__ == "__main__":
    test_published_3x3_example()
    test_author_listing_first_record()
    print("PASS: rank-convention unit tests")
