# PS-FU01 — Source Recovery Index & Evidence Audit
**Inspection date:** 7 December 2026  
**Scope:** Library records for the PROUVE_SPATIAL / PS-FU01 FLP implementation lineage  
**Status:** Standalone source files and reports were read through the Project Files text interface; ZIP archive records were located but raw-byte extraction was denied. This is not a completed reproducibility rerun.

---

## 1. Executive recovery result

The prior chat said that the PS-FU01 V0.4.1 archive and related files had been found. A fresh recursive Library listing confirms that the following versioned archives are present as Library records:

| Library filename | File ID | Listed size (bytes) | Created (UTC) |
|---|---|---:|---|
| `PROUVE_SPATIAL_V0.1_PS-FU01.zip` | `file_000000004264821189f58a5008183ead` | 17,483 | 2026-11-18 08:59:50 |
| `PROUVE_SPATIAL_V0.2_PS-FU01.zip` | `file_00000000960482118e3a8267d435dec3` | 181,128 | 2026-11-18 09:30:59 |
| `PROUVE_SPATIAL_V0.3_PS-FU01.zip` | `file_00000000690c8211b80a9a4004a5d2bc` | 236,699 | 2026-11-18 09:42:27 |
| `PROUVE_SPATIAL_V0.4_PS-FU01.zip` | `file_0000000057508211a81dd4eb07eb76eb` | 578,942 | 2026-11-18 11:13:11 |
| `PROUVE_SPATIAL_V0.4.1_PS-FU01.zip` | `file_00000000a1788211ad5701076eae7231` | 765,439 | 2026-11-18 12:21:38 |
| `PROUVE_SPATIAL_V0.5_PS-FU01.zip` | `file_000000009b50821180318ca660e181dd` | 379,657 | 2026-11-18 13:17:58 |
| `PROUVE_SPATIAL_V0.5_BC_PS-FU01.zip` | `file_00000000d5608211952e729e887cf3d1` | 420,537 | 2026-11-18 14:08:38 |
| `PROUVE_SPATIAL_V0.5.1_FARMER_UX.zip` | `file_0000000076a4820781c7afc641317b90` | 401,030 | 2026-11-18 15:34:52 |
| `PROUVE_SPATIAL_V0.5.2_THAI_CLEAR_IMAGERY.zip` | `file_00000000e3bc8211854d5954c0d9c992` | 410,424 | 2026-11-18 16:09:01 |

**Important access limitation:** requesting raw-file materialization for the V0.4.1 ZIP and other Project-backed records returned “no authorized raw-byte materialization path.” A subsequent attempt to read the ZIP record as content also returned unavailable. Thus the ZIPs are confirmed as Library records with listed sizes, but they have not been extracted or checksum-verified in this audit.

---

## 2. Standalone files whose text was readable

The following source and evidence records were independently located in the Library and their indexed text was read/materialized. Text snapshots were placed in the current recovery workspace. They are not certified byte-identical copies of the original binary/source objects.

| File | Library file ID | Listed size | Read status |
|---|---|---:|---|
| `geometry_engine_v02.py` | `file_00000000b5f882079659998d3cfca0db` | 13,401 | Full text read (275 lines) |
| `geometry_engine_v03.py` | `file_0000000029548211b09b8a6eca3b11bf` | 12,337 | Full text read (282 lines) |
| `optimization_engine_v04.py` | `file_000000008d408211ab9ee71c3681da82` | 24,835 | Full text read (517 lines) |
| `optimization_engine_v041.py` | `file_000000000a088211a6a7e6936bd01e2a` | 21,619 | Full text read (429 lines) |
| `independent_verifier.py` | `file_0000000049d0821188ca0a1e8c9c3dfb` | 5,933 | Full text read (approx. 238 lines) |
| `independent_verifier_v2.py` | `file_00000000a36c8211b32f46090a16c793` | 9,532 | Full text read (238 lines) |
| `optimized_planting_positions.csv` | `file_00000000ae10820789e0fc1761bc698c` | 58,658 | Rendered table preview read |
| `optimized_planting_positions_v041.csv` | `file_00000000b5908211b9053345f55b6bf2` | 66,536 | Rendered table preview read |
| `planting_positions_local_xy.json` | `file_00000000b4f0821181b02d795df676c1` | 528,709 | Partial text read; long JSON was not fully extracted |
| `independent_verification.json` | `file_000000005b78821198ebe15466ca2e3b` | 747 | Full JSON text read |
| `verification_v2.json` | `file_000000004c088211856a5f2226ee30ee` | 1,084 | Full JSON text read |
| `verifier_fault_injection.json` | `file_000000000cc882079687f0bc1a9e8548` | 2,492 | Full JSON text read |
| `V04_RESEARCH_POSITION_TH.md` | `file_00000000740882118da2ade1551b6896` | 9,114 | Full text read |
| `V041_RESEARCH_POSITION_TH.md` | `file_00000000b8848211ac1e13ef2afa2dc4` | 6,723 | Full text read |
| `TEST_REPORT_TH(4).md` | `file_0000000045188207981c51c9d8ee4639` | 11,262 | Full text read |
| `TEST_REPORT_TH(5).md` | `file_0000000066c082119468d81bce8b04dc` | 11,262 | Full text read |
| `TEST_REPORT_TH(6).md` | `file_00000000b8ac8211a5e77f717d42cc77` | 8,815 | Full text read |
| `benchmark_results.csv` | `file_00000000a2208211bcaff2d11f7c5b4e` | 1,929 | Full text read |
| `controlled_benchmark_v041.csv` | `file_00000000cdc882079e00ee7d04b3c630` | 602 | Full text read |
| `FIELD_VALIDATION_PROTOCOL_TH.md` | `file_00000000cd3c82078e7ae42df445ea18` | 18,863 | Full text read |

The V0.4 reports `TEST_REPORT_TH(4).md` and `TEST_REPORT_TH(5).md` produced identical retrieved-text SHA-256 snapshots in this session. This is a duplicate-text observation, not a source-byte identity claim.

---

## 3. Recovered V0.4 and V0.4.1 results

### V0.4 — Research Validation

The readable report records:
- field area: 374.0000 m²;
- usable area after geometric clearances: 317.0334076 m²;
- crop row spacing: 0.75 m;
- within-row spacing: 0.25 m;
- V0.3 fixed-grid plan: 1,742 holes;
- V0.4 best-found rectangular crop-row lattice: 1,754 holes (+12, or about 0.689%);
- best reported angle: 0°;
- phases: 0.1 × 0.25 m and 0.675 × 0.75 m;
- V0.4 independent verifier report: 1,754 geometrically feasible points;
- reported lattice-family upper bound: 1,880 and relative gap 6.702%;
- V0.2/V0.3/V0.4 unit-test total: 44/44 PASS.

The report expressly states that the 1,880 bound applies only to the rectangular crop-row lattice family, not arbitrary free point placements, and the enumerated angle/phase grid does not prove a continuous global optimum. The equal-density square and triangular layouts are geometric comparators, not agronomically equivalent crop-row baselines.

### V0.4.1 — Advanced Search & Validation

The readable research-position note and test report record:
- V0.3 fixed: 1,742;
- phase-only: 1,754;
- orientation-only with fixed world anchor: 1,742;
- joint orientation + phase multi-start: 1,754;
- 12,960 coarse configurations and 8,160 unique refinement configurations (21,120 total);
- six multi-start seeds, one per 30° angle sector;
- fine angle step 0.25° and phase increment 1/48;
- V1 (Shapely) and V2 (Python standard library only) both reported checking 1,754 points;
- V2 reported minimum boundary clearance 0.5 m, obstacle clearance about 0.505208333 m and minimum pairwise Euclidean distance about 0.25 m;
- five fault-injection cases detected (boundary setback, obstacle intrusion, duplicate point/index, coordinate/index mismatch, non-finite coordinate);
- six robustness scenarios reported passing V2;
- automated suite: 64/64 PASS (V0.2 12, V0.3 18, V0.4 14, V0.4.1 20);
- best found 1,754, upper bound 1,880 and 6.702% gap for the specified rectangular lattice family only.

These are **archived report results**. The current session read the report and JSON records but did not freshly execute the original test suite or optimizer.

---

## 4. Important unresolved count/provenance discrepancy

The Library-rendered `optimized_planting_positions_v041.csv` view exposes rows with IDs from `V041-P00001` through `V041-P01000` (1,000 data rows in the rendered view), while the archived V0.4.1 test report and verifier JSON state that 1,754 points were verified.

The same issue appears between the V0.4 report (1,754) and the current rendered CSV view (1,000 rows). Several explanations remain possible: a preview/export cap, a separately truncated file, a non-matching CSV, or an output/report mismatch. The indexed text view and listed binary size do not establish which explanation is correct.

Therefore:
- do not call the 1,000-row preview the complete V0.4.1 output;
- do not pair it with the 1,754-point verification record yet;
- recover the full matching optimizer output JSON/CSV from the archive and compare IDs, coordinates, lattice metadata and hashes;
- do not treat the V0.3 JSON text preview as complete either; its source record is 528,709 bytes and the current readable text was only a prefix.

---

## 5. Static source audit finding: V0.4 upper-bound rounding

The readable `optimization_engine_v04.py` defines the integer upper bound with:

```python
upper = int(math.ceil(quotient - 1e-12))
```

The readable `optimization_engine_v041.py` imports `lattice_upper_bound` from `optimization_engine_v04`, so V0.4.1 also uses this routine.

This is not universally conservative under exact mathematical interpretation. For example, if (q=1+5\times10^{-13}), then `ceil(q - 1e-12)` equals 1, whereas `ceil(q)` equals 2. Thus subtracting a fixed epsilon can lower the claimed integer ceiling. The correct remedy is not to substitute another arbitrary epsilon; the area quotient and rounding direction need a justified error bound or exact/outward-rounded arithmetic.

This source-level counterexample does not itself recalculate the PS-FU01 bound of 1,880, but it means the implementation of the bound requires repair or a rigorous numerical error analysis before it can be used as a certified upper bound. The old test reports are retained as history; they do not overrule the static finding.

---

## 6. Exact mathematical claims supported by the recovered documents

The following claims are safe at the stated scope:
1. The V0.4.1 source describes a finite multi-start orientation/phase search, not a continuous global search.
2. The V0.4.1 research-position note says the best-found count did not exceed V0.4; both reports state 1,754.
3. The V0.4/V0.4.1 reports explicitly restrict the upper bound to the rectangular crop-row lattice family.
4. The V2 verifier source is standard-library-only and uses ray casting, point-to-segment distance and Euclidean checks; its JSON report states 1,754 points and zero listed failures.
5. The archived result is not a proof of biological suitability, field-survey accuracy, crop yield, or global optimality among arbitrary placements.

Not yet established in this recovery:
- that the archived 64/64 test suite has been rerun in the current environment;
- that the 1,754-point V1/V2 report corresponds byte-for-byte to the currently readable CSV;
- that the exact original PS-FU01 case input and all dependencies are available;
- that the ZIP archive member checksums match any recovered text snapshots;
- that the 1,880 upper bound remains valid after a rigorous outward-rounding audit.

---

## 7. Current source files versus original PAJAMY documents

This recovery found the PS-FU01 / PROUVE_SPATIAL files in the Library. It did **not** find the raw binaries for:
- `PAJAMY_Development_History_Package_2026-11-28.zip`;
- `PAJAMY_Master_Development_History_TH_2026-11-28.docx`;
- `PAJAMY_Master_Development_History_TH_2026-11-28.md`;
- `PAJAMY_Development_Timeline_TH.csv`;
- FLP Mathematical Foundation V0.1 DOCX;
- FLP Implementation-to-Proof V0.2 DOCX/ZIP;
- FLP V0.2.1–V0.3 audit DOCX/PDF/ZIP.

The original-chat excerpt supplied by the user remains a primary conversational record for the described contents of these artifacts, but it does not replace the original binaries.

---

## 8. Next actions

1. Recover the complete PAJAMY V1.0 and FLP V0.1/V0.2/audit files or their source text from the original chat/Library.
2. Recover the full PS-FU01 V0.4.1 archive bytes and inspect its manifest and members.
3. Recover the exact matching `PS-FU01_V03.json`, `v041_output.json`, the full exported points list and the run command/environment.
4. Reconcile the 1,000-row CSV view with the 1,754-point verifier report.
5. Re-run V0.4.1 optimizer and V1/V2 verifiers only after matching source, input and dependencies.
6. Repair/audit the upper-bound rounding routine before relying on 1,880 as a certified integer bound.
7. Preserve V0.4/V0.4.1 historical reports unchanged; record corrections in a new audit revision.

---

## 9. Recovered workspace export

A separate downloadable text-recovery package may contain extracted text snapshots of source code, reports and data. Those snapshots must be labelled as Files text exports, not byte-identical copies of the ZIP/source originals. Their SHA-256 values identify the local recovered text snapshots only.


## 10. Local text-recovery bundle created

A ZIP package of the readable text exports was assembled and its compressed archive integrity was checked successfully:

- File: `PAJAMY_PS_FU01_TEXT_RECOVERY_2026-12-07.zip`
- Size: 71 KB (approximately)
- SHA-256 of this delivered ZIP: `e651dc483b94f004986cfb3ee12bb564c4bce0d2c553969b4b93b76f8506c4b0`
- Contents: six source text exports, V0.4/V0.4.1 research and test reports, field-validation protocol, benchmark tables, rendered CSV previews, partial V0.3 JSON text and verifier JSON/fault-injection reports.
- The ZIP's internal `metadata/SHA256_TEXT_EXPORTS.txt` records checksums for the text exports inside this package.

The following static syntax check was executed on the six recovered Python source text exports using Python's AST parser: all six parsed successfully. This is only a syntax check on extracted text snapshots; it is not an execution of the optimizer/verifiers and does not certify source-byte identity.

The upper-bound arithmetic counterexample was also evaluated directly:
- (q=1.0000000000005)
- (lceil qceil=2)
- (lceil q-10^{-12}\rceil=1)

This confirms that subtracting the fixed (10^{-12}) epsilon can lower the ceiling in this constructed case. No production source was modified.
