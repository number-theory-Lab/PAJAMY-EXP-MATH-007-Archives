# NO99 n=25 boundary-assignment orbit reconstruction — 2026-12-04

## 1. Main result

The user-supplied coordinate file contains the complete 5×5 quarter-grid in the unit square:
\[
P=\{(i/4,j/4):i,j=0,1,2,3,4\}.
\]

For the 6×6 tiling used by NO99 for n=25, the coordinates x=1/2 and y=1/2 lie on internal tile boundaries. There are nine boundary-ambiguous points:
- four points on the vertical midline except the centre, each incident to two tiles;
- four points on the horizontal midline except the centre, each incident to two tiles;
- the centre point, incident to four tiles.

Choosing one incident tile for each boundary point gives
\[
2^8\cdot4=1024
\]
representative tile assignments. Every generated assignment contains 25 distinct tiles.

## 2. D4 symmetry count

Apply the eight symmetries of the square to these 1024 assignments. The exact fixed-assignment counts are:

| D4 element | Fixed assignments |
|---|---:|
| Identity | 1024 |
| 90° rotation | 0 |
| 180° rotation | 0 |
| 270° rotation | 0 |
| Vertical reflection | 0 |
| Horizontal reflection | 0 |
| Main-diagonal reflection | 32 |
| Anti-diagonal reflection | 32 |
| **Total** | **1088** |

By Burnside's lemma, the number of symmetry orbits is
\[
\frac{1024+0+0+0+0+0+32+32}{8}
=\frac{1088}{8}
=136.
\]

For each orbit, select the combination with the smallest inverse-lexicographic rank, matching NO99's rule to skip a combination when a symmetric combination has a smaller rank.

## 3. Comparison with the author-hosted `25` listing

An independent exact enumeration was compared with the 136 rank/binary-string records in the frozen author-hosted listing:

| Comparison | Result |
|---|---:|
| Boundary assignments generated | 1024 |
| D4 orbit representatives generated | 136 |
| Records in author listing | 136 |
| Canonical representatives missing from listing | 0 |
| Extra listing records | 0 |
| Rank mismatches | 0 |

Thus the 136 records in the author's `25` file are exactly the 136 D4-canonical representatives of the coordinate-derived boundary-assignment family.

The representative using the lower-index/left-bottom adjacent tile at x=1/2 and y=1/2 gives the 36-bit string
`111011111011111011000000111011111011`
and inverse-lex rank `397525108`, exactly matching the n=25 row on the user-supplied journal page 456.

## 4. Interpretation

This establishes a precise structural crosswalk:

`25.dat` coordinate witness
→ 9 boundary-ambiguous points in the 6×6 tiling
→ 1024 representative tile assignments
→ 136 D4 symmetry orbits
→ the 136 rank/string records in `25`.

This is strongly consistent with NO99's Appendix explanation that n=25 combinations arise by choosing one of each of nine marked boundary tiles and taking square symmetries into account.

## 5. What this does and does not prove

**Established:**
- the uploaded coordinate file is the 25-point 5×5 quarter-grid witness;
- the rank/string row for 397525108 matches the supplied page image;
- one representative tile assignment gives exactly that rank/string pair;
- all 136 author-list records exactly match the complete D4-canonical family generated from the coordinate witness;
- Burnside's lemma independently gives the number 136.

**Not established:**
- byte-for-byte identity of the uploaded 928-byte file with the remote author's `25.dat`;
- a reproduction of the elimination of 75,112,674 initial combinations;
- the correctness of the Proceedings [17] one-direction elimination method;
- a new independent proof that no other 25-point configuration is feasible/better.

The exact Python verifier is `verification/NO99_N25_RECORD_VERIFIER/verify_no99_n25_boundary_assignments.py`. It accepts the coordinate file and the `25` rank/string listing as command-line inputs. The prior rank verifier and exact coordinate verifier remain separate tools.

## 6. Source context

NO99 identifies the n=25 tiling as 6×6, gives the inverse-lexicographic bit-string ordering, notes that the n=25 packing has points on tile boundaries, and explains that the number of optimal combinations can be counted by selecting one of each of nine marked tiles and applying Burnside's lemma. The present reconstruction makes that structural count explicit and checks it against the full 136-record listing. It does not duplicate the authors' large initial elimination search.
