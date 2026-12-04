NO99 n=25 rank/bit-string verifier

This folder contains a verifier, a frozen text snapshot of the author-hosted
plain-text listing named "25", and a small unit test for the rank convention.

Run the source-grounded rank tests:
  python test_no99_rank.py  # includes the paper's 3x3 example and n=25 round trip

Run the 136-record audit:
  python verify_no99_n25_records.py

Or point the verifier at a fresh copy downloaded from the author's page:
  python verify_no99_n25_records.py /path/to/25

Checks:
- exactly 136 rank/binary-string records and the final integer footer;
- 36 bits per string and Hamming weight 25;
- no duplicate decimal ranks or binary strings;
- strictly increasing rank order;
- each printed rank equals the inverse-lexicographic/colex combinadic rank
  sum_j binomial(i_j, j), where i_j are zero-based positions of the 1-bits;
- independently unranking each printed rank recovers its exact 36-bit string;
- first rank 397525108, last rank 401151969, footer 75112674.

The rank-convention test includes the explicit example in NO99 §3: for a 3x3
tiling, the binary string 111101111 has rank 4.

Provenance:
The snapshot was transcribed from the author-hosted plain-text page
https://users.aalto.fi/~pat/old/square/25 as exposed by the web reader on
2026-12-03. It is the "25" listing, not the separate 25.dat file.
SHA-256: aadcb8d297e6e1da84d3be5cb2ce1986e8b8890313c035cbca684dc7cdea5d87

Important cross-source caution:
The machine-extracted text of the n=25 example in the journal Appendix gives
rank 397525108 with a binary string that appears to have 38 bits and 26 ones.
The first record in the author-hosted 25 listing has that same rank but has 36
bits and 25 ones. This discrepancy is unresolved pending visual inspection of
the original journal page. Do not treat it as a confirmed author error or
assume the text extraction is faithful to the printed glyphs.

Scope:
A successful run validates the internal consistency of the frozen author
listing only. It does not reproduce the authors' 75,112,674-combination
search, prove the list is exhaustive, or by itself prove the global theorem.
The separate 25.dat file (listed as 928 bytes in the author's directory) has
not yet been retrieved or audited.


## Coordinate data

The uploaded `25.dat.pac` content and the exact verifier are documented in
[COORDINATE_DATA_README.md](COORDINATE_DATA_README.md). The saved text snapshot
is `25.dat.user_supplied.txt`; it is labelled user-supplied because the direct
remote `25.dat` URL could not be retrieved byte-for-byte. The coordinate
verifier confirms the full 5x5 quarter-grid witness with minimum distance 1/4
using exact rational arithmetic.


## D4 boundary-assignment reconstruction (2026-12-04)

A new exact enumeration reconstructs the n=25 optimal tile-combination family from the uploaded coordinate set. Nine points lie on 6×6 tile boundaries (eight points with two adjacent-tile choices and the centre with four), producing 1024 representative tile assignments. Under D4 symmetry the fixed counts are [1024, 0, 0, 0, 0, 0, 32, 32], so Burnside gives (1024+32+32)/8 = 136 orbits.

The 136 canonical representatives, selected by minimum inverse-lex rank in each orbit, match the author-hosted `25` listing exactly: 0 missing, 0 extra, 0 rank mismatches. One lower/left representative gives `111011111011111011000000111011111011`, rank 397525108.

See [the reconstruction report](../../NO99_N25_BOUNDARY_ORBIT_RECONSTRUCTION_2026-12-04_TH.md), [the Python verifier](verify_no99_n25_boundary_assignments.py), and [the run log](25_boundary_orbit_run_2026-12-04.txt).

This explains and checks the 136-record surviving boundary-assignment family, but does not reproduce the 75,112,674-combination elimination stage or prove its correctness.
