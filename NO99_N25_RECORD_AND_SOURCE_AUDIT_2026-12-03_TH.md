# NO99 n=25 record verifier and source follow-up — 2026-12-03

## 1. Purpose

This audit follows the order:

1. Verify the 136 rank/binary-string records in the author-hosted text listing named `25`.
2. Attempt to retrieve and inspect the separate `25.dat` file.
3. Identify and obtain the proceedings paper cited as [17] in the 1999 journal article, because the journal article explicitly directs readers there for the proof of correctness of the final-stage method.
4. Only after the evidence above is complete, design a separate computational-reproduction project.

The fourth step has **not** begun.

## 2. Verifier result for the `25` text listing

Author page: https://users.aalto.fi/~pat/old/square/25

The page exposes 136 lines of rank/binary-string pairs, followed by the single-integer footer `75112674`. The records use 36-bit strings with Hamming weight 25.

### Rank interpretation

For a binary string with its 1-bits at zero-based positions
\[
i_1 < i_2 < \cdots < i_{25},
\]
the printed rank is the colexicographic combinadic rank
\[
\operatorname{rank}(b)=\sum_{j=1}^{25}\binom{i_j}{j}.
\]

This is not the ordinary base-2 integer value of the string. The first record is an explicit check:
the string `111011111011111011000000111011111011` gives rank `397525108` by this formula.

### Checks performed

The standard-library Python verifier checks:

- exactly 136 records and a single final footer equal to 75,112,674;
- every string has length 36 and exactly 25 one-bits;
- rank values are unique and bit strings are unique;
- records are in strictly increasing rank order;
- every printed rank equals the colex combinadic rank computed from the 1-bit positions;
- first and last ranks are 397,525,108 and 401,151,969.

### Observed result

**PASS** on all record-level checks:

| Check | Result |
|---|---:|
| Records | 136 / 136 |
| Length | 36 bits for all 136 |
| Hamming weight | 25 for all 136 |
| Unique ranks | 136 / 136 |
| Unique binary strings | 136 / 136 |
| Rank-formula matches | 136 / 136 |
| Rank order | Strictly increasing |
| Footer | 75,112,674 |

Two negative tests were also run: duplicating a record was rejected, and changing the first rank while retaining its binary string was rejected.

The frozen text snapshot in `verification/NO99_N25_RECORD_VERIFIER/NO99_25_records.txt` was transcribed from the author-hosted page as exposed by the web reader on 2026-12-03. Its SHA-256 is:

`aadcb8d297e6e1da84d3be5cb2ce1986e8b8890313c035cbca684dc7cdea5d87`

This provenance is stated explicitly because the source page was inspected through its rendered plain-text output rather than retrieved as a byte-for-byte download.

## 3. Separate file `25.dat`: retrieval attempted, contents still unknown

The author-hosted directory index lists:

- `25` — 6.3 KB;
- `25.dat` — 928 bytes;
- timestamp shown for both: 2014-10-24 11:21.

Directory: https://users.aalto.fi/~pat/old/square/

Retrieval attempts for `25.dat` included opening its direct HTTPS URL, following its directory link, trying the HTTP form (which redirected to HTTPS), trying a query-string variant, and trying reader/archive routes. The available browser routes returned an inaccessible/internal-error response. The file contents have therefore **not** been read, decoded, or interpreted.

This is an access limitation, not evidence that the file is corrupt, empty, or unimportant. Its purpose and relationship to the text listing remain unverified.

## 4. Proceedings [17]: identity confirmed, full text not yet obtained

The journal article by Nurmela and Östergård, “More Optimal Packings of Equal Circles in a Square,” *Discrete & Computational Geometry* 22 (1999), 439–457, states in §2.5 (p. 447) that the final step uses the method developed in reference [17] and directs readers to that paper for the proof of correctness.

The article's reference list identifies [17] as:

K. J. Nurmela and P. R. J. Östergård, “Optimal packings of equal circles in a square,” *Proceedings of the Eighth International Conference on Graph Theory, Combinatorics, Algorithms, and Applications*, in press at the time of the journal article.

The author publication list gives the fuller book citation: in *Combinatorics, Graph Theory, and Algorithms*, Vol. II, Y. Alavi, D. R. Lick, and A. Schwenk (eds.), New Issues Press, Kalamazoo, 1999, pp. 671–680.

Aalto University's research portal independently confirms the conference title, editors, publisher, year, and pages 671–680:
https://research.aalto.fi/en/publications/optimal-packings-of-equal-circles-in-a-square-3/

The National Institute of Informatics (Japan) catalogue identifies the two-volume proceedings and lists holdings at Osaka University and Nagoya University libraries; the volume-II ISBN is 093282675X:
https://ci.nii.ac.jp/ncid/BA49155300

**Status:** bibliographic identity confirmed; no accessible full-text copy of the proceedings paper was located in this search. Its proof-of-correctness argument has not yet been read. The journal article's §2.5 is not a substitute for the missing proceedings text.

Aalto's official profile lists the corresponding author contact as patric.ostergard@aalto.fi:
https://www.aalto.fi/en/people/patric-ostergard

No email has been sent from this project.

## 5. Reproduction gate: not yet open

Do not begin the large computational reproduction until all three evidence items are available and reviewed:

1. The contents and format of `25.dat`, and a documented explanation of how it relates to `25`.
2. The full proceedings paper [17], especially its correctness argument and the exact hypotheses/invariants of the method.
3. A crosswalk from the proceedings method to the version presented in §2.5 and Theorem 3 of the 1999 journal article, including which stages were changed or added.

After that, computational reproduction should be registered as a **separate work package**, with its own source inputs, algorithms, exact arithmetic policy, tests, logs, and claim boundary. A record verifier must not be presented as a reproduction of the 75,112,674-combination search.

## 6. Current disposition

- Step 1: **completed** — all 136 records pass the verifier.
- Step 2: **attempted; blocked** — `25.dat` is listed but was not accessible for reading.
- Step 3: **bibliography confirmed; full-text acquisition pending**.
- Step 4: **not started**, correctly deferred until Steps 2 and 3 are resolved.


## 7. Additional encoding cross-check against the journal article (2026-12-03)

The journal article itself specifies the encoding convention in §3 (p. 450): the first bit is the leftmost/lower-left tile, subsequent bits proceed across the bottom row and then through successive rows, and combinations are ranked in inverse lexicographic order. The paper gives an explicit test case: for a 3 × 3 tiling, `111101111` has rank 4. The combinadic implementation in the verifier reproduces this example exactly. This provides a source-grounded check of the rank convention, beyond matching the author-hosted n=25 list alone.

A new unit test has been added:
`verification/NO99_N25_RECORD_VERIFIER/test_no99_rank.py`.

### Unresolved n=25 example discrepancy

A cross-check uncovered a mismatch requiring investigation. The machine-extracted text of the journal Appendix's n=25 example (p. 456) shows rank `397525108` paired with binary string:

`11101111110111110110000000111011111011`

Read literally, this string has 38 bits and 26 one-bits, which cannot encode a selection of 25 tiles from a 6 × 6 tiling. The first record in the author-hosted `25` listing has the same rank but the string:

`111011111011111011000000111011111011`

which has 36 bits, 25 one-bits, and yields rank `397525108` under the inverse-lexicographic/combinadic formula.

This is presently a **machine-text discrepancy**, not a confirmed error in the paper or the author-hosted data. The PDF page image could not be retrieved through the available screenshot route in this session. The next action is to inspect a clear scan of printed p. 456 (or obtain confirmation from the author) to decide whether the extra two 1-bits are text-extraction/OCR artifacts or a printed typographical error. Do not silently select one version as authoritative until this is resolved.

Source support:
- NO99 §3 describes bit ordering and inverse-lexicographic ranks and gives the 3 × 3 rank-4 example.
- NO99 Table 3 reports `T=75,112,674` and `T'=136` for n=25; the paper states that the 136 records are the combinations remaining after initial elimination and that advanced elimination leaves only optimal combinations.
- NO99 Appendix p. 456 includes the n=25 rank/bit-string example.


## 8. Rank/unrank cross-check added (2026-12-03)

The verifier now implements the inverse combinadic decoder as well as the forward rank function. It can check both directions: a listed bit string produces its printed rank, and the printed rank decodes back to exactly the listed bit string. The unit tests also check the paper's 3 × 3 example, the first n=25 author-list record, and rejection of an out-of-range rank.

The updated rank/unrank logic was executed against the full frozen 136-record snapshot in the repository. All 136 rows passed: 136 unique ranks, 136 unique bit strings, all strings length 36 and weight 25, all forward rank checks passed, all 136 unrank operations recovered the exact original string, ranks strictly increased, endpoints matched, and the footer was 75,112,674. The 3 × 3 example also passed. This completes the two-way consistency check for the repository snapshot. It does not yet verify a byte-for-byte download of the author's original `25` file.


## Uploaded page 456 and coordinate data — 2026-12-04

The user supplied a clear image of printed page 456. The printed n=25 row reads rank `397525108` and binary string `111011111011111011000000111011111011`. This is exactly 36 bits, contains 25 ones, and agrees with the author-hosted `25` record and its combinadic rank. The earlier 38-bit output was a PDF text-extraction artefact, not a demonstrated print error.

The user also supplied a 928-byte ASCII file under the upload name `25.dat.pac`. It has header 25 followed by 25 coordinate pairs. It matches the byte size listed for the author's `25.dat`, but byte-for-byte identity with the remote file is not proven because the direct URL remains inaccessible.

An exact-rational verifier now confirms:
- 25 distinct points in the unit square;
- the complete 5 × 5 quarter-grid;
- all 300 unordered pairs checked;
- minimum squared distance 1/16, hence minimum distance 1/4;
- 40 pairs attain the minimum;
- via the NO99 relation r=d/(2d+2), the corresponding circle radius is 1/10 and mapped minimum centre separation is 1/5.

This is a verified constructive witness, not a reproduction of the elimination search or an independent proof of the upper bound. The coordinate file itself contains no rank metadata; the formal mapping between its point set and the 36-bit combination's tile selection remains to be checked against the exact boundary convention and Proceedings [17].

Full details: [NO99_N25_UPLOADED_SOURCE_AUDIT_2026-12-04_TH.md](NO99_N25_UPLOADED_SOURCE_AUDIT_2026-12-04_TH.md).
