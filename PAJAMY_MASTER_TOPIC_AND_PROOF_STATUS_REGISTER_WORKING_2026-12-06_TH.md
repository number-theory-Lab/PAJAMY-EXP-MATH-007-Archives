# PAJAMY — Master Topic & Proof-Status Register (Working Recovery Edition)
**Created:** 6 December 2026  
**Last updated:** 7 December 2026  
**Status:** First evidence-grounded recovery pass; not a complete historical inventory and not a final proof certification.

## 0. Purpose and evidence rule

This register is the programme-wide index for PAJAMY mathematics. It deliberately does **not** define PAJAMY as FLP or EXP-MATH-007 alone. PAJAMY has multiple mathematical directions. Some original topics and earlier proof work are known to have existed, but their primary source files have not all been recovered.

Evidence classes used here:
- **S — Source-backed:** a readable source directly supports the description or status.
- **U — User-identified / source pending:** the user confirms that the topic exists or gives its broad subject, but the primary source has not yet been inspected.
- **C — Conditional proof:** the mathematical argument follows under stated assumptions, but equivalence to the original problem data is not yet established.
- **R — Reported:** a prior result is recorded, but source data, derivation or execution evidence is insufficient.
- **O — Open / unproved:** a required deduction or theorem is not yet established.
- **V — Verified within stated scope:** an exact calculation or proof is checked within the precise domain stated; this is never silently generalized.
- **H — Historical / superseded:** retained for provenance but not treated as the current proof.

Do not infer mathematical truth from a topic's existence, a proposed method, a successful software test, or a reported result. Every row must eventually point to a canonical source and an audited proof/evidence package.

## 1. Programme architecture: three volumes

The recovered FLP dossier records an earlier four-role architecture: (1) 1A Mathematical Self-Study Textbook, (2) Mathematical Research Monograph, (3) Innovation & System Design, and (4) Research & Operations. The user's current direction is three volumes. The working reconciliation is:

1. **Mathematics volume:** merge the educational role of the 1A self-study textbook with the rigorous theorem/proof role of the Mathematical Research Monograph. The volume should have a foundational teaching layer and a research-level theorem layer, with cross-referenced chapters rather than duplicating the same proof.
2. **Research volume:** absorb the Research & Operations role: history, research questions, protocol, datasets, experiments, baselines, computational results, failures, reproducibility and limitations.
3. **Innovation volume:** retain Innovation & System Design: system architecture, algorithms, interfaces, data flow, implementation, validation and real-world deployment.

This is a **working editorial decision based on the user's current three-volume direction**, not a claim that the older four-role architecture was already implemented as four finished books.

## 2. Recovered clues about the original 1A Mathematics volume

The readable PAJAMY FLP Master Conversation & Proof-Status Dossier V0.1 (14 pages) states:
- The original full 1A table of contents was not present in the context available to that dossier's compiler.
- The mathematical core was located in Chapters 5–10.
- Chapters 5, 7, 9 and 10 had received deeper audit attention.
- The identifiers MTH-FRC, MTH-CPM, MTH-POM, MTH-FSR and MTH-GOC were used as cross-document audit labels.
- The full chapter titles and expansions of those five codes were not preserved in that dossier.
- The temporary contents shown there are explicitly a recovery outline, not a verbatim copy of the original contents.

Consequently, the current register must preserve the identifiers exactly and leave their names unresolved until the original 1A TOC, source manuscript or audit notes are recovered.

## 3. Programme-wide topic register

| Topic ID | Topic / working name | What is supported now | Proof/evidence status now | Keep / action |
|---|---|---|---|---|
| PAJ-MTH-1A | Original Mathematics Self-Study Textbook | Source confirms 1A role, core chapters 5–10, and deep audits on 5, 7, 9, 10; full TOC absent | S for existence and structural clues; U for complete contents | **Keep as foundational core.** Recover original contents and chapter sources |
| MTH-FRC | Historical mathematics audit topic | Identifier appears in source; expansion/title not present | U | Keep exact code; do not expand by guess |
| MTH-CPM | Historical mathematics audit topic | Identifier appears in source; expansion/title not present | U | Keep exact code; recover canonical source |
| MTH-POM | Historical mathematics audit topic | Identifier appears in source; expansion/title not present | U | Keep exact code; recover canonical source |
| MTH-FSR | Historical mathematics audit topic | Identifier appears in source; expansion/title not present | U | Keep exact code; recover canonical source |
| MTH-GOC | Historical mathematics audit topic | Identifier appears in source; expansion/title not present | U | Keep exact code; recover canonical source |
| FLP | Flat-Land Planning | Source defines the direction as placement of planting points in flat plots under geometry, spacing, boundaries and obstacles; considers concave, holes and multipart regions | S for programme direction; individual experiments vary from C/R/O | Keep as its own mathematical line |
| CTP | Non-flat terrain / contour planning or modelling (working description only) | The original PAJAMY chat identifies CTP as the terrain/contour extension, including the M9 extension step; the user has confirmed that CTP is the correct label and that the earlier “DLP” mention was a verbal slip | U — existence and label are confirmed; full acronym expansion, formal model, variables, theorems and proofs still require the original CTP manuscript | **Keep as the single terrain topic ID.** Do not create a separate DLP line or invent the acronym expansion |
| EXP-MATH-001 | Thin rectangular domain | Dossier gives a conditional proof for rectangle [0,4] × [0,0.1], spacing 1, with 5-point witness | C; must match original experiment input/units | Keep; compare original geometry and units |
| EXP-MATH-002 | L-shaped domain | Dossier reports 9 from 5+5−1 | R/O; overlap/common-corner deduction not proved | Keep; repair or reject the counting argument only after full case analysis |
| EXP-MATH-003 | Irregular domain with obstacles | Dossier contains a conditional diameter-based argument when diameter(D)<d | C; actual diameter and admissible-point existence not verified | Keep; recover geometry, input and feasible witness |
| EXP-MATH-004 | Synthetic image-derived domain | Dossier reports 700-point layout and upper bound 973 | R/U; no complete coordinate list or checkable derivation of 973 in the recovered dossier | Keep as reported history; require full data and derivation |
| EXP-MATH-005 | U-shaped region | Separate synthetic geometry; 16-point integer-lattice witness and 28-cell diameter cover | S/V within the stated model: 16 ≤ N*(K,1) ≤ 28; exact optimum not certified | Keep as separate problem; do not merge with FLP or Math 007 theorem claims |
| EXP-MATH-007 | Square with circular excluded region | Dedicated repository contains V0.1–V0.23; proof inventory, certificates and source audits | Several exact results within specified cases; imported theorem dependencies and open intervals are separately labelled | Keep as one important continuation topic in PAJAMY, not the whole programme |
| REDLOG / CAD validation | Symbolic and semialgebraic test harness | README/test specifications and expected results exist; source dossier says actual installation/run evidence was not confirmed at that stage | P/R, not a completed proof or a confirmed run | Keep as method validation; verify execution and formula correctness separately |
| PMC verifier | Independent certificate verification | Dossier records that it was discussed/planned; source/schema/test vectors/results were not available to that audit | P/U | Keep as planned subsystem until source and regression evidence recovered |

**No other historical mathematical topic should be deleted merely because it is not yet identified in this register.** The register has explicit room to add recovered topics without renumbering or rewriting existing records.

## 4. Detailed FLP case-status notes from the recovered dossier

### EXP-MATH-001
The dossier derives, under a specified thin-rectangle model, that consecutive points satisfy a horizontal separation of at least \(\sqrt{1-0.1^2}=\sqrt{0.99}\), giving \((n-1)\sqrt{0.99}\le4\) and hence \(n\le5\). A five-point equally spaced witness gives equality. The dossier classifies this as a **conditional proof** because the original experiment's exact geometry, units and input contract still need matching.

### EXP-MATH-002
The value 9 was reported through a \(5+5-1\) argument for the L-shaped region. The common-corner/overlap deduction was explicitly left open. Do not state \(N^*=9\) until the exact model and overlap argument are proved.

### EXP-MATH-003
The diameter argument is conditional on the true domain satisfying \(\operatorname{diam}(D)<d\) and on the existence of an admissible feasible point. Both must be checked against source geometry and input conventions.

### EXP-MATH-004
The dossier reports 700 feasible points and an upper bound 973, but has no complete coordinate list or derivation of the upper bound. Until recovered, treat \(700\le N^*\le973\) only as a reported conditional interpretation, not a verified theorem.

### REDLOG / CAD and verifier
The REDLOG validation README provides expected smoke-test outputs and warns that agreement on simple formulas does not prove universal correctness for all planting layouts. The recovered dossier says no confirmed completed FLP CAD run was available to that audit and that the independent verifier's source, schema and tests were unavailable. Keep the protocol and test design, but do not claim successful runs without logs from an actual execution.

## 5. CTP source-recovery record

The CTP direction is included because the user explicitly identifies it as part of the PAJAMY mathematics work. User-provided examples are:
- mountain-like terrain;
- non-flat sloped channels or valleys;
- plateau-like terrain.

The following are **not yet known from a primary source**:
- the full expansion of “CTP”;
- the original problem statement and intended mathematical question;
- whether the domain is a graph/surface, a height field, a piecewise surface, a triangulated terrain, or another object;
- the metric and coordinate conventions;
- the meaning of slope/gradient in the original model;
- boundary, obstacle, flow, area, distance or other constraints;
- objective function and parameters;
- theorem/lemma names and proof status;
- computational or experimental evidence.

No formula such as a gradient norm, terrain function, geodesic distance or optimization objective is to be assigned to CTP until an original source supports it. General mathematical knowledge may later be used to explain the recovered model, but must be labelled separately from the source.

## 6. Keep / supersede / park / exclude policy

### Keep
- All original topics, proof attempts, lemmas, examples, counterexamples, experiment definitions, source files and version history.
- Earlier concepts even when a later proof supersedes them; preserve them as historical entries.
- Negative findings and failed approaches, because they prevent the project from repeating invalid arguments.

### Supersede, but do not erase
- A proof route with a demonstrated logical gap may be marked superseded/invalid for current claims while retaining its original text and a precise correction note.
- Duplicate copies may be assigned one canonical source and retained as archived copies with hashes.

### Park pending evidence
- Solver outputs without logs, incomplete certificates, unverified numerical claims, unexpanded codes and source-less CTP recollections.
- Proposed algorithms and conjectures that have not been formally proved or evaluated.

### Exclude from theorem statements, not from the archive
- Software user-interface success as proof of a mathematical theorem.
- Finite-grid optimality as continuous-domain optimality.
- A witness as proof of a matching upper bound.
- A fixed-layout non-extendability test as proof that no different larger layout exists.
- Any result transferred from FLP, CTP, EXP-MATH-005 or EXP-MATH-007 to another domain without a valid transfer theorem.

No permanent discard decision is justified at this stage. “Not recovered,” “not proved,” “superseded,” and “out of scope” are different statuses and must not be conflated.

## 7. Proof-audit template required for every topic

Each theorem/claim entry must eventually include:
1. Stable claim ID and exact statement.
2. Original source, page/section, date/version and file hash if available.
3. Definitions of every variable, set, metric and parameter.
4. Complete hypotheses, boundary conventions and domain restrictions.
5. Derivation from earlier definitions/results, line by line.
6. Proof method and exhaustive treatment of cases.
7. Dependency list: earlier project results and imported theorems.
8. Conditions under which the result can be used.
9. Counterexamples, edge cases and limitations.
10. Independent calculation/certificate/verifier scope.
11. Status: proved here, imported theorem, conditional, computationally checked, conjecture, open, or superseded.
12. Exact volume/chapter destination and cross-volume references.

A theorem should be labelled “proved” only when the statement, assumptions, derivation and dependencies can all be inspected. A program output is labelled computational evidence unless a mathematical argument establishes the claim.

## 8. Ordered recovery and completion plan

### Gate A — Recover original sources
- Recover the complete original 1A Mathematics TOC and manuscript.
- Recover the original CTP document(s), including diagrams, equations, theorem statements and proof notes.
- Recover the full original PAJAMY topic/contents list and any earlier proof notebooks.
- Inspect the PAJAMY_Development_History_Package_2026-11-28.zip and other historical ZIP packages in the repository; their filenames are known, but this register does not yet claim their binary contents have been inspected.
- Recover source documents behind MTH-FRC / MTH-CPM / MTH-POM / MTH-FSR / MTH-GOC.

### Gate B — Build the canonical master index
- Assign a stable topic ID to every original topic.
- Map each topic to its source files, versions, claims, proofs, experiments and intended volume.
- Identify duplicates and choose a canonical source without deleting historical copies.
- Reconcile the former 1A chapters 5–10 with the user's current three-volume architecture.

### Gate C — Audit mathematical status
- Check every theorem, lemma, conditional proof and numerical claim against its original inputs.
- Verify proof dependencies and all edge cases.
- Re-run computational experiments only when their executable sources, inputs and environment are available; record actual run IDs and logs.
- Mark each claim as current, conditional, reported, open, imported, verified-within-scope or superseded.

### Gate D — Lock the Mathematics volume
- Only after Gates A–C, finalize chapter names and order.
- Write foundations in a self-study progression; place each recovered mathematical line in a dedicated chapter sequence.
- Include proof companions, worked examples, limitations, exercises and references.
- Perform an independent completeness review against the master topic register.

## 9. Current recovery outcome and limitation

**Recovered in readable form now:** the 14-page PAJAMY FLP V0.1 dossier; the EXP-MATH-005 README, cell-cover CSV and JSON certificate; and the EXP-MATH-007 repository's working TOC, theorem inventory, proof audits and provenance reports.

**Not recovered in readable primary-source form now:** the verbatim full original 1A table of contents; the source documents defining CTP; the full expansions of the five MTH identifiers; and a programme-wide list of every earlier PAJAMY mathematical idea and its proof.

The repository contains a file named PAJAMY_Development_History_Package_2026-11-28.zip and further historical ZIP packages. Their presence is recorded, but no claim is made that the contents have been inspected in this pass. The next source package should be opened and indexed before claiming that Gate A is complete.

This register is therefore a reliable first recovery index, **not a final statement that all PAJAMY mathematics has been found or audited**.


## 3.1 EXP-MATH-007 mathematical status snapshot (cross-reference to its dedicated archive)

The current EXP-MATH-007 source register and theorem inventory record the following, with scope limits:

- **Finite-grid result:** V0.6 has an exact weighted-clique-cover certificate with optimum 24 on the specified q=16 finite grid. This is not a continuous-domain proof.
- **Continuous base interval:** \(N^*(t)=24\) for \(0<t\le1\), using the C24 witness and the P25-EQ equality-rigidity fact from Nurmela–Östergård (1999). P25-EQ is an imported published computer-assisted proof dependency; the project has not reproduced the original exhaustive search.
- **Parameter scaling family:** for square \([0,4s]^2\), separation \(s\), and excluded-hole radius \(r\), the archive records \(N^*(s,r)=24\) when \(s>0\) and \(0<r\le s\), by normalization to the base case.
- **Exact case \(t=2\):** V0.23 records a domain-specific proof of \(N^*(2)=16\) using lobe/seam decomposition, clearance-capacity lemmas, case analysis and a matching witness.
- **Exact case \(t=\sqrt8\):** the archive records \(N^*(\sqrt8)=4\).
- **Empty-domain threshold:** the archive records \(N^*(t)=0\) for \(t>\sqrt8\).
- **Other parameter ranges:** most are not established exactly; keep their lower/upper bounds as bounds rather than assigning an optimum.
- **Continuous general bound:** Oler's 1961 result gives an upper bound of 27 in the recorded setting; it does not by itself close the general optimum.
- **NO99 reproduction limit:** reconstruction/verifier checks over 136 D4 orbit records are not equivalent to reproducing the original 75,112,674-combination elimination.

Every one of these claims remains governed by the EXP-MATH-007 archive's detailed theorem, dependency and provenance audits. Do not transfer these packing results to FLP or CTP without a separate theorem proving that transfer.


## 10. Original PAJAMY chat recovery update — 7 December 2026

A substantial historical conversation excerpt was supplied directly by the user on 7 December 2026 and registered as [PAJAMY_ORIGINAL_CHAT_RECOVERY_AND_FLp_MATHEMATICAL_LINEAGE_2026-12-07_TH.md](PAJAMY_ORIGINAL_CHAT_RECOVERY_AND_FLp_MATHEMATICAL_LINEAGE_2026-12-07_TH.md).

The excerpt recovers the described scope of **PAJAMY — Master Development History V1.0**, dated 28 November 2026, 19 pages. It records that this history covered the original innovation/system direction, FLP and CTP, Geometry Engine, Optimizer, Verifier, GIS, data import, Offline operation, versions V0.1–V0.5.2, defect/correction history, readiness and first real-plot test planning. It explicitly did not claim to be a complete raw transcript or complete source-code archive and stated that separate PROUVÉ mathematics and seagrass work were excluded.

The same conversation excerpt supplies a chronological account of:
- FLP Mathematical Foundation & Proof Notebook V0.1 (24 pages; theorem headings and chapter plan recovered, proofs still require the actual DOCX);
- FLP Implementation-to-Proof Notebook V0.2 (25 pages; source-reference transcription, not byte-identical production source; 19/19 reported assertions; a defect-detection case and verifier limitations);
- FLP audit V0.2.1–V0.3 (reported BLOCKED reproducibility, fixture-level bound tests, adversarial geometry findings, conditional finite-search coverage; reported 37 PASS, 6 DETECTED, 0 FAIL);
- later discovery of PS-FU01 archives and source files, with unresolved matching of 1,742, 1,000 and 1,754 point counts and no verified fresh rerun recorded in the pasted history.

**Evidence rule:** the user's pasted chat is a direct historical conversational source for what was said. It does not provide the raw DOCX/ZIP/CSV/source bytes or independently verify the old test summaries. The named artifacts remain listed as awaiting binary recovery and forensic/rerun audit.

### 10.1 CTP terminology correction

The original PAJAMY conversation uses **CTP** for the non-flat/terrain and contour extension, including the M9 extension step. The user has explicitly clarified that CTP is the intended and correct topic name; the earlier use of “DLP” was a verbal slip, not a separate research line.

Therefore the programme has one terrain-related topic ID: **CTP**. Do not preserve DLP as a separate line, synonym, alternate acronym, or unresolved second topic. The exact full expansion of CTP, formal problem statement, variables, mathematical model, theorem statements and proof status still require the original CTP source manuscript. This correction resolves the label only, not the mathematical content.

### 10.2 Effect on the programme-wide recovery status

The original conversation substantially improves recovery of the FLP/system chronology and the evolution of its mathematical closure work. It does **not** yet recover the complete Mathematics TOC, all prior mathematical topics, all theorem proofs, or the raw files named in the chat. The programme-wide inventory therefore remains open. No topic is to be discarded on the basis of missing files or incomplete proof status.


### 10.3 PAJAMY / PROUVE_SPATIAL filename relationship

The recovered original-chat excerpt states that the PAJAMY V1.0 history excluded the separate PROUVÉ mathematics project. The same excerpt later names PS-FU01 implementation archives with a `PROUVE_SPATIAL_V0.x` prefix. Preserve this apparent naming overlap as an unresolved provenance issue. It does not justify merging the separate PROUVÉ mathematics research line into PAJAMY, nor does it justify renaming the PS-FU01 files. Inspect the original V1.0 document and ZIP manifests before deciding how the system/archive naming is related.


### 10.4 PS-FU01 source-recovery pass — 7 December 2026

The PS-FU01 Library release archives V0.1–V0.5.2 and standalone V0.2/V0.3 geometry engines, V0.4/V0.4.1 optimizers, and two verifier implementations have been located. Readable source/report text is now inventoried in [PS_FU01_SOURCE_RECOVERY_INDEX_AND_AUDIT_2026-12-07_TH.md](PS_FU01_SOURCE_RECOVERY_INDEX_AND_AUDIT_2026-12-07_TH.md).

The V0.4.1 report records a best-found 1,754-point feasible layout, 64/64 archived tests, two verifier passes and a family-specific upper bound of 1,880. These are historical report claims, not freshly rerun results. The currently rendered V0.4.1 CSV preview exposes 1,000 point rows, so it is not yet reconciled with the 1,754-point verifier report. The raw ZIPs are listed in Library but raw-byte materialization was denied.

A static source review also finds that V0.4's `lattice_upper_bound` uses `ceil(quotient - 1e-12)`; V0.4.1 imports that same routine. A fixed epsilon subtraction can understate the exact ceiling for quotients just above an integer. Therefore the reported 1,880 bound needs a rigorous outward-rounding audit before it is treated as a certified integer upper bound. No source was modified and no fresh optimizer/verifier run is claimed.


## 10.5 Explicit correction from the user — CTP is the only correct label

On 7 December 2026, the user clarified: the intended acronym is **CTP**; “DLP” was only a verbal slip. All earlier entries that recorded DLP as a possible separate topic or unresolved alternative are superseded by this correction. The programme-wide register now retains CTP as the sole terrain-related topic ID. The acronym's full expansion and mathematical content remain source-recovery tasks.
