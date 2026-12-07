# PAJAMY — Programme Scope, Three-Volume Architecture & Mathematics TOC (Working Draft)
**Date:** 6 December 2026  
**Status:** Working synthesis; not a locked final TOC and not a complete historical recovery.

## 1. Programme-level framing

PAJAMY is a broader mathematical research programme with multiple topics, models, proofs, experiments and open problems. EXP-MATH-007 is **one topic in that programme**. It is a continuation of an older important geometry/packing problem that was previously treated but not fully resolved; the current Math 007 line has made substantial progress, including exact results in specified cases, and remains open to further extension. It must not be presented as PAJAMY's origin, sole mathematical idea, or only proved work.

The user has specifically recalled another direction, **CTP**, concerned with non-flat terrain/gradient structures—for example mountain-like surfaces, sloped channels/valleys and plateau-like terrain. This draft records that direction as a real historical topic, but does not invent its formal mathematical definition, variables, theorem statements or proof status. Those must be recovered from source documents.

## 2. Three-volume structure

### Volume I — Mathematics: foundational self-study and theorem book
**Role:** the most foundational volume. It defines the mathematical language, models, assumptions, lemmas, proofs, limitations and open problems behind the programme's mathematical directions. It is not merely a report of the latest project.

### Volume II — Research: problem history, experiments and evidence
**Role:** document why each problem was selected, prior work, research questions, methods, experiments, failed routes, computational evidence, comparisons, reproducibility, and the status of claims. It should link back to Volume I for formal proofs.

### Volume III — Innovation: systems, algorithms and practical realization
**Role:** explain how mathematical models become algorithms, certificates, interfaces, workflows or applications; include architecture, input contracts, validation, usability and field testing. It must not claim that software validation alone proves a mathematical theorem.

**Cross-volume rule:** Volume I establishes mathematics; Volume II documents research and evidence; Volume III documents implementation and application. Each volume may reference the others, but must not silently substitute one type of evidence for another.

## 3. Mathematics volume — proposed working table of contents

This is a provisional structure designed to accommodate the recovered lines without pretending the original master TOC has already been fully reconstructed.

### Part I — Foundations and research standards
1. PAJAMY mathematics: scope, history and multiple research directions
2. Mathematical modelling: domain, variables, constraints and objective
3. Sets, geometry, distance, boundary and obstacle conventions
4. Feasibility, lower bounds, upper bounds and optimality
5. Proof types, imported results, exact certificates and computational evidence
6. Reproducibility, counterexamples, limitations and claim-status labels

### Part II — Flat-Land Planning (FLP)
7. FLP model and input contract
8. Point placement under minimum separation
9. Rectangular and thin-strip cases
10. L-shaped and concave domains
11. Irregular domains, obstacles, holes and multipart regions
12. Feasible layouts versus upper bounds and optimality certificates
13. Grid methods, interval Branch-and-Bound and CAD/REDLOG: mathematical scope and evidence
14. Historical EXP-MATH-001–004: statements, conditions, unresolved deductions and status

### Part III — Non-flat terrain / gradient direction (CTP; source recovery required)
15. CTP historical motivation and original problem statement
16. Formal terrain representation: surface, elevation, slope/gradient and admissible region (to be defined from original source)
17. Mountain, sloped-channel/valley and plateau examples (only after source/model verification)
18. Constraints, objective and candidate mathematical invariants
19. Existing lemmas/proofs and computational experiments (source audit required)
20. Limits, counterexamples, unresolved cases and links to innovation volume

**Editorial warning:** Chapters 15–20 are placeholders for recovered original mathematics, not claims that these definitions or results have already been proved.

### Part IV — Earlier geometric packing and related problems
21. Historical problem register and lineage
22. EXP-MATH-005 U-shaped domain: model and 16-point witness
23. EXP-MATH-005 cover construction and current bounds \(16\le N^*\le28\)
24. What remains unproved: cover validity, matching assumptions and optimality gap
25. Compare problem families without transferring results across domains

### Part V — EXP-MATH-007: square with circular excluded region
26. Model \(Q=[0,4]^2\), centre \(c=(2,2)\), excluded open disk and separation condition
27. C24 witness, boundary convention and first bounds
28. Finite-grid models, symmetry, conflict graphs and exact certificates
29. Continuous-domain bounds, holes and literature dependencies
30. Annular/simplicial complex constructions and counterexamples (V0.11–V0.16)
31. Convex-hull, augmentation and parameter-family results (V0.16–V0.20)
32. Exact case \(t=2\): lobes, seams, clearance lemmas and \(N^*(2)=16\) (V0.21–V0.23)
33. Exact results, partial bounds and open parameter intervals
34. NO99 P25-EQ dependency, source/data verification and reproduction status
35. Extension roadmap: new parameter ranges, stronger bounds and independent proof routes

### Part VI — Synthesis, certification and future mathematics
36. Cross-topic theorem map: which results are local to which model
37. Proof/certificate standards and independent verification
38. Superseded arguments, negative results and lessons learned
39. Open-problem catalogue ranked by mathematical importance and tractability
40. Research directions and conditions for promoting a conjecture to theorem

### Appendices
A. Complete notation and terminology register  
B. Theorem/lemma inventory with hypotheses, proof, first source/version and status  
C. Exact coordinates, rational certificates, CSV/JSON and verifier specifications  
D. Historical version chronology and claim-supersession log  
E. Imported theorem and literature dependency register  
F. Computational experiments, logs, environments and reproduction instructions  
G. Counterexamples, failed proof routes and limitation cases  
H. Source register: original TOCs, conversation dossiers, documents, archives and hashes

## 4. Current source-backed status snapshot

| Topic / item | What current records support | Status / handling |
|---|---|---|
| PAJAMY programme | Multiple mathematical directions; earlier work is broader than Math 007 | Programme-wide master TOC still needs source recovery |
| FLP | Point placement / planting layout with geometry, spacing, boundaries and obstacles; historical dossier and validation specification | Keep; separate theorem and implementation status |
| CTP | User recalls non-flat terrain/gradient mathematics with mountain, sloped channel and plateau examples | Keep as a named historical line; formal source audit pending |
| EXP-MATH-001 | Thin rectangle; conditional upper-bound argument and 5-point witness | Preserve as conditional until source inputs/units are reconciled |
| EXP-MATH-002 | L-shaped domain, reported count 9 | Open; overlap/common-corner deduction not proved in dossier |
| EXP-MATH-003 | Irregular domain with obstacles; conditional diameter argument | Conditional; actual diameter and feasible point not source-verified |
| EXP-MATH-004 | Synthetic image-derived geometry, reported 700 layout and 973 upper bound | Reported/unverified; no complete coordinate list or upper-bound derivation in dossier |
| EXP-MATH-005 | U-shape, 16-point witness and 28-cell cover | \(16\le N^*\le28\); not certified optimum; keep separate |
| EXP-MATH-007 | Versioned square-with-hole packing line, V0.1–V0.23; exact results in stated cases | Keep and continue; one topic within PAJAMY, not whole programme |
| PROUVÉ Spatial | Agricultural software line | Separate innovation volume; software test does not imply theorem proof |

## 5. What to keep, develop, park or exclude

### Keep in the mathematical archive
- Every original problem statement, theorem, proof, counterexample, witness, certificate and version record.
- Results even when later superseded, but label them as historical or invalidated rather than presenting them as current.
- FLP, CTP, EXP-MATH-001–005 and EXP-MATH-007 as distinct topic records.
- Negative results, proof gaps and conditional conclusions: they preserve the real research trail.

### Develop next
1. Recover the **original complete PAJAMY mathematics table of contents** and any earlier mathematics book/document, not just the FLP dossier.
2. Recover CTP's source document(s): exact acronym expansion, model, variables, hypotheses, diagrams/examples, theorem statements, proofs and experiment results.
3. Create a programme-wide Topic Register: topic ID, original title, source, mathematical model, results, proof status, current value, next task and destination volume.
4. Audit earlier proved concepts topic by topic, separating complete proof, partial proof, solver evidence, conjecture and superseded result.
5. Reconcile the three volumes and use Volume I as the common formal mathematical reference.
6. Complete line-by-line audits of scripts, CSVs, JSON certificates and source dependencies before locking the mathematics book.
7. For Math 007, retain its current theorem inventory and continue the open NO99 reproduction/source tasks and parameter-range research without inflating its scope.
8. For FLP and CTP, formalize the mathematical models first; then test whether existing proofs actually cover the intended geometry/terrain classes.

### Park, do not discard
- Unverified solver results, proposed algorithms and incomplete proof routes: retain in a clearly labelled evidence/history section until checked.
- Ideas with no recoverable source: mark “source recovery pending”; do not manufacture a proof or erase the topic.

### Exclude from the mathematics volume's theorem claims
- PROUVÉ Spatial UI/PWA/software success as a mathematical proof.
- A certificate from one domain as evidence for another domain without a transfer theorem.
- Claims of global optimality based only on a witness, finite grid, heuristic, solver report or expected output.
- Novelty claims before literature comparison.

No mathematical topic should be permanently “discarded” at this stage. The responsible action is classification, not deletion.

## 6. Priority work plan

**Gate 1 — Recover history:** full original TOC, mathematics volume drafts, CTP materials, earlier proof documents and attachments.  
**Gate 2 — Build master topic register:** list every topic before choosing final chapter placement.  
**Gate 3 — Proof-status audit:** inspect each topic's exact source and mark theorem/proof/evidence/open status.  
**Gate 4 — Lock three-volume architecture:** confirm what belongs in Mathematics, Research and Innovation; assign cross-references.  
**Gate 5 — Write Volume I:** foundational chapters first, then each topic in a self-study format with definitions, assumptions, line-by-line derivations, proof, use conditions, limitations and exercises.  
**Gate 6 — Finish reproduction and verification:** run checkers only when execution is actually performed; record environment, input hashes and logs.  
**Gate 7 — Novelty and completeness review:** literature comparison, independent proof review and final open-problem list.

## 7. Scope and limitations of this draft

This document combines:
- repository-backed facts from the EXP-MATH-007 archive and its current historical register/crosswalk;
- user-provided clarification that PAJAMY mathematics includes other directions such as CTP and broader earlier proved concepts;
- editorial recommendations for a three-volume structure.

It does **not** claim to have recovered the complete original PAJAMY TOC or all CTP proof content. The next correct step is to ingest and audit those original sources, then replace the placeholder chapters with exact source-grounded titles and theorem records.



---

## 8. Historical 1A / Monograph reconciliation and original TOC recovery status

The PAJAMY FLP V0.1 dossier records four earlier document roles: (1) the 1A Mathematical Self-Study Textbook, (2) the Mathematical Research Monograph, (3) Innovation & System Design, and (4) Research & Operations. The user's current direction is three volumes. The working consolidation is therefore:

- **Mathematics volume** = the foundational/self-study function of 1A plus the rigorous theorem/proof function of the Mathematical Research Monograph.
- **Research volume** = research history, protocol, experiments, operational evidence and final research reporting.
- **Innovation volume** = system design, algorithms, implementation and validation.

This is an editorial consolidation, not proof that the former four documents were completed. The old dossier confirms that the original 1A full TOC was not present in the recovery context. It only preserves structural clues: the mathematical core spans chapters 5–10, with deeper audits on chapters 5, 7, 9 and 10, and five audit identifiers MTH-FRC, MTH-CPM, MTH-POM, MTH-FSR and MTH-GOC. The full titles and acronym expansions remain unrecovered.

The programme-wide topic and proof status register is maintained separately at [PAJAMY_MASTER_TOPIC_AND_PROOF_STATUS_REGISTER_WORKING_2026-12-06_TH.md](PAJAMY_MASTER_TOPIC_AND_PROOF_STATUS_REGISTER_WORKING_2026-12-06_TH.md). Until the original 1A manuscript/TOC and CTP sources are recovered, this contents proposal must remain a working architecture, not a reconstruction of the exact historical TOC.


## 9. Historical chat recovery update — 7 December 2026

The user supplied a substantial excerpt from the original PAJAMY conversation. The extraction is recorded in [PAJAMY_ORIGINAL_CHAT_RECOVERY_AND_FLp_MATHEMATICAL_LINEAGE_2026-12-07_TH.md](PAJAMY_ORIGINAL_CHAT_RECOVERY_AND_FLp_MATHEMATICAL_LINEAGE_2026-12-07_TH.md).

The excerpt establishes a historical development sequence for the FLP line:
- PAJAMY Master Development History V1.0, dated 28 November 2026, described as a 19-page development-history document covering the system/innovation progression V0.1–V0.5.2, FLP and CTP, Geometry Engine, Optimizer, Verifier, GIS, import and offline work;
- FLP Mathematical Foundation & Proof Notebook V0.1;
- FLP Implementation-to-Proof Notebook V0.2;
- FLP Reproducibility / Bound / Search Audit V0.2.1–V0.3;
- subsequent discovery of PS-FU01 version archives and unresolved source/output count matching.

This history strengthens the source lineage for the FLP chapter sequence and for the separation between mathematical proof, computational evidence and software readiness. It does not recover all binary documents or the complete original Mathematics TOC.

### 9.1 CTP terminology correction

The user has clarified that the correct topic name is **CTP**. The earlier use of “DLP” was a verbal slip, not a separate project or alternative acronym. The Mathematics volume should contain one CTP terrain/contour line, not separate CTP and DLP topics.

The original historical chat confirms the CTP label and its role as the M9 terrain extension. The user's examples include mountain-like terrain, sloped channels/valleys and plateau-like land. The exact full expansion, original model, equations, assumptions, theorem statements and proof status still require the primary CTP source. Do not invent the acronym expansion or formal model.

### 9.2 TOC consequence

The Mathematics volume must not be reduced to the FLP notebook sequence. FLP is a source-supported mathematical direction with a partially recovered proof-development history. CTP is another terrain-related historical direction whose exact classification is pending. The other original mathematics headings and earlier proved ideas must be recovered from the complete 1A TOC and manuscript before the chapter order is locked.


## 9.3 User-confirmed correction — CTP only

On 7 December 2026, the user corrected the acronym: **CTP is the correct name; DLP was a spoken mistake**. This TOC treats CTP as the sole non-flat terrain/contour topic. No DLP chapter or separate DLP record should be created. The CTP chapter titles in this document remain placeholders until the original source manuscript and full historical TOC are recovered.
