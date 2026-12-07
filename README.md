# P.A.R.A.M.Y — EXP-MATH-007 Archive

**Mathematical research archive:** continuous and finite point-packing in a square with a circular excluded region.

This repository is a focused archive for one mathematical research line, **EXP-MATH-007**. It preserves that topic's versioned development, proof notes, exact certificates, source audits, and computational records. **It is not the complete PAJAMY mathematics archive or the master table of contents for the broader PAJAMY programme.** PAJAMY contains multiple mathematical directions and historical results; EXP-MATH-007 is one continuation topic within that wider body of work, not its origin or sole central idea. It is also not the PROUVÉ Spatial V0.5.2 software-validation repository.

## Main research line

The central model is a square region with a circular open hole removed. We seek the maximum cardinality of a set of points in the permitted region such that every pair of distinct points is at Euclidean distance at least 1.

The archive contains the development from the early candidate/witness and area-bound packages through the continuous-bound, annular-complex, augmentation, and exact-(t=2) work.

### Current mathematical status recorded in the archive

- **Finite grid (q=16):** V0.6 contains an exact weighted-clique-cover certificate giving optimum 24 on that finite grid. This is not, by itself, a continuous-domain optimum proof.
- **Base continuous case (0 < t <= 1):** the exact result N*(t)=24 uses the 25-point square equality-rigidity fact (P25-EQ) plus the exact C24 witness. P25-EQ has a published computer-assisted global optimality/uniqueness proof basis in Nurmela–Östergård (1999): the paper documents exhaustive 6×6 tile-combination search for n=25, local uniqueness within error squares (Theorem 3), global comparison of remaining combinations, and lists the optimal 5×5 square-lattice packing in Figure 5. The author's Aalto search-data directory is now located; its `25` listing contains 136 rank/bitstring records and a footer 75,112,674 matching Table 3's T count, while `25.dat` is listed but its contents have not yet been inspected. The proceedings paper cited for Theorem 3's correctness is also not yet obtained, and the original 75-million-combination computation has not been rerun by this project. This is an imported published computer-assisted proof, not a new reproduction by this repository. Wengerodt (1987) remains the historical theoretical proof route, reported as having proof gaps by secondary literature citing MR1453444; that review text itself remains inaccessible.
- **Continuous case (t=2):** V0.23 records a domain-specific proof of (N^*(2)=16), based on lobe-capacity, seam-proximity, clearance lemmas, seam-case enumeration, and a 16-point witness. The V0.23 proof states that it does not depend on Oler or Wengerodt.
- **Oler (1966), “Packings with lacunae”:** bibliographic identity is confirmed, but the full text has not yet been obtained and audited. No theorem from that paper is asserted here.
- **Novelty:** the archive does not claim this is the first result on packing with holes/lacunae. A broader literature comparison remains open.

These statuses distinguish a proved mathematical argument, an imported theorem dependency, an exact finite certificate, and an uncompleted literature audit. Historical reports are retained as historical records and should not override later corrections.

## Archive contents

| Package / versions | Purpose |
|---|---|
| EXP-MATH-007 V0.1–V0.3 | Initial witness, feasibility certificates, and area-packing bound |
| EXP-MATH-007 V0.4–V0.6 | Candidate search, symmetry/clique methods, and exact finite-grid certificate |
| EXP-MATH-007 V0.7–V0.10 | Continuous bounds, hole study, literature/source audits |
| EXP-MATH-007 V0.11–V0.15 | Annular complexes, uniform control, boundary decomposition, triangulation studies |
| EXP-MATH-007 V0.16–V0.20 | Convex-hull containment, Wengerodt-based reductions, parameter and augmentation bounds |
| EXP-MATH-007 V0.21–V0.23 | (t=2) lobe decomposition, seam interaction, corrected clearance lemmas, exact-(t=2) proof |
| Supporting archives | Development history, REDLOG kit, CAD/test harness, and related historical project packages |

## Latest literature-audit update

See [`LITERATURE_AUDIT_UPDATE_2026-12-02_TH.md`](LITERATURE_AUDIT_UPDATE_2026-12-02_TH.md) for the corrected MR1453444 identification, the later Nurmela–Östergård (1999) computer-assisted proof route for the 25-point square problem, the unresolved full-text audit of Oler (1966), and confirmation that the repository-level Description was updated on 2026-12-02.

## Theorem dependency audit for V0.17–V0.20

See [`V0_17_TO_V0_20_THEOREM_DEPENDENCY_AUDIT_2026-12-02_TH.md`](V0_17_TO_V0_20_THEOREM_DEPENDENCY_AUDIT_2026-12-02_TH.md) for a version-by-version audit of the 25-point square theorem, the distinction between the upper-bound result and equality rigidity, the imported computer-assisted Nurmela–Östergård (1999) results, the augmentation lemmas, and the exact scope of the V0.17–V0.20 verifiers.

## Proof Companion and project status

See [`P.A.R.A.M.Y_EXP_MATH_007_PROOF_COMPANION_AND_STATUS_2026-12-02_TH.md`](P.A.R.A.M.Y_EXP_MATH_007_PROOF_COMPANION_AND_STATUS_2026-12-02_TH.md) for the full mathematical model, the P25-UB/P25-EQ dependency and scaling proof, the V0.17–V0.20 augmentation arguments, the project timeline, the current results, and remaining reproducibility work.

## NO99 n=25 data verifier and source follow-up

The 136 rank/binary-string records in the author-hosted n=25 listing now have a standalone exact verifier. See [the verifier folder](verification/NO99_N25_RECORD_VERIFIER/README.md) and the [2026-12-03 source audit](NO99_N25_RECORD_AND_SOURCE_AUDIT_2026-12-03_TH.md). The verifier now passes all 136 frozen-snapshot records in both rank and unrank directions; it does not reproduce the 75,112,674-combination search. Byte-for-byte source verification, the separate 25.dat file, and the full proceedings reference [17] remain acquisition tasks.

## Current source-audit caution

The n=25 list verifier now also has a source-grounded test for the inverse-lexicographic rank convention in NO99 §3. A mismatch between the machine-extracted n=25 example string in the journal Appendix and the author-hosted list is under visual/source verification; do not treat it as a confirmed paper error. See the [2026-12-03 audit](NO99_N25_RECORD_AND_SOURCE_AUDIT_2026-12-03_TH.md).

## Next action plan for the NO99 n=25 source audit

See [NO99_NEXT_ACTION_PLAN_2026-12-03_TH.md](NO99_NEXT_ACTION_PLAN_2026-12-03_TH.md) for the ordered steps to resolve the Appendix rank/string discrepancy, obtain raw source data and proceedings [17], and define the reproduction gate.

## NO99 n=25 uploaded-source verification (2026-12-04)

The user-provided scan of journal p. 456 resolves the earlier rank/string text-extraction discrepancy: the printed n=25 string is 36 bits with 25 ones and matches rank 397525108 in the author-hosted listing. The uploaded `25.dat.pac` is 928 bytes of ASCII coordinate data and passes a new exact-rational verifier as a 25-point 5x5 quarter-grid witness with minimum separation 1/4. See [the source audit](NO99_N25_UPLOADED_SOURCE_AUDIT_2026-12-04_TH.md). Remote byte-for-byte identity of the uploaded `25.dat` copy remains unconfirmed, and Proceedings [17] remains pending.

## Coordinate witness verifier

The uploaded 25-point coordinate snapshot has an exact-rational verifier and saved run log: [coordinate verifier notes](verification/NO99_N25_RECORD_VERIFIER/COORDINATE_DATA_README.md) and [run output](verification/NO99_N25_RECORD_VERIFIER/25dat_verification_run_2026-12-04.txt). It confirms the 5×5 quarter-grid witness and minimum point separation 1/4. This is a constructive witness only, not the NO99 global optimality computation.

## PAJAMY programme scope and separation of research lines

**PAJAMY is the broader mathematics/research programme; this GitHub repository is only the EXP-MATH-007 sub-archive.** The wider mathematics volume has included multiple directions, earlier problems and proof work—not only FLP and not only the square-with-circular-hole packing problem. The PAJAMY source conversation identifies **CTP** as the non-flat terrain/contour extension (including the M9 extension step). The user's examples include mountains, sloped channels/valleys and plateau-like terrain. The user has clarified that CTP is the correct name and that the earlier DLP mention was only a verbal slip, not a separate topic. Its exact full acronym expansion, formal model, theorem inventory and proof status must still be recovered from original CTP sources.

Current source-backed crosswalks cover the materials available in this archive, including the FLP dossier, earlier EXP-MATH-001–004 status records, EXP-MATH-005 U-shaped geometry, and EXP-MATH-007 V0.1–V0.23. This is not yet a complete inventory of every historical PAJAMY mathematics topic. The earlier FLP dossier itself is a working consolidation from prior conversations, not a complete raw transcript or the full original mathematics table of contents.

Keep separate theorem inventories and proof statuses for each line:
- **EXP-MATH-007:** square with circular excluded region; its own proof/version archive.
- **FLP:** flat-land planning / point placement under geometry, spacing, boundary and obstacle constraints.
- **CTP:** user-identified non-flat terrain/gradient direction; source recovery and formalization pending.
- **EXP-MATH-005 U-shape:** separate geometric packing experiment; current historical record gives a 16-point witness and 28-cell cover, with \(16\le N^*\le28\), not a certified optimum.
- **EXP-MATH-001–004:** earlier problem records with their original conditional, open or unverified status preserved.
- **PROUVÉ Spatial:** separate agricultural software-development line; software outputs are not automatically mathematical proofs.

Do not treat a theorem, certificate or numerical result from one line as evidence for another unless a precise transfer theorem is proved.

## Recommended reading order

1. Read the relevant version's `README` and `RESULTS_REPORT`.
2. Read the proof document before relying on any claim.
3. Inspect `CLAIM_STATUS`, source registers, and limitations.
4. Run the included verifier where its dependencies and execution instructions are provided.
5. Distinguish exact arithmetic checks from the analytic proof they accompany. A passing script does not automatically validate an imported theorem or a global continuous claim.

## Citation and reproducibility

Each ZIP is preserved as a versioned package. Where included, checksums, manifests, CSV witnesses, scripts, and run logs should be kept together with the corresponding proof version. Do not silently replace historical claims; record corrections in a new version and identify the exact earlier statement being superseded.

---

**Suggested GitHub repository description**

`P.A.R.A.M.Y EXP-MATH-007 mathematical research archive: proofs, exact certificates, computational validation, and version history (V0.1–V0.23).`
## n=25 D4 boundary-orbit reconstruction

The uploaded coordinate witness generates 1024 possible boundary tile assignments; Burnside's lemma gives 136 D4 orbits. All 136 canonical representatives match the author-hosted `25` listing exactly. See [the reconstruction report](NO99_N25_BOUNDARY_ORBIT_RECONSTRUCTION_2026-12-04_TH.md) and [the verifier](verification/NO99_N25_RECORD_VERIFIER/verify_no99_n25_boundary_assignments.py). This is not a reproduction of the 75,112,674-combination elimination stage.



## Pre-V0.1 historical lineage (2026-12-06)

The user has identified five supplied files as material predating EXP-MATH-007 V0.1. They are registered separately in [PRE_V0_1_MATH007_HISTORICAL_LINEAGE_REGISTER_2026-12-06_TH.md](PRE_V0_1_MATH007_HISTORICAL_LINEAGE_REGISTER_2026-12-06_TH.md), with source SHA-256 identities and scope notes. The register preserves the PAJAMY FLP programme dossier, the REDLOG Validation Pack V0.1 specification, and the separate EXP-MATH-005 U-shaped experiment (16 ≤ N* ≤ 28). EXP-MATH-005 is not merged into EXP-MATH-007's theorem inventory, and no REDLOG run is claimed from README/expected-output files alone.

## PAJAMY-wide master topic and proof-status register (working, 2026-12-06)

The programme-wide register distinguishes the 1A Mathematics textbook lineage, its unrecovered MTH-FRC/CPM/POM/FSR/GOC audit labels, FLP and its EXP-MATH-001–004 records, the user-identified CTP non-flat-terrain direction, EXP-MATH-005 U-shape, EXP-MATH-007, and the REDLOG/PMC validation work. It records exact source-backed statuses and what remains unrecovered; it does not claim the full original PAJAMY TOC or CTP source has been recovered. See [PAJAMY_MASTER_TOPIC_AND_PROOF_STATUS_REGISTER_WORKING_2026-12-06_TH.md](PAJAMY_MASTER_TOPIC_AND_PROOF_STATUS_REGISTER_WORKING_2026-12-06_TH.md).

## Master Table of Contents and version crosswalk (working, 2026-12-06)

The agreed seven-part structure is now mapped against the archived POND V0.1–V0.3 and EXP-MATH-007 V0.4–V0.23 packages. The crosswalk distinguishes current proofs, imported theorems, exact computational checks, historical routes, superseded arguments, and open reproduction work. It is a working editorial map, not the locked final table of contents. See [MASTER_TOC_VERSION_CROSSWALK_WORKING_2026-12-06_TH.md](MASTER_TOC_VERSION_CROSSWALK_WORKING_2026-12-06_TH.md).


## Theorem–Lemma Inventory (first consolidated pass, 2026-12-06)

See [THEOREM_LEMMA_INVENTORY_V0_1_TO_V0_23_2026-12-06_TH.md](THEOREM_LEMMA_INVENTORY_V0_1_TO_V0_23_2026-12-06_TH.md) for the consolidated list of theorems, lemmas, formulas and certificates from V0.1–V0.23, including assumptions, proof dependencies, current status, superseded arguments and chapter placement. This is a first-pass inventory, not yet the final line-by-line proof audit.

## Proof-Level Audit Sheets: IN-001 to IN-018 (first pass, 2026-12-06)

The first proof-level audit set applies the same seven-part template to IN-001–IN-018: full statement, definitions and assumptions, stepwise proof, conditions of use, limitations, verifier/certificate, source and first version, plus retained/superseded/open status. IN-014 is now retained after its original V0.16 proof was audited line by line; the bundled Python verifier was inspected but not independently executed in the current audit pass. NO99 P25-EQ remains an imported computer-assisted result and has not been independently reproduced by this project. See [PROOF_LEVEL_AUDIT_SHEETS_IN001_IN018_2026-12-06_TH.md](PROOF_LEVEL_AUDIT_SHEETS_IN001_IN018_2026-12-06_TH.md).

## Certificate provenance audit — IN-001 to IN-014 (2026-12-06)

The provenance report inventories all original V0.1–V0.16 archives and their 308 non-directory members, checking ZIP/member sizes and CRC-32 and recomputing Git blob SHA-1 values. All 18 archive hashes matched. It separates byte-level provenance from independent program execution: IN-014 proof audit is closed; packaged Python checker suites have not all been independently rerun. See [PROVENANCE_AUDIT_ARCHIVES_IN001_IN014_2026-12-06_TH.md](PROVENANCE_AUDIT_ARCHIVES_IN001_IN014_2026-12-06_TH.md).


## Original PAJAMY chat recovery and FLP mathematical lineage (2026-12-07)

A historical PAJAMY conversation excerpt supplied by the user has now been recorded in [PAJAMY_ORIGINAL_CHAT_RECOVERY_AND_FLp_MATHEMATICAL_LINEAGE_2026-12-07_TH.md](PAJAMY_ORIGINAL_CHAT_RECOVERY_AND_FLp_MATHEMATICAL_LINEAGE_2026-12-07_TH.md). It documents the described scope of the 28 November 2026 PAJAMY Master Development History V1.0, the FLP Mathematical Closure Program M1–M9, FLP notebooks V0.1/V0.2, the V0.2.1–V0.3 audit sequence, and the later PS-FU01 source-discovery and count-reconciliation history.

**Important evidence limit:** this recovery is based on pasted historical conversation text. The original DOCX, Markdown, CSV, ZIP packages and raw source files named there have not thereby been restored as binary files or independently rerun. See the recovery record for exact filenames and limitations.

The user has clarified that **CTP** is the only correct topic label; DLP was a verbal mistake and is not a separate PAJAMY topic. The CTP source manuscript and full Mathematics TOC are still required to recover the exact formal content.

The programme-wide register has been updated accordingly: [PAJAMY Master Topic & Proof-Status Register](PAJAMY_MASTER_TOPIC_AND_PROOF_STATUS_REGISTER_WORKING_2026-12-06_TH.md).


## PS-FU01 source recovery and evidence audit (2026-12-07)

The Library contains the PS-FU01 release archives V0.1–V0.5.2 and readable standalone text for key geometry/optimizer/verifier modules and reports. The detailed inventory records archive IDs/sizes, extraction limits, V0.4/V0.4.1 results, the unresolved 1,000-row rendered-CSV versus 1,754-point verification discrepancy, and a static upper-bound rounding issue in V0.4 imported by V0.4.1. **The ZIP raw bytes have not been extracted, and the historical tests have not been freshly rerun in this recovery pass.** See [PS-FU01 Source Recovery Index & Evidence Audit](PS_FU01_SOURCE_RECOVERY_INDEX_AND_AUDIT_2026-12-07_TH.md).


## CTP naming clarification (2026-12-07)

The user explicitly confirmed that **CTP** is the correct name of the non-flat terrain/contour topic. “DLP” was a spoken mistake and should not appear as a separate topic ID, chapter or research direction. The full expansion of CTP and its original mathematical content remain to be recovered from the source manuscript.
