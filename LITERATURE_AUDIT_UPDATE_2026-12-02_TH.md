# EXP-MATH-007 — Literature Audit Update (2026-12-02)

This note supplements, but does not overwrite, the historical V0.1–V0.23 packages. It records the current source audit for the imported 25-point square-packing result and Oler (1966).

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
- The introduction says the authors verify earlier computer-aided results and extend the optimality proofs to packings with up to 27 circles.
- The method is explicitly computer-assisted: tiling, symmetry reduction, polygonal active-area reduction, elimination of impossible combinations, and interval Newton/bisection for existence of exact configurations.
- The proof of uniqueness uses a shrinking/reduction argument (Theorem 3, Section 2.5); the authors explain the local uniqueness step and then compare all remaining globally viable combinations.
- The exact table gives (d_{25}=1/4).
- The computation table for (n=25) records a (6\times6) tiling, 75,112,674 initial combinations, and 136 combinations remaining after the first elimination stage.
- The paper says its optimality proof procedure worked for every case discussed except (n=21). It depicts the (n=25) optimum as the regular (5\times5) square lattice and lists the corresponding optimal combinations.

This is an independent *published computer-assisted proof route* for the 25-point maximin problem, separate from relying solely on Wengerodt's 1987 hand proof. It gives a much stronger basis for the value and equality configuration used in the augmentation argument.

**Reproducibility limitation:** the 1999 paper describes the algorithm, its numerical error margins, the interval-Newton step, and its run statistics, but the complete original run archive/software has not yet been retrieved and rerun in the present audit. The article reports that its underlying computations took substantial CPU time. Thus the project may cite this as a published computer-assisted proof, while labelling our own status as *source-audited, not independently re-executed*. Do not describe our current review as a fresh reproduction of all 75 million initial combinations.

### Consequence for V0.17–V0.20

The V0.17–V0.20 argument should be revised so that its critical 25-point square-packing/equality dependency cites Nurmela–Östergård (1999) as the later computer-assisted proof route, rather than presenting Wengerodt (1987) as the sole unqualified foundation.

For the normalized square ([0,4]^2), a 25-point set with minimum separation at least 1 rescales to 25 points in the unit square with minimum separation at least (1/4). The 1999 result gives the sharp maximin value (d_{25}=1/4), and its uniqueness proof identifies the square-lattice arrangement up to symmetries/labels. Scaling back gives the (5\times5) integer grid. Since that grid contains the central point ((2,2)), which is excluded by any positive-radius open hole, it cannot be a feasible 25-point arrangement in the EXP-MATH-007 domain. The 24-point grid witness remains feasible for (0<t\le1).

**Recommended status wording:** the continuous base-case result (N^*(t)=24) for (0<t\le1) has a published computer-assisted literature basis via Nurmela–Östergård (1999). The historical Wengerodt-only proof in V0.17 remains under audit, but the main conclusion need not depend on that proof route, subject to documenting the precise hypotheses and uniqueness output of the 1999 procedure in the final proof companion.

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
| Wengerodt 1987 proof route | Challenged by secondary literature; don't rely on it as the sole proof source |
| 25-point square packing result | Later computer-assisted proof route found in Nurmela–Östergård (1999); source examined, computation not re-executed |
| Oler (1966) | Bibliography verified; full text not obtained; theorem audit remains open |
| GitHub README | Corrected and verified |
| GitHub repository Description field | Updated and verified on 2026-12-02 |
| V0.23 (N^*(2)=16) | Separate proof; no Oler/Wengerodt dependency |
| V0.6 (q=16) optimum 24 | Exact finite-grid certificate; not a continuous-domain theorem |
