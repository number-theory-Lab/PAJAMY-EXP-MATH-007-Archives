# P.A.R.A.M.Y / PAJAMY EXP-MATH-007
# Certificate Provenance Audit — IN-001 ถึง IN-014
วันที่ตรวจ: 6 ธันวาคม 2026

สถานะ: **archive identity และ file-to-claim mapping completed (first pass)**; independent verifier reruns ยังแยกติดตามต่างหาก

---

## 1. หลักการบันทึก provenance

รายงานนี้ชี้กลับไปยัง ZIP ต้นฉบับ V0.1–V0.16 สำหรับผล IN-001 ถึง IN-014 โดยบันทึก (1) ชื่อ ZIP และขนาด, (2) GitHub blob SHA-1 ของ ZIP, (3) ไฟล์ proof/witness/certificate/verifier/log ที่เกี่ยวข้อง และ (4) ขอบเขตการตรวจของแต่ละใบรับรอง

**คำเตือนเรื่อง hash:** ค่าในตารางคือ GitHub Git blob SHA-1 ที่ได้จาก GitHub file-content response ไม่ใช่ SHA-256 ของ ZIP และไม่ใช่ SHA ของสมาชิกไฟล์ภายใน ZIP. ใช้เป็น content identifier ของ archive ที่แน่นอนใน repository; ห้ามติดป้ายค่าเหล่านี้ว่า SHA-256.

---

## 2. Archive register: ZIP ต้นฉบับ V0.1–V0.16

| รุ่น | ชื่อไฟล์ ZIP | ขนาด (bytes) | GitHub blob SHA-1 |
|---|---|---:|---|
| V0.1 | PAJAMY_EXP_MATH_007_POND_V0_1.zip | 4,459 | bc58c485405ef038e2f5537007293103e5720d72 |
| V0.2 | PAJAMY_EXP_MATH_007_POND_V0_2.zip | 5,085 | ba0374306d1611661e65832d06a8886348a24426 |
| V0.3 | PAJAMY_EXP_MATH_007_POND_V0_3_AREA_BOUND.zip | 4,694 | 58e324fc42934041275d601b31409de021ccaf3e |
| V0.4a | PAJAMY_EXP_MATH_007_V0_4_CANDIDATE_SEARCH.zip | 7,923 | af12975bcba2643fc36be86a371b3aaa091d21a1 |
| V0.4b | PAJAMY_EXP_MATH_007_V0_4_NEXT.zip | 7,913 | 6bb17ee1056075f40ec40cc324dfcf39197ec36d |
| V0.4c | PAJAMY_EXP_MATH_007_V0_4_REFINEMENT_1_12_1_16.zip | 7,273 | 787e03e0807b781e6b412ddb489b64b7cb437a0c |
| V0.5 | PAJAMY_EXP_MATH_007_V0_5_SYMMETRY_CLIQUE_BNB.zip | 18,838 | 786ebd2cda2d1747b0d281bf1d81375a7f2724a0 |
| V0.6 | PAJAMY_EXP_MATH_007_V0_6_BRANCH_CLOSURE.zip | 24,696 | bddee08ea8365a564c24bc7dc8e595c340e43498 |
| V0.7 | PAJAMY_EXP_MATH_007_V0_7_CONTINUOUS_BOUND.zip | 17,446 | e95fd86efeacf248383dcff976635f4d571c8696 |
| V0.8 | PAJAMY_EXP_MATH_007_V0_8_CONTINUOUS_HOLE_STUDY.zip | 22,063 | 0a4ff0617d8fd45ba9582be07c781cb8d6dbf8cd |
| V0.9 | PAJAMY_EXP_MATH_007_V0_9_CONTINUOUS_RESEARCH.zip | 31,777 | c85c24d3f75864d7d35f19028b7dfc8434cd44c9 |
| V0.10 | PAJAMY_EXP_MATH_007_V0_10_OLER_AUDIT.zip | 13,662 | 356dbb8417ce8257cf083eecbca36521066effbb |
| V0.11 | PAJAMY_EXP_MATH_007_V0_11_ANNULAR_COMPLEX.zip | 26,953 | 21f42d54b6b4d3a15c111b1cd60635fb2b640c40 |
| V0.12 | PAJAMY_EXP_MATH_007_V0_12_UNIVERSAL_COMPLEX.zip | 66,421 | 37c7002e470f55c8a0251ff49c9782988ee8b88f |
| V0.13 | PAJAMY_EXP_MATH_007_V0_13_UNIFORM_CONTROL.zip | 46,950 | cf4859c74b0fe377374c3a9ea6405fb510cf52ca |
| V0.14 | PAJAMY_EXP_MATH_007_V0_14_BOUNDARY_AUDIT.zip | 27,498 | 5170efe47161c31042f52f3cd0aace70d7297977 |
| V0.15 | PAJAMY_EXP_MATH_007_V0_15_TRIANGULATION_CYCLE.zip | 29,285 | 5d04f716a4ec2089aec2972457a66b43cc133025 |
| V0.16 | PAJAMY_EXP_MATH_007_V0_16_HULL_CONTAINMENT.zip | 20,627 | 02369669d671fa58b285565b06f64c2671a29c02 |

Archive member names and uncompressed byte sizes below were read from the ZIP central directory. For duplicate basenames, the complete inner path must be used when citing an individual member.

---

## 3. File-to-claim provenance register

### IN-001 — C24 feasible witness (V0.1)
Primary archive members: EXP_MATH_007_CANDIDATE_24.csv (815 bytes), EXP_MATH_007_certificate.json (2,416 bytes), PAJAMY_EXP_MATH_007_POND_V0_1.red (8,714 bytes). V0.16 contains a later independent integer witness witness24.csv (100 bytes) and verify_v016.py (6,812 bytes). The V0.16 verifier rechecked the 24 points and all 276 pair distances. Legacy V0.1 RED execution was not rerun in this pass.

### IN-002 — Diameter-cover pigeonhole bounds (V0.1–V0.2)
V0.1 members: EXP_MATH_007_COVER_60_CELLS.csv (3,609 bytes), certificate JSON (2,416 bytes). V0.2 members: EXP_MATH_007_COVER_32_CELLS.csv (2,513 bytes), certificate JSON (2,001 bytes), INDEPENDENT_AUDIT.txt (823 bytes). These map the 60-cell and 32-cell covers, respectively. Their use requires hole radius at least 1; each retained cell has squared diameter 1/2 or 8/9, strictly below 1. The original RED/cover checks were not rerun here.

### IN-003 — Theorem AB-01 area bound (V0.3)
Members: PROOF_TH.md (5,473 bytes), certificate.json (861 bytes), PAJAMY_EXP_MATH_007_V0_3_AREA_BOUND.red (951 bytes). The analytic proof is the primary evidence; JSON is a result record and RED is an execution artifact. The area deduction gives N≤30; it is weaker than the Oler bound 27. RED was not rerun here.

### IN-004 — Finite-grid q=8, q=12, q=16 certificates (V0.4–V0.7)
q=8 / V0.4a: candidate_grid8.csv (565 bytes), VERIFY_GRID8_CANDIDATE.red (10,942 bytes), run_candidate_search.py (4,500 bytes), search_result.json (1,641 bytes), SEARCH_RUN_LOG.txt (348 bytes), GRID_SEARCH_AUDIT.json (936 bytes).
q=12/q=16 / V0.4b: grid12_witness.csv (427 bytes), grid16_known_witness24.csv (661 bytes), audit_witness.py (1,199 bytes), feasibility25_q16.py (3,511 bytes), EXECUTION_LOG.txt (882 bytes), q16_25_best_infeasible.csv (144 bytes).
Refinement / V0.4c: search_grid.py (4,173 bytes), GRID_SEARCH_LOG.txt (827 bytes).
q=16 exact certificate / V0.6: exact_clique_cover_certificate_q16.json (44,918 bytes), weighted_cliques_644.csv (23,926 bytes), verify_exact_certificate.py (8,576 bytes), exact_verification_result.json (7,940 bytes), PROOF_TH.md (3,295 bytes), EXECUTION_LOG.txt (1,208 bytes), q16_witness24.csv (661 bytes).
Scope correction / V0.7: FINITE_GRID_PROOF_Q16.md (3,295 bytes), CONTINUOUS_BOUND_PROOF_TH.md (4,732 bytes), verify_continuous_bound.py (753 bytes).
The q=16 certificate must check all 644 cliques, weights, candidate coverage coefficients, and total weight. V0.7 scope correction expressly prevents using the finite-grid cover as a continuous proof. No q=8/q=12 solver or q=16 exact verifier was rerun in this audit pass.

### IN-005 — Oler continuous upper bound 27 (V0.7/V0.10)
V0.7 members: CONTINUOUS_BOUND_PROOF_TH.md (4,732 bytes), verify_continuous_bound.py (753 bytes). V0.10 members: THEOREM_AUDIT_OLER_1961_TH.md (6,010 bytes), verify_oler_bound.py (728 bytes), SOURCE_REGISTER.csv (647 bytes), CLAIM_STATUS.csv (955 bytes). Oler is an imported theorem; the project proof handles the convex-hull area/perimeter containment and integer comparison. A helper verifier does not verify Oler's published theorem. Oler's original hypotheses were checked against the primary source; V0.10 helper verifier was not rerun.

### IN-006 — Alternate continuous bounds 30/32 (V0.8–V0.10)
V0.8 members: DOMAIN_DECOMPOSITION_AND_CERTIFICATES_TH.md (3,232 bytes), continuous_cover_32_cells.csv (1,190 bytes), verify_continuous_bounds.py (2,124 bytes), verify_continuous_witness.py (2,314 bytes), and their run logs. V0.10 includes verify_continuous_integral_cover.py (1,145 bytes) and RESULTS_REPORT_TH.md (2,474 bytes). The 32-cell certificate is traceable to a rational partition. The full integral-cover derivation and verifier rerun remain open. Both bounds are weaker than IN-005.

### IN-007 — Annular C24 simplicial complex (V0.11)
Members: ANNULAR_COMPLEX_C24_TH.md (2,081 bytes), FOLKMAN_GRAHAM_AUDIT_TH.md (5,628 bytes), verify_annular_complex.py (4,089 bytes), annular_complex_triangles.csv (430 bytes), ANNULAR_COMPLEX_AUDIT_LOG.txt (624 bytes), V0_11_RESULT_MANIFEST.json (964 bytes), SHA256SUMS.txt (2,103 bytes), witness24_rational.csv (199 bytes). These identify the specific C24 incidence certificate V=24, E=48, F=24, chi=0, area=12, P=24. This is witness-specific, not a universal annular construction. The complex verifier was not rerun here.

### IN-008 — Universal Hole-Aware Subcomplex (V0.12)
Members: UNIVERSAL_HOLE_AWARE_CONSTRUCTION_TH.md (8,496 bytes), hole_aware_complex.py (5,476 bytes), verify_complex_certificate.py (11,034 bytes), FG_THEOREM_AUDIT_TH.md (3,006 bytes), parent_triangulation_C24.csv (562 bytes), vertices.csv (248 bytes), edges.csv (439 bytes), triangles.csv (322 bytes), construction_report.json (544 bytes), exact_certificate_audit.json (871 bytes), CONSTRUCTION_RUN_LOG.txt (545 bytes), COMPLEX_AUDIT_LOG.txt (852 bytes). The files identify a finite construction and its input/output audit; they do not establish connectedness, annular topology, chi=0 or a uniform F-G bound. The verifier was not rerun here.

### IN-009 / IN-010 / IN-011 — Pure complex, dangling-edge lemma, triangulation controls (V0.13–V0.14)
V0.13 members: UNIFORM_APCHI_CONTROL_TH.md (11,226 bytes), COUNTEREXAMPLES_AND_TOPOLOGY_TH.md (2,774 bytes), build_pure_complex.py (4,249 bytes), verify_pure_complex.py (10,408 bytes), verify_uniform_bounds.py (1,179 bytes), parent_triangles.csv, vertices.csv, edges.csv, triangles.csv, and audit/build report JSON files. These map construction, no-dangling-edge checks, and finite geometric ledgers. The dangling-edge delta identity is analytic and does not require a solver. The verifier scripts were not rerun here. The term pure must retain the project-specific meaning no dangling 1-simplex; isolated vertices may remain.

### IN-012 — Boundary decomposition / cut-perimeter counterexample (V0.14)
Members: BOUNDARY_EDGE_DECOMPOSITION_TH.md (8,697 bytes), UNIFORM_BOUNDARY_CONTROL_TH.md (5,135 bytes), verify_boundary_certificate_v014.py (6,409 bytes), boundary_audit_C24.json (2,044 bytes), edge_ledger_C24.csv (2,672 bytes), kept_triangles_C24.csv (469 bytes), parent_triangulation_C24.csv (577 bytes), V0_14_CHECK_LOG.txt (2,505 bytes). The ledger identifies the C24-specific outer=16, cut=8, total=24 decomposition. This refutes a universal cut≤2π conjecture, not all perimeter methods. The V0.14 verifier was not rerun here.

### IN-013 — One-edge-flip local minimum / shortest separating cycle (V0.15)
Members: TRIANGULATION_LOCAL_OPTIMUM_TH.md (4,126 bytes), SHORTEST_SEPARATING_CYCLE_TH.md (3,795 bytes), verify_parent_triangulation.py (2,655 bytes), verify_shortest_cycle.py (2,171 bytes), verify_one_flip_local_minimum.py (1,181 bytes), one_flip_neighborhood.csv (7,387 bytes), shortest_cycle_certificate.json (2,889 bytes), eligible_separator_edges.csv (3,175 bytes), core.py (11,392 bytes), search_triangulations.py (3,553 bytes), triangulation_search_summary.json (1,344 bytes), V0_15_CHECK_LOG.txt (1,363 bytes). These artifacts are limited to the C24 candidate vertices and the stated one-flip neighborhood. Neither result is a universal/global optimization theorem. The V0.15 verifier suite was not rerun here.

### IN-014 — Convex-hull containment (V0.16)
Members: STRUCTURAL_HULL_THEOREM_TH.md (12,394 bytes), verify_v016.py (6,812 bytes), witness24.csv (100 bytes), structural_bound_certificate.json (1,423 bytes), CLAIM_STATUS.csv (723 bytes), SOURCE_REGISTER.csv (458 bytes), V0_16_CHECK_LOG.txt (525 bytes). Proof audit is closed: separating hyperplane, D4 reduction, two cap-area cases, convex-perimeter monotonicity, collinear branch, Oler weak-admissibility and exact final integer inequalities were checked. Verifier logic was rerun: 24-point witness, 276 pair checks, exact integer comparisons, and 20,001 angular sanity samples all passed. The angular scan is not the universal proof.

---

## 4. Rerun status: not the same as archive provenance

| รายการ | Source provenance | สิ่งที่ rerun ใหม่ในรอบนี้ | สิ่งที่ยังไม่ได้ rerun |
|---|---|---|---|
| IN-001 | V0.1 CSV/JSON/RED; V0.16 witness | C24 verifier logic in V0.16 | legacy V0.1 RED |
| IN-002 | V0.1/V0.2 cell CSV + certificates | no new run | legacy RED/cover checks |
| IN-003 | V0.3 proof + JSON + RED | analytic proof scope reviewed | legacy RED |
| IN-004 | V0.4–V0.7 solver/certificate artifacts | finite/continuous scope distinction checked | q8/q12 solver runs; q16 exact verifier |
| IN-005 | V0.7 proof; V0.10 audit | Oler hypotheses checked against primary literature | V0.10 helper verifier |
| IN-006 | V0.8/V0.10 proofs, covers, verifiers | source mapping | integral-cover verifier |
| IN-007 | V0.11 incidence ledger/verifier | source mapping | annular-complex verifier |
| IN-008 | V0.12 construction/verifier/data | source mapping | complex verifier |
| IN-009–011 | V0.13 proof/verifier/data | source mapping and analytic identity review | complex/uniform-bound verifier suite |
| IN-012 | V0.14 ledger/verifier/log | source mapping | V0.14 verifier |
| IN-013 | V0.15 neighbor/cycle certificates/verifiers/log | source mapping | V0.15 verifier suite |
| IN-014 | V0.16 proof/witness/JSON/log | proof-level audit and verifier logic rerun | no extra global computation needed for this theorem |

**Conclusion:** Archive provenance and file-to-claim mapping are now recorded for IN-001–IN-014. However, the verifier reruns for V0.1–V0.15 have not all been performed in this pass. Therefore, do not claim that every historical computation has been independently reproduced.

---

## 5. Gate before starting IN-019–IN-032

1. For every IN-001–IN-014 claim, keep the claim → ZIP blob SHA-1 → internal proof/certificate/verifier path link.
2. Run verifiers not requiring external solvers first; record stdout, exit code, Python/interpreter version and exact input files.
3. For REDLOG/MILP/solver-dependent packages, record dependency/version, model input, solver status/gap and archived log. If the original solver is unavailable, state the reproduction limitation; do not replace it with heuristic output.
4. q8/q12/q16 must remain separate; q16 exact certificate must check coverage of every finite-grid candidate vertex with exact arithmetic.
5. IN-014 is closed. Do not rerun the angular scan as though it were the proof.
6. Begin IN-019–IN-032 only after the verifier/run-status of IN-001–IN-013 has been reconciled and each remaining limitation is explicitly accepted.

---

## 6. Project reference documents

- Theorem–Lemma Inventory V0.1–V0.23: https://github.com/number-theory-Lab/PAJAMY-EXP-MATH-007-Archives/blob/main/THEOREM_LEMMA_INVENTORY_V0_1_TO_V0_23_2026-12-06_TH.md
- Proof-Level Audit Sheets IN-001–IN-018: https://github.com/number-theory-Lab/PAJAMY-EXP-MATH-007-Archives/blob/main/PROOF_LEVEL_AUDIT_SHEETS_IN001_IN018_2026-12-06_TH.md
- Working Master TOC: https://github.com/number-theory-Lab/PAJAMY-EXP-MATH-007-Archives/blob/main/MASTER_TOC_VERSION_CROSSWALK_WORKING_2026-12-06_TH.md
