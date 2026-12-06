# PAJAMY / EXP-MATH-007
# Historical Source Register — Materials Before EXP-MATH-007 V0.1

**Register date:** 6 December 2026  
**Chronology note:** These files are registered as pre-EXP-MATH-007 V0.1 materials based on the user's clarification accompanying the uploads. Their internal version labels and dates are preserved as printed; this register does not infer a more precise timestamp ordering than the source files establish.  
**Status:** source inventory and content-level triage; original uploaded bytes are identified by SHA-256. This report does not claim that the files have been copied into this Git repository as raw binary attachments.

## 1. Why this register is separate

The files establish the earlier PAJAMY FLP research framework and related experiment history. They must be retained as historical lineage, but they must **not** be merged into the mathematical claims of EXP-MATH-007.

In particular:

- The PAJAMY FLP dossier describes a broader planting-layout and certification programme.
- EXP-MATH-005 is a separate U-shaped-region experiment.
- The REDLOG Validation Pack is a test specification/expected-output guide; it is not a record that REDUCE/REDLOG actually completed the tests.
- EXP-MATH-007 concerns its own geometry and proof history. No EXP-MATH-005 certificate or result is automatically evidence for EXP-MATH-007.

## 2. Uploaded source inventory

| ID | Uploaded source | Internal label / role | Bytes | SHA-256 |
|---|---|---|---:|---|
| HIST-01 | PAJAMY_FLP_Master_Conversation_and_Proof_Status_V0_1.docx | PAJAMY FLP master conversation and proof-status dossier; working consolidation V0.1, dated 6 Dec 2569 | 57,749 | ed05286a5a9968151ad665de7ce1b9e28ab8a4407fc7ac45c63508b835203b56 |
| HIST-02 | PAJAMY_REDLOG_Validation_V0_1_README_TH.txt | PAJAMY FLP REDLOG Validation Pack V0.1 README / expected-output specification | 3,035 | e12eaee41e3353621d5bee36a93e8e778d62806226c3052161dd473ef536257f |
| HIST-03 | README_TH.txt | EXP-MATH-005 U-shaped region README | 4,520 | a99da3e3b6cc9858db31acff977013f7d5832bc0019374ad26c009c4f5d4921c |
| HIST-04 | EXP_MATH_005_U_COVER_28_CELLS.csv | EXP-MATH-005 28-cell cover list | 1,209 | 58ec3183a168ef2c63a75e812a1dc0857802deb75f0e19a718bbc9500fd3aca9 |
| HIST-05 | EXP_MATH_005_certificate.json | EXP-MATH-005 machine-readable summary/certificate record | 1,499 | 0933b9c8c70e208ff95195a578145d5d9c8e4130077cb36f2f964779a31b3be5 |

The SHA-256 values above were calculated from the exact uploaded bytes available in the audit runtime on 6 December 2026. They identify the supplied files; they do not prove authorship, execution, or mathematical truth by themselves.

## 3. HIST-01 — PAJAMY FLP Master Conversation and Proof-Status Dossier

### 3.1 Document identity and scope

The DOCX identifies itself as:

- PAJAMY FLP
- Master Conversation, Mathematical Outline & Proof-Status Register
- Working consolidation V0.1, 6 December 2569
- Explicit status: WORKING CONSOLIDATION — ยังไม่ใช่ฉบับรับรองผลการวิจัย

The document says that it was assembled from summaries of prior conversation context, not a complete raw transcript. It expressly disclaims complete coverage of every message or attachment and does not claim that all source code or certificates had been rerun.

Its scope is PAJAMY FLP (Flat-Land Planning): mathematical placement of planting points under plot geometry, minimum spacing, boundaries and obstacles. It explicitly excludes PROUVÉ Spatial, AITM, P.A.T.R.O.L. and other research projects.

### 3.2 Research principles that form the historical programme

The dossier establishes the following programme-level requirements:

1. Separate the search for a feasible layout from proof of an upper bound and from optimality certification.
2. Do not infer global optimality from grid search or a visually good layout.
3. Use independent certificate verification rather than trusting the optimizer alone.
4. Preserve geometry, coordinate system, units, spacing, boundary-contact rules and parameter ranges as an exact input contract.
5. Tie every result to its experiment ID, geometry/data version, system version, certificate and run evidence.
6. Distinguish proved mathematics, solver output, reported historical results, proposals and open issues.
7. Consider concave plots, holes and multipart plots in the intended scope, without extrapolating from a rectangle or a simple example to all field geometries.

The dossier also records a proposed document architecture: a self-study mathematical textbook (1A), a mathematical research monograph, an innovation/system-design document, and research/operations material. At that time the choice between three sets and four separate volumes was still open.

### 3.3 Earlier experiment records

The dossier records four earlier experiment IDs. Their status must remain as written in that dossier rather than being upgraded retrospectively:

| Experiment | Historical content | Status recorded in dossier |
|---|---|---|
| EXP-MATH-001 | Rectangle [0,4] × [0,0.1], spacing 1; conditional argument gives at most 5, with a 5-point equally spaced witness | Conditional proof only until original input/units are matched |
| EXP-MATH-002 | L-shaped region; reported count 9 from 5+5−1 | Open: overlap/common-corner deduction is not proved |
| EXP-MATH-003 | Irregular region with obstacles; conditional diameter argument when diam(D)<1 | Conditional proof; actual diameter and existence of a feasible point not verified |
| EXP-MATH-004 | Synthetic image-derived geometry; reported 700-point layout and upper bound 973 | Reported/unverified; no coordinate list or complete upper-bound derivation |

For EXP-MATH-004, the dossier treats 700 ≤ N* ≤ 973 only as a conditional interpretation if the 700-point layout is feasible and 973 is a valid upper bound under the same model. The displayed relative gap of approximately 28.06% is arithmetic on reported numbers, not an independently verified experiment.

### 3.4 Earlier algorithm and software status

The dossier's own status at the time is important historical evidence:

- Grid-search layout counts were inconsistent in the retained summaries (including 1,440 and 768); no source log was available.
- Interval Branch-and-Bound node counts 635 and 781 were reported, but no box-splitting trace, pruning reasons, outward-rounding record or certificate was available.
- Exact CAD/REDUCE–REDLOG was a planned backend; the dossier says there was no confirmed FLP CAD run at that stage.
- PMC/independent verifier functionality had been mentioned, but its source, schema, test vectors and results were not available for audit.
- REDUCE/REDLOG installation and smoke-test execution were still pending in the dossier's recorded state.

### 3.5 Historical open-issue register

The dossier records OPEN-01 through OPEN-13. Key unresolved items include recovery of the full 1A table of contents; expansion of the MTH-FRC/CPM/POM/FSR/GOC codes from source; exact definitions of the domain, obstacles, spacing, boundary contact, grid and parameters; checking the original inputs for EXP-001/003; repairing EXP-002; deriving the 973 upper bound for EXP-004; rerunning Grid Search/B&B; installing and running REDUCE/REDLOG; validating the independent certificate verifier; checking novelty against literature; and choosing a canonical document architecture.

This means the dossier is a valuable **historical baseline of decisions and open questions**, not a proof that these tasks had already been completed.

## 4. HIST-02 — PAJAMY FLP REDLOG Validation Pack V0.1 README

The README names its target system as REDUCE CSL + REDLOG on Windows and groups expected checks into:

- BASE: arithmetic and elementary real quantifier-elimination examples, including existential/universal formulas.
- 1D: five labelled one-dimensional tests.
- 2D: two tests.
- OBS: two obstacle-related tests.

It instructs the operator to preserve the original smoke-test screenshot, paste commands in sections if necessary, record actual outputs in sequence, and mark a test INCONCLUSIVE if there is an error, an unevaluated formula, or no Boolean result when one is expected.

**Evidence boundary:** only the README/expected-output document was supplied in this upload set. The named .red source file and actual REDUCE transcript/screenshots were not included. Therefore this file establishes a test plan and expected answers, not successful execution of REDLOG. It also explicitly warns that passing simple circle-obstacle tests does not establish correctness for every polygonal obstacle or prove optimality on real plots.

## 5. HIST-03 to HIST-05 — EXP-MATH-005 U-shaped region package

### 5.1 Geometry and exact claim

The README and JSON define a **closed** U-shaped region:
\[
K=\{(x,y):0\le x\le3,\ 0\le y\le3,\ x\le1\ \text{or}\ x\ge2\ \text{or}\ y\le1\}.
\]
Boundary points are included and minimum centre-to-centre spacing is 1. The source explicitly describes this as a synthetic mathematical test case, not surveyed family land or a cadastral/legal boundary.

### 5.2 Lower-bound witness

The witness is the 4×4 integer lattice:
\[
S=\{(i,j):i,j\in\{0,1,2,3\}\}.
\]
It has 16 distinct points. Every point satisfies the U-region predicate. Distinct integer lattice points have squared Euclidean distance at least 1. Hence:
\[
N^*(K,1)\ge16.
\]

The JSON records 16 witness points, all in the region, and minimum pairwise squared distance 1.

### 5.3 Upper bound from the 28-cell cover

The CSV contains 28 unique cells selected from a 6×6 grid of half-unit squares, with index rule:
\[
i\in\{0,1,4,5\}\quad\text{or}\quad j\in\{0,1\},
\qquad i,j\in\{0,\ldots,5\}.
\]
These cells cover K: a point in K lies in the left two columns, the right two columns, or the bottom two rows. Each cell has side length 1/2, so:
\[
\operatorname{diameter}^2
=(1/2)^2+(1/2)^2=1/2<1.
\]
No cell can contain two points separated by at least 1. Assigning each feasible point to any one cover cell that contains it gives an injection into the 28 cells. Thus:
\[
N^*(K,1)\le28.
\]

**CSV content audit performed in this session:** 28 rows; 28 unique cell IDs; the listed (i,j) pairs match the stated index rule exactly; no missing or extra cell; all rows record squared diameter 1/2 and the strict comparison as true.

Combining the witness and cover:
\[
\boxed{16\le N^*(K,1)\le28.}
\]
The exact optimum is not known from this package. The JSON explicitly records NOT CERTIFIED: lower and upper bounds do not match.

### 5.4 Fixed-witness extension test — scope limitation

The README says REDLOG is asked whether an additional point can be added while keeping all 16 witness points fixed; expected result is false. Even if that expected result is confirmed by REDLOG, it proves only that this **fixed** 16-point layout cannot be extended by one point. It does not prove that a different 17-point arrangement is impossible.

**Evidence boundary:** the README, cell CSV and JSON certificate were supplied; the named REDLOG source and actual REDLOG run transcript were not supplied in this upload set. The 28-cell upper-bound argument can be checked directly from the exact cell data and geometry, but REDLOG execution remains unverified.

## 6. Relationship to EXP-MATH-007

The historical material should be connected to EXP-MATH-007 at the level of **research lineage and methodology**, not by merging geometries or numerical conclusions.

| Earlier source | What it contributes to the later archive | What must not be carried over as an EXP-MATH-007 result |
|---|---|---|
| PAJAMY FLP master dossier | Research principles, evidence/status taxonomy, separation of search/proof/certificate, input-contract requirements, document-control rules | EXP-001–004 claims or historical solver counts as proofs for EXP-MATH-007 |
| REDLOG Validation V0.1 README | Early CAD/quantifier-elimination test strategy and conservative INCONCLUSIVE handling | Expected outputs as proof of REDLOG execution or as a global packing theorem |
| EXP-MATH-005 U-shaped README | Earlier example of non-convex geometry, witness + diameter-cover upper bound, and honest non-optimality reporting | U-shaped 16–28 bounds, cell list, or fixed-witness extension result as evidence for the square-with-central-disk problem |
| EXP-MATH-005 CSV/JSON | Exact provenance and reproducible data for that separate U-shaped experiment | Any transfer of its 28-cell count or coordinates into EXP-MATH-007 |

The transferable methodological ideas are: exact geometry specification, explicit treatment of boundary points, lower/upper bound separation, certificates with independent checks, and never upgrading a fixed-witness or solver result into a global optimality claim.

## 7. Registration decision

1. Register HIST-01 to HIST-05 as **pre-EXP-MATH-007 V0.1 historical source materials**, according to the user's chronology clarification.
2. Keep EXP-MATH-005 as a separate experiment and keep the broader PAJAMY FLP dossier as programme-level context.
3. Do not add any EXP-MATH-005 numerical bound to the theorem inventory of EXP-MATH-007.
4. Add this register to the repository README as a historical-lineage reference; do not change the current EXP-MATH-007 mathematical model, theorem statements, or version history.
5. Preserve the missing-evidence notes: no raw REDLOG run logs or .red source were included in this upload set; the FLP dossier itself says it was a working consolidation, not a full transcript or fully audited release.

## 8. Repository cross-references

- [Working Master TOC and version crosswalk](MASTER_TOC_VERSION_CROSSWALK_WORKING_2026-12-06_TH.md)
- [Theorem–Lemma Inventory V0.1–V0.23](THEOREM_LEMMA_INVENTORY_V0_1_TO_V0_23_2026-12-06_TH.md)
- [Proof-Level Audit Sheets IN-001–IN-018](PROOF_LEVEL_AUDIT_SHEETS_IN001_IN018_2026-12-06_TH.md)
- [Archive and certificate provenance audit IN-001–IN-014](PROVENANCE_AUDIT_ARCHIVES_IN001_IN014_2026-12-06_TH.md)


## 8. Programme-scope clarification added 6 December 2026

This register is **not the complete historical origin or master contents of PAJAMY mathematics**. It only inventories the five supplied files listed above and the earlier work they directly substantiate. The user's clarification is that PAJAMY's mathematics volume contains multiple mathematical directions and previously developed/proved concepts; FLP is not the whole mathematics programme, and EXP-MATH-007 is only one topic within it.

The user also identifies **DLP** as another mathematics line involving non-flat terrain/gradient structures, with examples such as mountain-like terrain, sloped channels/valleys and plateau-like terrain. This register records that recollection as a source-recovery target, not as a fully formalized mathematical model: the original DLP definitions, theorem statements, proofs and status have not been audited from a primary document here.

Accordingly:
- Do not describe EXP-MATH-007 as PAJAMY's sole or central mathematical idea, or as the programme's origin.
- Do not reduce all earlier PAJAMY mathematics to FLP.
- Preserve this register as a **partial source register** for the files actually inspected.
- Build a separate programme-wide topic register only after recovering the original complete mathematics TOC and source documents.
- Keep the three planned volumes distinct: Mathematics (foundations and proofs), Research (history, methods and evidence), Innovation (systems and practical realization).

A working three-volume architecture and provisional Mathematics TOC is now recorded in [PAJAMY_PROGRAMME_SCOPE_THREE_VOLUME_ARCHITECTURE_MATH_TOC_WORKING_2026-12-06_TH.md](PAJAMY_PROGRAMME_SCOPE_THREE_VOLUME_ARCHITECTURE_MATH_TOC_WORKING_2026-12-06_TH.md). Its DLP chapters are explicitly placeholders pending primary-source audit.
