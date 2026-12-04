# NO99 n=25 — next action plan after record-verifier V1 (2026-12-03)

## Current state

- 136 rows from the author-hosted `25` text listing have passed the original record-level audit.
- The verifier now has forward rank and inverse unrank functions.
- Source-grounded tests cover the paper's 3 × 3 example (`111101111` has rank 4), the first n=25 author-list record, and out-of-range rank rejection. These focused tests passed in the Python analysis environment.
- The updated rank/unrank logic has now passed all 136 rows in the frozen GitHub snapshot: 136/136 forward ranks and 136/136 inverse unrank round-trips passed. The next source-level check is still to obtain a byte-for-byte download of the author's original file `25` and rerun the saved script against it.
- The separate `25.dat` (listed at 928 bytes) is still unreadable through the access routes tried.
- The proceedings paper [17] is bibliographically identified, but its full text has not yet been acquired or read. The user has already sent the author an email requesting it and asking about `25.dat`.
- A machine-extracted string in the NO99 Appendix p.456 appears inconsistent with the first author-list rank/string pair. This remains unresolved until the original printed page image or author confirmation is obtained.

## Next actions, in order

### A. Close the rank/string source discrepancy

1. Obtain a clear image/scan of NO99 journal p.456.
2. Inspect the n=25 example adjacent to rank 397525108, checking exact character count and 1-bit count.
3. Compare it with the first record of the author-hosted `25` file and the independently unranked result.
4. Record whether the mismatch is a text-extraction artefact or a printed typographical issue. Do not silently edit either source.

### B. Re-run the verifier against original raw source

1. Obtain an actual byte-for-byte download of author-hosted `25`, not a rendered/transcribed copy.
2. Save the raw file and record its SHA-256, URL, retrieval date, and byte size.
3. Run `verify_no99_n25_records.py` and `test_no99_rank.py` against the raw source file.
4. Confirm the same 136-row rank/unrank, uniqueness, order, format, and footer checks pass on the byte-for-byte source copy.
5. Compare its SHA-256 and bytes with the frozen repository snapshot; explain any difference before accepting the snapshot as faithful.
6. Preserve raw input, verifier version, logs, and output as a separate verification package.

### C. Inspect `25.dat`

1. Obtain the 928-byte file from a reliable download route or from the author.
2. Determine its encoding, record structure, and relation to `25`.
3. Do not infer its purpose from filename or size.
4. Build a parser only after the file format is understood; cross-check any decoded content against the 136 records.

### D. Obtain and study Proceedings [17]

Exact citation:

K. J. Nurmela and P. R. J. Östergård, “Optimal packings of equal circles in a square,” in Y. Alavi, D. R. Lick, and A. Schwenk (eds.), *Combinatorics, Graph Theory, and Algorithms*, Vol. II, New Issues Press, Kalamazoo, 1999, pp. 671–680. ISBN 093282675X.

The Aalto research portal confirms the chapter and pages 671–680. A Japanese union catalogue identifies holdings of Vol. II at Osaka University and Nagoya University. A request to the user's school/university librarian for interlibrary loan or document delivery is an appropriate parallel route while the author's email reply is pending.

Read in particular the one-direction rectangular quantization, elimination process, induction argument, error assumptions, and proof conditions invoked by NO99 §2.5 / Theorem 3.

### E. Reproduction gate — not yet started

Do not start the computational reproduction until A–D have been resolved enough to establish:

- authoritative input files and exact encodings;
- the complete method and proof hypotheses;
- the role of `25.dat` and all 136 combinations;
- the numerical precision/error policy;
- the exact meaning of each reported count and surviving state.

After the gate is met, define a separate work package focused first on the n=25 computation, with staged reproduction of rank enumeration, symmetry reduction, the initial 75,112,674-combination elimination to 136 survivors, advanced elimination, and the local-to-global optimality argument. Each stage must have its own inputs, deterministic outputs, logs, and independent checks.

## What the user can do now

1. No need to resend the email; it has already been sent.
2. Ask a teacher or librarian to request Vol. II (ISBN 093282675X), pages 671–680, through interlibrary loan/document delivery.
3. Keep the author's reply and any supplied file unchanged, with original filename and metadata.
4. Provide the original PDF page image or downloaded `25` / `25.dat` files when accessible; then they can be audited without relying on text extraction.

## Claim boundary

A passing record verifier is not a reproduction of the search. A correct rank/unrank implementation does not establish that the candidate list is exhaustive. A local Theorem 3 certificate does not, by itself, establish a global optimum; the remaining combinations must also be compared as described by the journal article.


## Source-version distinction clarified from the journal PDF (2026-12-03)

The journal article itself gives an important version distinction:

- Section 2.3 (p. 442) says the proceedings method [17] used one-direction rectangular quantization.
- The 1999 journal article develops a later polygon active-area reduction algorithm, which it describes as more efficient and without that subdivision at the initial reduction stage.
- However, §2.5 and Theorem 3 (pp. 447–448) explicitly use the elimination procedure from [17] for the final local optimality/uniqueness step and refer to [17] for its proof of correctness.

Therefore, reading [17] is necessary for the correctness basis of the final-stage elimination theorem, but the reproduction plan must not simply copy the entire older proceedings algorithm as though it were identical to the full journal-version computation. We must create a version crosswalk:
1. journal-version initial polygon reduction (Sections 2.3–2.4);
2. proceedings-based one-direction rectangular elimination used in the final error-square stage (Section 2.5 / Theorem 3);
3. local result for each original error-square neighbourhood versus global comparison across the surviving combinations.

Theorem 3 has explicit numerical hypotheses: dlow + 2*d0 + e < dn, and the active areas must be reduced to fit in smaller squares of side q*r for some 0 < q < 1. The article explicitly states that this proves only local optimality within the original error squares; the best solutions from several remaining combinations must still be compared for global optimality.

This clarification is now part of the pre-reproduction gate.


## Evidence received from user — 2026-12-04

Two outstanding inputs have now been supplied:

1. **Journal p.456 image:** the n=25 printed rank/string row is visually confirmed as rank 397525108 with the 36-bit, 25-one string `111011111011111011000000111011111011`. The earlier extracted 38-bit string was an extraction artefact. This discrepancy is closed.
2. **Coordinate file:** the user uploaded `25.dat.pac`, 928 bytes, ASCII, containing a header and 25 coordinate pairs. Exact-rational verification passed: the points are precisely the full 5×5 quarter-grid in the unit square, with minimum distance 1/4 across 300 checked pairs. This is a constructive witness.

Remaining work before reproduction:
- The uploaded file's 928-byte size matches the remote directory listing for `25.dat`, but byte-for-byte identity with the remote author file remains unconfirmed.
- The coordinate file has no embedded rank field, but its structural crosswalk is now verified: one representative gives rank 397525108, and all 136 D4-canonical boundary-assignment representatives exactly match the author listing.
- Proceedings [17] has still not been obtained/read. The previously sent author email and an interlibrary request remain the acquisition route.
- The full computational reproduction remains **not started**.


## Final status refinement after exact file inspection — 2026-12-04

The page-456 discrepancy is closed: the user's scan shows the printed 36-bit string matching the author-hosted list.

The user-uploaded `25.dat.pac` has been parsed as ASCII and exactly verified. It is a 25-point configuration equal to the full 5×5 quarter-grid. All 300 point pairs were checked with rational arithmetic; the minimum distance is exactly 1/4. Through the point-spreading/circle-packing correspondence in NO99 this gives a circle-packing witness with radius 1/10. A run log and verifier are in the folder. Its 928-byte size matches the listed remote `25.dat` size, but direct byte-for-byte identity remains unconfirmed.

The current next actions are therefore narrowed to:

1. Obtain and read Proceedings [17] (still the main proof-of-correctness blocker).
2. Confirm whether the uploaded 928-byte file is the direct original `25.dat` from the author's directory; if possible compare a separately downloaded original's SHA-256 with `1e73d731a989facabc35703fb755f8d23569c6e072678320306f44d858beb0fc`.
3. With the boundary convention and Proceedings [17] in hand, document the formal crosswalk from the 25 coordinate points to rank 397525108 / its 6×6 tile combination. The geometric agreement is strong but the formal tile assignment has not yet been certified.
4. Keep the full reproduction gate closed until the source proof and exact input interpretation are available.

No need to resend the page image. The remaining external acquisition step is the proceedings paper; the user may already have sent the author email, so do not send another without a new request.


### Coordinate-to-rank crosswalk — now established for one representative (2026-12-04)

Using the NO99 lower-left-first 6×6 bit ordering, assign the point-grid levels 0, 1/4, 1/2, 3/4, 1 to tile indices 0, 1, 2, 4, 5, choosing the lower-index adjacent tile at the internal 1/2 boundary. This gives the exact printed binary string `111011111011111011000000111011111011` and inverse-lex rank 397525108. The updated verifier checks this mapping.

This closes the rank-to-coordinate link for one representative boundary assignment. It does not enumerate all equivalent assignments generated by boundary sharing; their exact role remains a Proceedings [17] / method-reproduction question.


## D4 orbit reconstruction completed — 2026-12-04

The 136-record list is now structurally reconstructed from the coordinate witness:
- 9 boundary-ambiguous points in the 6×6 tiling;
- 1024 possible one-tile-per-point assignments;
- D4 fixed counts [1024, 0, 0, 0, 0, 0, 32, 32];
- Burnside orbit count 136;
- all 136 D4-canonical representatives match the stored author listing exactly, with 0 missing, 0 extra and 0 rank mismatches.

This closes the coordinate-to-list crosswalk at the level of the complete symmetry-reduced boundary-assignment family, not merely the first representative rank. It remains distinct from reproducing the 75,112,674-combination initial elimination. The next main research blocker is still obtaining and reading Proceedings [17], then formalizing and independently implementing the correctness-critical elimination procedure.
