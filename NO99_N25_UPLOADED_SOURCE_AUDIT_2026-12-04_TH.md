# NO99 n=25 uploaded source files — audit update 2026-12-04

## 1. Scope of this update

Two user-provided materials were inspected directly:

1. An image of journal page 456 from Nurmela–Östergård (1999).
2. A text file uploaded under the name `25.dat.pac`, 928 bytes.

This update closes the previously open Appendix rank/string extraction discrepancy and records an exact audit of the uploaded coordinate data. It does not claim that the uploaded coordinate file is byte-for-byte identical to the remote author's `25.dat`, because that remote URL remains inaccessible through the available retrieval route.

## 2. Appendix page 456: discrepancy resolved

The user-provided image clearly shows the n=25 row as:

- rank: `397525108`
- binary string: `111011111011111011000000111011111011`

The string has 36 bits and 25 one-bits. It matches the first rank/string record in the author-hosted plain-text listing `25`. The inverse-lexicographic/combinadic rank is exactly 397,525,108.

Therefore the earlier 38-bit/26-one string was a PDF text-extraction artefact. There is no observed typographical error in the printed page image supplied here. The discrepancy is **closed**.

## 3. Uploaded `25.dat.pac`: format and provenance

The uploaded file is not a binary or compressed payload. Its bytes decode as ASCII text:

- 928 bytes;
- 26 lines;
- first line is the integer `25`;
- the following 25 lines each contain two scientific-notation decimal coordinates.

The author-hosted directory listing had previously shown a file named `25.dat` of size 928 bytes. The uploaded file's size therefore matches the directory metadata. This is strong provenance consistency, but equal file size alone does not prove byte-for-byte identity with the remote original. The remote file could not be retrieved directly in this session.

Uploaded-file SHA-256:

`1e73d731a989facabc35703fb755f8d23569c6e072678320306f44d858beb0fc`

A frozen user-supplied text snapshot has been stored as:
`verification/NO99_N25_RECORD_VERIFIER/25.dat.user_supplied.txt`

It is explicitly labelled user-supplied, not certified as a direct remote download.

## 4. Exact coordinate verification

A new verifier, `verify_no99_25dat.py`, uses Python `Fraction` arithmetic. No floating-point tolerance is used for the geometric checks.

Results:

| Test | Result |
|---|---:|
| Header / coordinate rows | 25 / 25 |
| Distinct points | 25 |
| Points inside unit square | All |
| Unordered point pairs checked | 300 |
| Minimum squared distance | 1/16 |
| Minimum point distance | 1/4 |
| Pairs attaining minimum distance | 40 |
| Coordinates on quarter grid | All |
| Point set equals full 5×5 quarter-grid | Yes |

Thus the uploaded coordinate file is an exact constructive witness for 25 points in the unit square with pairwise distance at least 1/4.

## 5. Conversion to equal-circle packing

The journal article defines the point-spreading quantity \(d_n\) and gives the correspondence

\[
r_n=\frac{d_n}{2d_n+2}.
\]

For the verified witness, \(d=1/4\), so

\[
r=\frac{1/4}{2(1/4)+2}=\frac{1}{10}.
\]

The affine map from point coordinates \((x,y)\) to circle centres is

\[
(x,y)\longmapsto
\left(\frac{1}{10}+\frac45x,\;
      \frac{1}{10}+\frac45y\right).
\]

Under this map:
- every centre lies in \([1/10,9/10]^2\);
- the minimum centre separation is exactly \(1/5\);
- the circle diameter is \(1/5\).

Therefore the mapped 25 equal circles of radius \(1/10\) lie inside the unit square and are pairwise non-overlapping. This directly verifies a 25-circle packing witness.

The witness establishes the constructive lower bound \(d_{25}\ge1/4\) (equivalently \(r_{25}\ge1/10\)). It does not prove the global upper bound by itself; that requires the independent optimality proof / upper-bound result in the literature.

## 6. Relation to rank 397525108 and the 136-record list

The coordinate file itself contains no rank field, but the coordinate-to-tile relation has now been reconstructed. Choosing the lower-index/left-bottom adjacent tile at the internal half-square boundary gives the printed 36-bit string and rank 397525108.

The reconstruction was extended to all boundary assignments. The nine ambiguous points produce 1024 representative tile assignments; D4 symmetry has 136 orbits. The 136 canonical representatives match the stored author-hosted `25` listing exactly, with no missing records, extras, or rank mismatches. The exact Burnside count is recorded in Section 9 and in the separate reconstruction report.

This establishes the structural coordinate-to-list crosswalk. It does not reproduce how the authors eliminated the other 75,112,674 initial combinations, nor does it replace the correctness proof in Proceedings [17].

## 7. Updated project status

- Appendix page 456 rank/string discrepancy: **closed** by direct visual inspection of the supplied image.
- 136-row rank/unrank verification on the frozen `25` snapshot: **pass, 136/136**.
- Uploaded coordinate data `25.dat.pac`: **exact geometry verification passed**.
- Coordinate-to-rank representative assignment: **verified**.
- Full 136-record D4 orbit reconstruction: **verified; 136/136 exact match**.
- Byte-for-byte identity of the uploaded file with remote `25.dat`: **not confirmed**; its 928-byte size matches the directory listing.
- Proceedings [17]: **still pending**.
- Full NO99 computational reproduction: **not started**.

The coordinate data, both verifiers, run logs, and reconstruction report are preserved in the repository. The main remaining external proof-source task is obtaining Proceedings [17].


## 8. Coordinate-to-rank crosswalk recovered (2026-12-04)

The coordinate file can be linked to the printed rank 397525108 under one explicit representative tile assignment.

NO99 uses a 6×6 tiling for n=25 and says the first bit is the lower-left tile, proceeding across the bottom row and then upward. The uploaded point set has each coordinate in {0, 1/4, 1/2, 3/4, 1}. Assign these coordinate levels to tile indices {0, 1, 2, 4, 5} respectively, choosing the lower-index adjacent tile at the internal boundary 1/2 (left for x, bottom for y). This selects the Cartesian product of the five row and five column indices. Flattening the 6×6 matrix in the paper's order produces:

`111011111011111011000000111011111011`

The inverse-lex/combinadic rank of this 36-bit string is exactly 397525108. The exact verifier now performs this crosswalk from the uploaded coordinate data and checks the output bit string and rank.

This is a **representative assignment** for the boundary points, not a claim that those points geometrically belong to only one tile. NO99 explicitly notes that n=25 optimal configurations have points on tile boundaries and that different combinations converge to the same packing. The formal search must account for those alternatives; the full algorithm and proof in Proceedings [17] remain to be examined.


## 9. Full 136-record D4 orbit match (2026-12-04)

A complete boundary-assignment enumeration was performed using the 25 coordinate points. The 9 tile-boundary points produce 1024 representative assignments (eight points with two adjacent tiles each and the centre with four choices). All assignments have 25 distinct selected tiles.

The eight D4 fixed-assignment counts are:
`[1024, 0, 0, 0, 0, 0, 32, 32]`.
Burnside therefore gives exactly
\[
(1024+32+32)/8=136
\]
symmetry orbits.

Selecting the minimum inverse-lex rank from each D4 orbit gives 136 canonical representatives. Comparing them against the actual 136 records in the frozen author-hosted `25` listing gives:
- missing records: 0;
- extra records: 0;
- rank mismatches: 0.

Thus the 136 records are exactly the D4-canonical boundary-assignment representatives of the uploaded 5×5 coordinate witness. This is a strong structural reconstruction of the final 136-record family and aligns with the paper's Appendix statement about choosing one of nine marked boundary tiles and using Burnside's lemma.

It still does **not** reproduce the elimination of 75,112,674 initial combinations or certify the Proceedings [17] reduction algorithm. See [NO99_N25_BOUNDARY_ORBIT_RECONSTRUCTION_2026-12-04_TH.md](NO99_N25_BOUNDARY_ORBIT_RECONSTRUCTION_2026-12-04_TH.md).
