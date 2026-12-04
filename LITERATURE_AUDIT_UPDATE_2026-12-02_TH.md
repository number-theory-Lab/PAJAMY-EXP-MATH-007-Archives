# EXP-MATH-007 — Literature Audit Update (2026-12-02)

This note supplements, but does not overwrite, the historical V0.1–V0.23 packages. It records the current source audit for the imported 25-point square-packing result and Oler (1966).

## Project Proof Companion

The integrated Proof Companion and current project-status report is available here: [`P.A.R.A.M.Y_EXP_MATH_007_PROOF_COMPANION_AND_STATUS_2026-12-02_TH.md`](P.A.R.A.M.Y_EXP_MATH_007_PROOF_COMPANION_AND_STATUS_2026-12-02_TH.md). It explains the problem model, why P25-EQ is decisive, how the imported theorem is applied, the V0.17–V0.23 development history, current exact results, remaining bound-only ranges, and the reproducibility tasks.

## 1. Correction: what MR1453444 actually identifies

**MR1453444 is the Mathematical Reviews record for:**

K. J. Nurmela and P. R. J. Östergård, “Packing up to 50 Equal Circles in a Square,” *Discrete & Computational Geometry* 18 (1997), 111–120, DOI: [10.1007/PL00009306](https://doi.org/10.1007/PL00009306).

It is not the bibliographic record for Wengerodt's 1987 paper. A later discussion by Péter Gábor Szabó, and the 2007 chapter by Szabó and Eckard Specht, attribute to R. Blind's review MR1453444 the observation that there are gaps in the mathematical proofs for the 25-circle result of G. Wengerodt and the 36-circle result of Kirchner–Wengerodt.

Sources:
- Szabó, P. G., PhD thesis (2005), section discussing the history of square circle packings; the text explicitly points to “R. Blind MR1453444”.
  https://doktori.bibl.u-szeged.hu/397/3/de_3097.pdf
- Szabó, P. G. & Specht, E. (2007), “Packing up to 200 Equal Circles in a Square,” *Models and Algorithms for Global Optimization*, pp. 141–156, DOI: [10.1007/978-0-387-36721-7_9](https://doi.org/10.1007/978-0-387-36721-7_9).
  Author-hosted PDF: https://www.inf.szte.hu/~pszabo/Pub/56pack200.pdf

**Limit of what has been established:** the MR review itself has not been obtained. The secondary sources establish that the review reportedly noted gaps in the 25- and 36-circle proofs, but they do not expose the precise passage, missing lemma, or exact location of either gap. We therefore must not invent a detailed diagnosis or claim to know whether the gap is fatal to the theorem's conclusion. The accurate classification is: *the cited Wengerodt/Kirchner–Wengerodt proof route is challenged; the exact defect and its effect on the historical conclusions have not been verified from the MR review itself.*

## 2. An important later alternative: Nurmela–Östergård (1999)

A primary source that materially changes the audit is:

K. J. Nurmela and P. R. J. Östergård, “More Optimal Packings of Equal Circles in a Square,” *Discrete & Computational Geometry* 22 (1999), 439–457, DOI: [10.1007/PL00009472](https://doi.org/10.1007/PL00009472).

Publisher PDF: https://link.springer.com/content/pdf/10.1007/PL00009472.pdf

Relevant statements in the paper:
- Section 2.2 partitions the unit square into tiles whose diameter is smaller than the lower distance threshold, enumerates all possible occupied-tile combinations, and uses square symmetries to reduce equivalent cases. Boundary points are assigned to both adjacent tiles, so they are not omitted.
- For n=25 the table uses (d_{low}=0.2499999<1/4), a (6\times6) tiling, 75,112,674 symmetry-reduced initial combinations, and 136 combinations after initial elimination.
- Section 2.4 applies further subcase elimination. The paper says that after this advanced elimination only optimal combinations remain.
- Section 2.5, “Proving Optimality and Uniqueness,” uses interval Newton/bisection to validate candidate configurations and Theorem 3 to establish that no equally good packing exists within each original error-square neighborhood. The authors explicitly state that this is only local and that the remaining combinations must be compared for the global result.
- For n=25, the Appendix lists the remaining combination ranks and states that all remaining combinations lead to the optimal packing. It explains that multiple combinations occur because points of the optimal packing lie on tile boundaries and can be represented from more than one tile assignment. Figure 5 shows the n=25 optimal packing as a 5×5 square lattice.
- The paper reports that its final optimality procedure worked in all cases in the study except n=21; n=25 was not an exception. Table 2 gives (d_{25}=1/4).
- A 2021 review of the field explicitly classifies computer-assisted optimality proofs as existing for (21\le n\le27), which includes (n=25), and distinguishes these from the cases said to have theoretical proofs.

**P25-EQ conclusion:** taken together, the complete tile-combination search at a threshold strictly below (1/4), the local uniqueness result in each remaining error-square neighborhood, the global comparison of the remaining n=25 combinations, and the authors' statement that all remaining combinations lead to the 5×5 packing provide a published computer-assisted global uniqueness basis for the equality configuration. This is stronger than merely citing (d_{25}=1/4) or (d_{26}<1/4), and it gives an alternative proof route that does not rely solely on Wengerodt (1987).

**Reproducibility/source-completeness limitation:** NO99 explicitly points to its proceedings paper [17] for the proof of correctness of the Theorem 3 procedure. The proceedings bibliographic record is verified as K. Nurmela & P. Östergård (1999), “Optimal packings of equal circles in a square,” pp. 671–680, New Issues Press (Aalto Research Portal record), but its full text has not yet been retrieved. The author's old search-data directory is now accessible: the `25` listing has 136 rank/binary-string entries (lines L0–L135) and ends with the total `75112674`, matching Table 3's (T=75,112,674). The paper's Appendix independently labels the n=25 list as “Optimal combinations” and gives the ranks corresponding to this listing. The companion file `25.dat` is visible in the directory (928 bytes), but its contents have not yet been accessed. This project has not parsed/validated all 136 records with its own script and has not rerun the original 75-million-combination computation. The appropriate status is therefore *published computer-assisted proof basis, source-audited with author-hosted combination listing inspected, not independently re-executed*.

### Author-hosted n=25 search data (newly located)

The publication list of Patric R. J. Östergård links to a search-data directory on the author's Aalto website:
- Publication list: https://users.aalto.fi/~pat/patric_pub.html
- Directory: https://users.aalto.fi/~pat/old/square/
- n=25 listing: https://users.aalto.fi/~pat/old/square/25
- supplementary data file (listed but not yet inspected): https://users.aalto.fi/~pat/old/square/25.dat

The directory records `25` as 6.3 KB and `25.dat` as 928 bytes. The text listing `25` has 136 rank/binary-string entries, from first rank `397525108` to final rank `401151969`, followed by the footer `75112674`. The footer matches the Table 3 total (T=75,112,674). The journal Appendix has a dedicated n=25 “Optimal combinations” list whose first and last ranks match the author-hosted listing. This is direct author-hosted supporting data for the optimal-combination ranks reported in the paper; it is not a rerun of the search.

**Important distinction:** Table 3's (T'=136) is the count remaining after initial elimination. The paper then states that after advanced elimination only optimal combinations remain, and labels the n=25 Appendix list “Optimal combinations.” The author-hosted `25` listing and the Appendix therefore provide an inspectable record of the n=25 optimal combination ranks. P.A.R.A.M.Y has not yet independently parsed every record, checked all bitstrings, or reconstructed the elimination computation.

### Consequence for V0.17–V0.20

The V0.17–V0.20 argument should cite Nurmela–Östergård (1999) for P25-UB and P25-EQ as the later published computer-assisted proof route. Wengerodt (1987) should remain as the historical theoretical proof source, with the secondary-reported gap explicitly noted; it should not be presented as the only foundation.

For the normalized square ([0,4]^2), a 25-point set with minimum separation at least 1 rescales to 25 points in the unit square with minimum separation at least (1/4). The 1999 result gives the sharp maximin value (d_{25}=1/4), and its uniqueness proof identifies the square-lattice arrangement up to symmetries/labels. Scaling back gives the (5\times5) integer grid. Since that grid contains the central point ((2,2)), which is excluded by any positive-radius open hole, it cannot be a feasible 25-point arrangement in the EXP-MATH-007 domain. The 24-point grid witness remains feasible for (0<t\le1).

**Recommended status wording:** the continuous base-case result (N^*(t)=24) for (0<t\le1) is supported by the published computer-assisted P25-EQ route of Nurmela–Östergård (1999), together with the C24 witness and scaling argument. The original data and proceedings paper [17] remain outstanding for independent reproduction/source completeness, but this does not require keeping P25-EQ unresolved as a literature theorem.

The V0.23 result (N^*(2)=16) is a separate domain-specific geometric proof and does not depend on either Wengerodt or Oler. The V0.6 (q=16) weighted-clique certificate remains a finite-grid result only.

## 3. Oler (1966): full text still not obtained

Correct bibliographic record:

Norman Oler, “Packings with lacunae,” *Duke Mathematical Journal* 33(1) (1966), 141–144.

What has been confirmed:
- The title, author, journal, volume/issue, year, and pages are confirmed by the article record.
- Folkman and Graham (1969) list Oler (1966) in their references, separately from the Oler (1961) article that underlies their convex packing inequality.
- The standard convex packing inequality invoked in the P.A.R.A.M.Y V0.10/V0.16 work is attributed by Folkman–Graham to Oler (1961), “An inequality in the geometry of numbers,” *Acta Mathematica* 105 (1961), 19–48—not to Oler (1966).

Sources:
- Folkman & Graham (1969), article page and references: https://www.cambridge.org/core/journals/canadian-mathematical-bulletin/article/packing-inequality-for-compact-convex-subsets-of-the-plane/745BF5B96E3285103D53BCCE5D5B08AD
- Scanned PDF of Folkman–Graham (1969): https://www.cambridge.org/core/services/aop-cambridge-core/content/view/745BF5B96E3285103D53BCCE5D5B08AD/S000843950005428Xa.pdf
- Bibliographic record for Oler (1966): https://eurekamag.com/research/108/874/108874018.php
- Duke Mathematical Journal access is routed through Project Euclid: https://projecteuclid.org/journals/duke-mathematical-journal/issues
- Internet Archive collection listing reported by the ISSN Keepers/archives record: https://archive.org/details/pub_duke-mathematical-journal

The full four-page Oler (1966) article has **not** been received or read. The Project Euclid route did not yield an accessible PDF in this audit, and the EurekaMag page is a paid document-delivery offer rather than the article text. The Internet Archive collection listing is a promising route, but this audit has not located the exact volume/issue file. No theorem statement, definition of “lacuna,” or formula from Oler (1966) is asserted here.

### Required next evidence for Oler (1966)

Obtain the exact pages 141–144, then record:
1. Oler's definition of a lacuna and the geometric class of regions considered.
2. All hypotheses and definitions preceding each theorem.
3. The exact theorem statement(s) and proof steps, including any assumptions on boundaries, convexity, separation, or the number/shape of holes.
4. Whether any theorem applies to a square with a circular hole, and if so, whether its conclusion is an upper bound, an asymptotic statement, or an equality characterization.
5. A comparison against the exact domain and assumptions in EXP-MATH-007.

Until the source is obtained, keep Oler (1966) marked **bibliography confirmed / full text unavailable / relevance unresolved**. Do not infer content from its title or from Oler (1961).

## 4. Repository metadata correction

The repository root README was corrected on 2026-12-02 to identify this as the **P.A.R.A.M.Y EXP-MATH-007 mathematical research archive**, and to separate EXP-MATH-005, FLP, and PROUVÉ Spatial from the main research line.

The GitHub repository-level **Description field has now also been updated and verified** through the public repository metadata on 2026-12-02. Its current text is:

`P.A.R.A.M.Y EXP-MATH-007 mathematical research archive: proofs, exact certificates, computational validation, and version history (V0.1–V0.23).`

The repository metadata and README now agree. No versioned ZIP archives were changed as part of this metadata correction.

## 5. Detailed theorem-dependency review

A version-by-version mathematical audit of V0.17–V0.20 has now been added: [`V0_17_TO_V0_20_THEOREM_DEPENDENCY_AUDIT_2026-12-02_TH.md`](V0_17_TO_V0_20_THEOREM_DEPENDENCY_AUDIT_2026-12-02_TH.md). It separates the 25-point upper-bound theorem from the equality-rigidity premise and identifies which augmentation bounds rely on the latter.

## 6. Audit status summary

| Item | Current status |
|---|---|
| MR1453444 bibliographic identity | Correctly identified as the review of Nurmela–Östergård (1997) |
| Exact text of R. Blind's MR review | Not obtained; precise gap remains unknown |
| Wengerodt 1987 proof route | Historical theoretical route; secondary literature reports gaps; not used as the sole basis because NO99 supplies a later computer-assisted route |
| P25-UB and P25-EQ | Supported by the published computer-assisted global proof route in Nurmela–Östergård (1999); author-hosted n=25 optimal-combination listing accessed; original computation not re-executed |
| Oler (1966) | Bibliography verified; full text not obtained; theorem audit remains open |
| GitHub README | Corrected and verified |
| GitHub repository Description field | Updated and verified on 2026-12-02 |
| V0.23 (N^*(2)=16) | Separate proof; no Oler/Wengerodt dependency |
| V0.6 (q=16) optimum 24 | Exact finite-grid certificate; not a continuous-domain theorem |


## 7. Follow-up audit: n=25 author data and proof-of-correctness source (2026-12-03)

A record-level verifier has now been added at [verification/NO99_N25_RECORD_VERIFIER](verification/NO99_N25_RECORD_VERIFIER/README.md). It checks the 136 records in the author-hosted `25` listing using the colex combinadic rank formula. All 136 records pass: 36-bit length, Hamming weight 25, no duplicate ranks or bit strings, strict rank order, and exact rank agreement. The footer is 75,112,674. This does not rerun the authors' search or establish exhaustiveness.

The separate `25.dat` file is listed as 928 bytes in the author's directory but remained inaccessible through the available retrieval routes on 2026-12-03; its contents and purpose remain unknown.

The proceedings item used as reference [17] in NO99 has now been bibliographically identified as Nurmela–Östergård, “Optimal packings of equal circles in a square,” *Combinatorics, Graph Theory, and Algorithms*, Vol. II, New Issues Press, 1999, pp. 671–680. NO99 §2.5 (p. 447) explicitly points to [17] for the proof of correctness of the final-stage method. The Aalto publication record and a Japanese library catalogue were located, but the actual proceedings text has not been obtained or read.

The integrated status and retrieval attempts are recorded in [NO99_N25_RECORD_AND_SOURCE_AUDIT_2026-12-03_TH.md](NO99_N25_RECORD_AND_SOURCE_AUDIT_2026-12-03_TH.md). Full computational reproduction remains deferred.


## บันทึกเพิ่มเติม: cross-check encoding ของ rank/string (2026-12-03)

ใน NO99 §3 หน้า 450 ผู้เขียนกำหนดลำดับบิตจากช่องล่างซ้ายไปตามแถว และกำหนด rank แบบ inverse lexicographic พร้อมตัวอย่างชัดเจนว่าในตาราง 3 × 3 สตริง `111101111` มี rank 4. สูตร combinadic ที่ verifier ใช้ให้ผลตรงกับตัวอย่างนี้ จึงมี source-grounded unit test เพิ่มใน `test_no99_rank.py`.

อย่างไรก็ตาม machine-extracted text ของ Appendix หน้า 456 แสดงคู่ n=25 เป็น rank `397525108` กับสตริงยาว 38 บิตและมีเลข 1 จำนวน 26 ตัว ขณะที่รายการต้นทาง `25` ให้ rank เดียวกันกับสตริง 36 บิตและมีเลข 1 จำนวน 25 ตัว. ยังไม่มีภาพสแกนที่ชัดพอเพื่อสรุปว่าเป็น OCR/text extraction artifact หรือ typo ในฉบับพิมพ์ จึงระบุเป็น unresolved discrepancy และห้ามถือว่าฝ่ายใดผิดก่อนตรวจภาพต้นฉบับหรือได้รับคำยืนยันจากผู้เขียน

การตรวจ verifier 136 รายการยังเป็นเพียง consistency check ของ snapshot ที่ถอดจากหน้า author-hosted text ไม่ใช่ byte-for-byte copy จากไฟล์ต้นทาง และไม่ใช่ reproduction ของ search 75,112,674 combinations.


## User-supplied coordinate file and Appendix image verified 2026-12-04

The user-provided scan of journal p. 456 confirms the printed n=25 rank/string pair: rank 397525108 with the 36-bit, 25-one string matching the author-hosted `25` listing. The earlier 38-bit text was a text-extraction artefact.

The user-provided `25.dat.pac` is 928 bytes of ASCII text with a point-count header and 25 coordinate pairs. The exact-rational verifier confirms the full 5×5 quarter-grid in the unit square, minimum point distance 1/4, and a mapped 25-circle packing with radius 1/10 using the relation stated in NO99. The uploaded file is preserved as a user-supplied snapshot; its remote byte-for-byte identity remains unconfirmed.

See [NO99_N25_UPLOADED_SOURCE_AUDIT_2026-12-04_TH.md](NO99_N25_UPLOADED_SOURCE_AUDIT_2026-12-04_TH.md) and [the coordinate verifier notes](verification/NO99_N25_RECORD_VERIFIER/COORDINATE_DATA_README.md).
