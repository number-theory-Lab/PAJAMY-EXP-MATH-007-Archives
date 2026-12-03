NO99 n=25 rank/bit-string verifier

This folder contains a verifier and a frozen text snapshot of the author-hosted
plain-text listing named "25".

Run:
  python verify_no99_n25_records.py

Or point it at a fresh copy downloaded from the author's page:
  python verify_no99_n25_records.py /path/to/25

Checks:
- exactly 136 rank/binary-string records and the final integer footer;
- 36 bits per string and Hamming weight 25;
- no duplicate decimal ranks or binary strings;
- strictly increasing rank order;
- each printed rank equals the colex combinadic rank
  sum_j binomial(i_j, j), where i_j are zero-based positions of the 1-bits;
- first rank 397525108, last rank 401151969, footer 75112674.

Provenance:
The snapshot was transcribed from the author-hosted plain-text page
https://users.aalto.fi/~pat/old/square/25 as exposed by the web reader on
2026-12-03. It is the "25" listing, not the separate 25.dat file.
SHA-256: aadcb8d297e6e1da84d3be5cb2ce1986e8b8890313c035cbca684dc7cdea5d87

Scope:
A successful run validates the internal consistency of these records only.
It does not reproduce the authors' 75,112,674-combination search, prove that
the list is exhaustive, or by itself prove the global circle-packing theorem.
The separate 25.dat file (listed as 928 bytes in the author's directory) has
not yet been retrieved or audited.
