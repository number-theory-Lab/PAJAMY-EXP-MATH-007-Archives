# P.A.R.A.M.Y / PAJAMY EXP-MATH-007
# Provenance Audit — Archives for IN-001 to IN-014
Date: 6 December 2026

## 1. Scope and method

Eighteen original ZIP packages for POND V0.1–V0.3 and EXP-MATH-007 V0.4–V0.16 were retrieved from the repository default branch. Each exact ZIP byte stream was decoded, its central directory parsed, every non-directory member decompressed, the declared uncompressed size checked, CRC-32 recomputed, and each member's Git blob SHA-1 recomputed as SHA-1 of `blob <size>\0` followed by the exact file bytes. The complete ZIP Git blob SHA-1 was also recomputed and compared with the SHA surfaced by GitHub.

**Coverage:** 18 ZIP archives; 308 non-directory members decompressed and integrity-checked. ZIP blob SHA mismatches: 0.

CRC-32 is an archive-integrity checksum, not cryptographic authentication. Git blob SHA-1 identifies the exact repository object, but neither checksum proves authorship or mathematical correctness. Packaged run logs remain archived evidence unless a rerun is expressly reported below.

## 2. Original archive and member manifest

### PAJAMY_EXP_MATH_007_POND_V0_1.zip

- ZIP bytes: 4459
- GitHub ZIP blob SHA-1: bc58c485405ef038e2f5537007293103e5720d72
- Recomputed ZIP blob SHA-1: bc58c485405ef038e2f5537007293103e5720d72
- ZIP hash match: **PASS**
- Extracted non-directory members: 5

| Member | Bytes | CRC-32 | Git blob SHA-1 |
|---|---:|---|---|
| EXP_MATH_007_certificate.json | 2416 | 27e5dd71 | a34978783f4bac98ea2368878f30abbb7828855e |
| PAJAMY_EXP_MATH_007_POND_V0_1.red | 8714 | 0648dcf9 | 499c274508f8b5513d4eef642f09c5b205530084 |
| EXP_MATH_007_CANDIDATE_24.csv | 815 | de53a931 | b330d68b81e0bc98d0e4e918481621e00292d442 |
| EXP_MATH_007_COVER_60_CELLS.csv | 3609 | aea0172c | 9c23c8ac92dce2fc3cc42ee76628ed9c415cc9e8 |
| README_TH.txt | 1392 | f25bb404 | caddd983a51c1d24fc1bd98d651a7d03cca7aaa7 |

### PAJAMY_EXP_MATH_007_POND_V0_2.zip

- ZIP bytes: 5085
- GitHub ZIP blob SHA-1: ba0374306d1611661e65832d06a8886348a24426
- Recomputed ZIP blob SHA-1: ba0374306d1611661e65832d06a8886348a24426
- ZIP hash match: **PASS**
- Extracted non-directory members: 6

| Member | Bytes | CRC-32 | Git blob SHA-1 |
|---|---:|---|---|
| EXP_MATH_007_CANDIDATE_24.csv | 559 | 8467d6d7 | c8f5853ec21389836527bcf8685730f4ee0cf358 |
| PAJAMY_EXP_MATH_007_POND_V0_2.red | 8965 | 69404b3c | a6220272eaad33b545b5ef4723418ad5d9af29c2 |
| INDEPENDENT_AUDIT.txt | 823 | f1c45466 | 224d9a67063be8d474557715de6731c29da015f8 |
| README_TH.txt | 1677 | 9fcf612d | 7056a76071456d63fbc5bd0aecc74c49ae9ef5af |
| EXP_MATH_007_COVER_32_CELLS.csv | 2513 | 5621dd00 | b4ed13b40c52fcec22ac74d3886477e8533f5c3f |
| EXP_MATH_007_certificate.json | 2001 | 0e068b90 | 2f09334065dac8d25fab462e3f09d05d50c59a20 |

### PAJAMY_EXP_MATH_007_POND_V0_3_AREA_BOUND.zip

- ZIP bytes: 4694
- GitHub ZIP blob SHA-1: 58e324fc42934041275d601b31409de021ccaf3e
- Recomputed ZIP blob SHA-1: 58e324fc42934041275d601b31409de021ccaf3e
- ZIP hash match: **PASS**
- Extracted non-directory members: 4

| Member | Bytes | CRC-32 | Git blob SHA-1 |
|---|---:|---|---|
| certificate.json | 861 | 20eede19 | 34f07434d07786fd15075122b898c0fc3a489f4d |
| PROOF_TH.md | 5473 | 14b42441 | 61c4caea37ef4e8d08a77c541ca3a5d8189b964d |
| README_TH.txt | 1211 | 65aefcb3 | a37c388bb2af49598b5c095b472ee004cb8f5490 |
| PAJAMY_EXP_MATH_007_V0_3_AREA_BOUND.red | 951 | 73e5d565 | 2ffb9e24bae6e69d99b7615918d5c21f6f215ac9 |

### PAJAMY_EXP_MATH_007_V0_4_CANDIDATE_SEARCH.zip

- ZIP bytes: 7923
- GitHub ZIP blob SHA-1: af12975bcba2643fc36be86a371b3aaa091d21a1
- Recomputed ZIP blob SHA-1: af12975bcba2643fc36be86a371b3aaa091d21a1
- ZIP hash match: **PASS**
- Extracted non-directory members: 8

| Member | Bytes | CRC-32 | Git blob SHA-1 |
|---|---:|---|---|
| candidate_grid8.csv | 565 | ad83151e | 36b5b069e07f7322099ed858ee41b5ab5b39d73a |
| VERIFY_GRID8_CANDIDATE.red | 10942 | 37de0f98 | c03bd25773e8ee2fefd38c60e20fa6835586fbdd |
| requirements.txt | 23 | 0b947f2a | d878a5b2cacef63b688dfa80ea1bc62b62693eee |
| README_TH.txt | 2518 | 7870bac8 | 05f9510910751cff81fd3a7b5109eeaf0ad064f9 |
| search_result.json | 1641 | 5ca68bc6 | b9cfe7f5363ad47d9c345e4b56fcaf73a39dec17 |
| run_candidate_search.py | 4500 | 2e871b0b | a122d45637764f69630037b10d8b53cdbeff0454 |
| SEARCH_RUN_LOG.txt | 348 | 03af70ac | cef810ba11a13ef04dfb151963c0caf56129d7e9 |
| GRID_SEARCH_AUDIT.json | 936 | 446dd505 | 8fa2ca075f37984930dbf6879404d1a814690239 |

### PAJAMY_EXP_MATH_007_V0_4_NEXT.zip

- ZIP bytes: 7913
- GitHub ZIP blob SHA-1: 6bb17ee1056075f40ec40cc324dfcf39197ec36d
- Recomputed ZIP blob SHA-1: 6bb17ee1056075f40ec40cc324dfcf39197ec36d
- ZIP hash match: **PASS**
- Extracted non-directory members: 9

| Member | Bytes | CRC-32 | Git blob SHA-1 |
|---|---:|---|---|
| EXECUTION_LOG.txt | 882 | cd8948ce | 89313575e9f8a0f565681b100df36c31e8e28a04 |
| grid12_witness.csv | 427 | 58c32a31 | 1676d487209a87dfe2006d40bd9b693ef2260adf |
| grid16_known_witness24.csv | 661 | 653422c1 | 57acf870595985d24ba1d24da0d5f45339e086eb |
| audit_witness.py | 1199 | 724b10a5 | 187ce11ea7eab00ad94fd0f160cee81f539b731e |
| requirements.txt | 24 | 04a0d35a | a50cb0f745831926ca0694fda14d65202920e651 |
| README_TH.txt | 2615 | 7428eb68 | b68ace4d85cdd0dc6e85b1b80912b5a0e1c178df |
| q16_25_best_infeasible.csv | 144 | 404df61d | cc82a102f18601a09aa1a9f6d851348788325238 |
| feasibility25_q16.py | 3511 | f3fb3439 | 8099429ce5d26a3f5a6a3a335fe8da803d10dcba |
| RESULTS_REPORT_TH.md | 2315 | f8e2c09c | 670a068fed9e5303fae4fdf3627be3d6006bdab2 |

### PAJAMY_EXP_MATH_007_V0_4_REFINEMENT_1_12_1_16.zip

- ZIP bytes: 7273
- GitHub ZIP blob SHA-1: 787e03e0807b781e6b412ddb489b64b7cb437a0c
- Recomputed ZIP blob SHA-1: 787e03e0807b781e6b412ddb489b64b7cb437a0c
- ZIP hash match: **PASS**
- Extracted non-directory members: 7

| Member | Bytes | CRC-32 | Git blob SHA-1 |
|---|---:|---|---|
| grid12_witness.csv | 427 | 58c32a31 | 1676d487209a87dfe2006d40bd9b693ef2260adf |
| grid16_known_witness24.csv | 661 | 653422c1 | 57acf870595985d24ba1d24da0d5f45339e086eb |
| requirements.txt | 24 | 04a0d35a | a50cb0f745831926ca0694fda14d65202920e651 |
| README_TH.txt | 2776 | 16481efd | 140423720a0122dbbeb423e27277b6ebf114d46a |
| GRID_SEARCH_LOG.txt | 827 | aaabdcae | 76d140fc6cbf245a5cf858ac5fb517b22d57ba7d |
| search_grid.py | 4173 | 7a4de915 | 7f5c2c2bfed737866ca46820389a6cd8c78a9088 |
| RESULTS_REPORT_TH.md | 3455 | 6b623777 | 15c86e0c8fbf84873f6132dc3d1e96a3a9d68199 |

### PAJAMY_EXP_MATH_007_V0_5_SYMMETRY_CLIQUE_BNB.zip

- ZIP bytes: 18838
- GitHub ZIP blob SHA-1: 786ebd2cda2d1747b0d281bf1d81375a7f2724a0
- Recomputed ZIP blob SHA-1: 786ebd2cda2d1747b0d281bf1d81375a7f2724a0
- ZIP hash match: **PASS**
- Extracted non-directory members: 16

| Member | Bytes | CRC-32 | Git blob SHA-1 |
|---|---:|---|---|
| q16_witness24_canonical_D4.csv | 661 | 653422c1 | 57acf870595985d24ba1d24da0d5f45339e086eb |
| METHODS_AND_LIMITATIONS_TH.md | 5440 | 38e6b033 | 31fe9985efc90f24d7cc69a37638519ba0d51682 |
| target25_spatial_branch_patterns.csv | 445 | 72caebaa | cbe3858a283a3c4b42b6470d0122b33f662d0c6f |
| requirements.txt | 24 | 04a0d35a | a50cb0f745831926ca0694fda14d65202920e651 |
| RESULTS_REPORT_TH.md | 5201 | 345d8331 | 1743a0ade30326bb174027e7913a1307af48e355 |
| METHOD_AUDIT.json | 1679 | dc4bef4f | 21e37b0f23a5b039242f578f5bf2859a46bf1b18 |
| run_q16_25.py | 8776 | cad4e1c3 | 909a30421ceedf8c70f5d040231bdb348082ea0f |
| solver_result.json | 2126 | 37f7ec8d | 175d2d26ea465eba37fa6d08ab699d1d864dc29d |
| audit_witness_v05.py | 3610 | 9fd52167 | 807952f1b29e238ec2be7c7630a64ee74f720350 |
| spatial_branch_bounds.csv | 215 | 52412f19 | 8b1568ea0f62f741c714da326c02befc8e3b7a70 |
| witness_audit.json | 607 | 0e709ef0 | 9abecaeb8a07b60683e426b3c19107d609303d3b |
| README_TH.txt | 2116 | 8431c03e | af2aaa06e9b0d06fa3d03262660cec80084fdac2 |
| solver_run_log.txt | 366 | dcbe5063 | ed8301283d16e6fb51658cc7a420b430f643c467 |
| branch_bounds.json | 518 | 974cafda | a9949f4a79e83664448557fcc6d16ec2be3c68b3 |
| run_q16_24_nosym/branch_bounds.csv | 157 | f813df4b | d6265d60c9b97305cc22d7ffcd40dd1e453ed9f5 |
| run_q16_24_nosym/solver_result.json | 2115 | 5bc8251a | 47c509d056876aa13cdf1a887a52dbbf4cfab332 |

### PAJAMY_EXP_MATH_007_V0_6_BRANCH_CLOSURE.zip

- ZIP bytes: 24696
- GitHub ZIP blob SHA-1: bddee08ea8365a564c24bc7dc8e595c340e43498
- Recomputed ZIP blob SHA-1: bddee08ea8365a564c24bc7dc8e595c340e43498
- ZIP hash match: **PASS**
- Extracted non-directory members: 15

| Member | Bytes | CRC-32 | Git blob SHA-1 |
|---|---:|---|---|
| spatial_branches_20.csv | 1100 | d34acf80 | ba5e8a75944d25edd06621bc3e6ace12396f2204 |
| METHODS_AND_LIMITATIONS_TH.md | 2420 | 7af11ae7 | 1a92cc4a280a23f64c182d0e969d9c4d6d57a8d1 |
| requirements.txt | 24 | 04a0d35a | a50cb0f745831926ca0694fda14d65202920e651 |
| verify_exact_certificate.py | 8576 | fac1f17e | 5627d44f440a93d1684d09d6ad3a5522957c7b56 |
| EXECUTION_LOG.txt | 1208 | bc151a91 | 572fc8959a0513ac3e103daf762c9c244d34a2a0 |
| V0_6_STATUS.txt | 632 | f52b89e2 | dc10587413697016a3bdcc319afa5ba009985552 |
| exact_clique_cover_certificate_q16.json | 44918 | 58e96332 | 13e84820fa5169e0a992df4722e5afe3b9f0c334 |
| run_branch_milp_crosscheck.py | 4731 | b6132de8 | 0371d409c2a530aa066b8e1856e9c13c83da93a0 |
| RESULTS_REPORT_TH.md | 8308 | 85951781 | ff539c63d96e09fdb26c8a6dfe3d71626ece32d2 |
| exact_verification_result.json | 7940 | b9bd2ae0 | 22ce8b7a80fce4d405266e1c72c6290a105b6315 |
| README_TH.txt | 1662 | 5709d539 | 51a6647de496bf62eef967be99e0a1effd165c9d |
| weighted_cliques_644.csv | 23926 | d3b72834 | 7a3218988ff6d26afe37be9f6c102f111bdb3135 |
| milp_crosscheck_result.json | 797 | def1bbe3 | 36594ed7711183f6a0c80644eb28c3910253b79d |
| q16_witness24.csv | 661 | 653422c1 | 57acf870595985d24ba1d24da0d5f45339e086eb |
| PROOF_TH.md | 3295 | 4bc63777 | 0302748b5787e5eec8c0b6905e9cbd7c1556a6a8 |

### PAJAMY_EXP_MATH_007_V0_7_CONTINUOUS_BOUND.zip

- ZIP bytes: 17446
- GitHub ZIP blob SHA-1: e95fd86efeacf248383dcff976635f4d571c8696
- Recomputed ZIP blob SHA-1: e95fd86efeacf248383dcff976635f4d571c8696
- ZIP hash match: **PASS**
- Extracted non-directory members: 10

| Member | Bytes | CRC-32 | Git blob SHA-1 |
|---|---:|---|---|
| exact_verification_result.json | 7940 | b9bd2ae0 | 22ce8b7a80fce4d405266e1c72c6290a105b6315 |
| exact_clique_cover_certificate_q16.json | 44918 | 58e96332 | 13e84820fa5169e0a992df4722e5afe3b9f0c334 |
| CONTINUOUS_BOUND_PROOF_TH.md | 4732 | 4dc0556e | 8857a5680dc0d7a6dd53e3068fc646b6e2241ba6 |
| FINITE_GRID_PROOF_Q16.md | 3295 | 4bc63777 | 0302748b5787e5eec8c0b6905e9cbd7c1556a6a8 |
| q16_witness24.csv | 661 | 653422c1 | 57acf870595985d24ba1d24da0d5f45339e086eb |
| verify_continuous_bound.py | 753 | 20470ba4 | 7127578071eb928adb5e84676d3de09d590a1e6b |
| README_TH.md | 1417 | 9625fa25 | 211d0d63d84755d202282de4c24d5212b48013b7 |
| RESULTS_REPORT_TH.md | 2348 | cceec98f | 4e1f6b8811ad0bc69537596144c3b4adc6020eef |
| verify_exact_certificate.py | 8576 | fac1f17e | 5627d44f440a93d1684d09d6ad3a5522957c7b56 |
| METHODS_AND_LIMITATIONS_TH.md | 3426 | cabeadd6 | b538b1ffb8fd53c016b7dc930105fdfb2c40ec1e |

### PAJAMY_EXP_MATH_007_V0_8_CONTINUOUS_HOLE_STUDY.zip

- ZIP bytes: 22063
- GitHub ZIP blob SHA-1: 0a4ff0617d8fd45ba9582be07c781cb8d6dbf8cd
- Recomputed ZIP blob SHA-1: 0a4ff0617d8fd45ba9582be07c781cb8d6dbf8cd
- ZIP hash match: **PASS**
- Extracted non-directory members: 17

| Member | Bytes | CRC-32 | Git blob SHA-1 |
|---|---:|---|---|
| verify_exact_certificate_q16.py | 8590 | 91a7fb0e | e998a6ec83df1a84a731cdef3dea6551b7373062 |
| verify_continuous_witness.py | 2314 | fbb8858d | bb1177316e97d520d0743d440a82c08007574d9d |
| continuous_cover_32_cells.csv | 1190 | 60cdf935 | 716a14d7c9060c37e0e6ac8b2caf517e4040e8d1 |
| LITERATURE_REVIEW_TH.md | 3817 | c79c08d6 | f349dd121fc544c5ec220d5d7eb53178720977a4 |
| q16_witness24.csv | 661 | 653422c1 | 57acf870595985d24ba1d24da0d5f45339e086eb |
| README_TH.md | 2005 | 0850c5b0 | 0cc1d411164473977728ab33b8576aae373eabba |
| verify_continuous_bounds_RUN.txt | 751 | ed32585c | 083951172fd58cf21665de47edef9a8f6ae04cb9 |
| verify_continuous_bounds.py | 2124 | 59bb9c48 | 249ac1745457462791799755d50dc3e36a96845b |
| continuous_witness24_rational.csv | 439 | f216a6f8 | 00efe99d19b6a16f022770df161d15a96c317160 |
| CANDIDATE_SEARCH_AND_WITNESS_PROTOCOL_TH.md | 2470 | fb01b3c2 | 469a24b65c19e5cff941a3557833eec78aa9b1e8 |
| verify_exact_certificate_q16_RUN.txt | 1016 | 0dd27018 | 16151ddd7fa1383e3295abf9f1a992e461e54a81 |
| exact_verification_result.json | 7954 | 6509961b | 8a3a75442aae8a1d1e0f29e8454f5a51106b7616 |
| v08_status.json | 810 | ee5941d4 | 84476b5032f54a405b824b69ed011df66f0db5cc |
| RESULTS_REPORT_TH.md | 2458 | 7a3b380e | 4ef3f2b8172323ef1e8d2eb60258b29f018acfb3 |
| verify_continuous_witness_RUN.txt | 294 | c13d6b9e | 4db2fcc7f3be67e80f8d85d11ff31c498757ccb5 |
| DOMAIN_DECOMPOSITION_AND_CERTIFICATES_TH.md | 3232 | 8966526f | 229f29ebcd7f738b99d53999579a97e5ddfbbaad |
| exact_clique_cover_certificate_q16.json | 44918 | 58e96332 | 13e84820fa5169e0a992df4722e5afe3b9f0c334 |

### PAJAMY_EXP_MATH_007_V0_9_CONTINUOUS_RESEARCH.zip

- ZIP bytes: 31777
- GitHub ZIP blob SHA-1: c85c24d3f75864d7d35f19028b7dfc8434cd44c9
- Recomputed ZIP blob SHA-1: c85c24d3f75864d7d35f19028b7dfc8434cd44c9
- ZIP hash match: **PASS**
- Extracted non-directory members: 25

| Member | Bytes | CRC-32 | Git blob SHA-1 |
|---|---:|---|---|
| CONTINUOUS_CLIQUE_COVER_SPEC_TH.md | 4673 | 857420c3 | f94cd1c360bfc379afc85cd60eb91840fd31996a |
| continuous_witness_verification.json | 294 | c13d6b9e | 4db2fcc7f3be67e80f8d85d11ff31c498757ccb5 |
| finite_grid_q16_clique_certificate.json | 44918 | 58e96332 | 13e84820fa5169e0a992df4722e5afe3b9f0c334 |
| SOURCE_ACCESS_LOG_TH.md | 1042 | ac0a3aaf | 05bcbb69836c7254f37fb04c9b7097b71981c6e7 |
| heuristic_25.json | 390 | eb232daa | 2f6bd67bf3149d78cb07f5eb70bb42e9d59944af |
| continuous_witness24_rational.csv | 439 | f216a6f8 | 00efe99d19b6a16f022770df161d15a96c317160 |
| NEXT_STEPS_V0_10_TH.md | 1359 | cd58ad34 | 1f0f2ec109a070873e6269bfc735dd18e6c777d9 |
| finite_grid_q16_verification.json | 7982 | 657d474d | 6af391cbcb21a9df5794b1e50affdbd396e1ca60 |
| finite_q16_stdout.txt | 1044 | 79488405 | 15f86a92853a73568fc06a56b323cea1677c288f |
| verify_finite_grid_q16_certificate.py | 8618 | a9e3b1c4 | f553b5da69789f6bd92144c1ed7c8438086d0b92 |
| continuous_bounds_verification.json | 486 | 0e8c8dbe | 93e838be6893e8ae2a0b7b77b80a1106ce380cf0 |
| q16_witness24.csv | 661 | 653422c1 | 57acf870595985d24ba1d24da0d5f45339e086eb |
| heuristic_26.json | 388 | 3eb67108 | f1cc7b261e8e11c90086f80b13f534c62b42d1da |
| SEARCH_RUN_LOG_TH.txt | 781 | 547177f9 | 1c8b5a01d21219c7e78ac6eac9483307a4b23371 |
| LITERATURE_REVIEW_TH.md | 7276 | b87b6c28 | e9cc64a4be33bd1b46c67660b6993edab3aa16b4 |
| README_TH.md | 2014 | 8b14975d | ce36828f9d6da5eaacca3d2b837a0d06002e7eec |
| verify_continuous_witness.py | 2314 | fbb8858d | bb1177316e97d520d0743d440a82c08007574d9d |
| search25_heuristic.py | 3060 | 3632082d | ae7a3b44de3c248ba8e5ca5f5a9e208f5dce5aa3 |
| RESULTS_REPORT_TH.md | 2435 | 039f2e5a | 1269831a89bc090dc43b34f7221579d1be39c94d |
| RATIONAL_WITNESS_SEARCH_REPORT_TH.md | 3219 | 7329938b | c639549240ae8c4628a6f4a52af441c7d13c4854 |
| heuristic_27.json | 411 | 5adb08c6 | 943f9402c3c784838808ebb1e49836b3a8037b18 |
| verify_continuous_cover.py | 2304 | 463d13bd | 2d87df7b22d3681db30d04009ad64355c237e15b |
| cover_verification.json | 368 | 31d9c96e | 8ebb2370ea946bf68f949bc7c09e0fd17ee61a5b |
| continuous_cover_32_cells.csv | 1190 | 60cdf935 | 716a14d7c9060c37e0e6ac8b2caf517e4040e8d1 |
| verify_continuous_bounds.py | 1188 | f6de57b0 | 84fbb99efb1d3540736f7c0f572e88b67512822f |

### PAJAMY_EXP_MATH_007_V0_10_OLER_AUDIT.zip

- ZIP bytes: 13662
- GitHub ZIP blob SHA-1: 356dbb8417ce8257cf083eecbca36521066effbb
- Recomputed ZIP blob SHA-1: 356dbb8417ce8257cf083eecbca36521066effbb
- ZIP hash match: **PASS**
- Extracted non-directory members: 12

| Member | Bytes | CRC-32 | Git blob SHA-1 |
|---|---:|---|---|
| continuous_witness24_rational.csv | 199 | bb6ede15 | 88e36d11f976f4c4411b6724b7249d1b32b5b3cf |
| SOURCE_REGISTER.csv | 647 | 7598f499 | 7dac63ca7a0a4a28b0fac246e47b5a9a9029bdf1 |
| verify_witness24.py | 1757 | 18faccab | 9df3dc5b01ce6642b1a8eb0fde7872638bf84bd5 |
| RESULTS_REPORT_TH.md | 2474 | 7f12a565 | 34607dc3f57fdd9ec8bf0fe315f2af8a29e3b230 |
| NEXT_V0_11_TH.md | 1819 | 7cbc9530 | e35e326fbf7d8fb274aa5b540eadfa81164f386e |
| verify_continuous_integral_cover.py | 1145 | 0702f86e | 88f55465b168f633df31fbee7c39aaf26944dbbc |
| RATIONAL_WITNESS_PROTOCOL_TH.md | 1112 | ca3f71e1 | 5b8f7091797fa673de0db8b536b11120a4ecda8b |
| verify_oler_bound.py | 728 | 089dde5d | 45de0405a04790f86918c86674075924ffe11877 |
| CLAIM_STATUS.csv | 955 | 86694e7a | 1af754b6f147b33735c3ce641f7b141de11f3583 |
| THEOREM_AUDIT_OLER_1961_TH.md | 6010 | fed99951 | ce94295aeb010bda336610699c5ef72ad0f79dfa |
| README_TH.md | 3158 | 73984e5b | 89c9e35f7961d68f74260ceb0f2b4ece8ed24fc5 |
| CONTINUOUS_CLIQUE_COVER_SPEC_TH.md | 3768 | 70b70f6c | e90b04fd313e7008fd2b684d9de94dbd7fcfcd9e |

### PAJAMY_EXP_MATH_007_V0_11_ANNULAR_COMPLEX.zip

- ZIP bytes: 26953
- GitHub ZIP blob SHA-1: 21f42d54b6b4d3a15c111b1cd60635fb2b640c40
- Recomputed ZIP blob SHA-1: 21f42d54b6b4d3a15c111b1cd60635fb2b640c40
- ZIP hash match: **PASS**
- Extracted non-directory members: 24

| Member | Bytes | CRC-32 | Git blob SHA-1 |
|---|---:|---|---|
| V0_11_METHODS_AND_LIMITATIONS_TH.md | 1482 | ada60523 | 659792a4ba9a05e873c01aef1c9bb24c73b833b0 |
| ANNULAR_COMPLEX_C24_TH.md | 2081 | f613e394 | 46ad1e5f3b3fc28ee850782b39f5e23f1012c8b6 |
| RATIONAL_WITNESS_SEARCH_REPORT_TH.md | 2115 | 273d859a | 7889b40fe894bc214b02d04b1d48f1d10c2b8af3 |
| WITNESS24_AUDIT_LOG.txt | 150 | 7157e195 | 2e5bcf85ac2bdcc70e3c695828b171e02e65d735 |
| requirements-search.txt | 24 | e5ce17f7 | f861e404948c82de1c062ec1963a7eedd4632cd2 |
| ANNULAR_COMPLEX_AUDIT_LOG.txt | 624 | 58d8f6a1 | 36ffc1f17444eb4b53f9d649779caea94586a9ff |
| verify_rational_witness.py | 2040 | 3ecac9fd | 74b217098c3a2a9aef4ac5641c24f1582eaff3bd |
| verify_annular_complex.py | 4089 | f4bd5e92 | 5651b6e6782426b5924b5634c3de3a37e84e822b |
| RATIONAL_SEARCH_EXECUTION_LOG.txt | 665 | fa98955b | b32acb70b88b13e172ed4fea99bd95aff46438bc |
| search25_best_float.csv | 843 | 9af9fbe1 | fa3c36a1f798798c0449f01e24a22098fc2d3e3a |
| SHA256SUMS.txt | 2103 | c9036cac | e731cd2b6043e87a04942877b74488ba3217e09f |
| NEXT_STEPS_V0_12_TH.md | 2538 | b5a137e5 | ca66f7db7d5361e3b59d80a325700540a3d2d345 |
| V0_11_RESULT_MANIFEST.json | 964 | 3c47d084 | 8528423cee772dcc0f94258a0ee85dbfa0be4a28 |
| RESULTS_REPORT_TH.md | 4751 | 6f524c77 | 176a77ebdd9a207f612eaa7bc36049e3016a1254 |
| CONTINUOUS_COVER_STATUS_TH.md | 1412 | 655951ec | 8a0e73dcb081272c13b0f55798e80273135e18e7 |
| README_TH.md | 2112 | 88cffb31 | 61a58f9d836236cfe9628284da67c2a4890ac6f0 |
| SOURCE_ACCESS_LOG_TH.md | 1854 | 94c4ddbc | a7b8cfbd6a8cbb8e66b67a6c0a172189127af0aa |
| CLAIM_STATUS.csv | 1402 | 4ba0fa92 | f59da71b000de213a5e2bbdc8cf0853dca518187 |
| FOLKMAN_GRAHAM_AUDIT_TH.md | 5628 | baa43871 | 34cccf899a119962b3955fb5f27fd1655e101513 |
| annular_complex_triangles.csv | 430 | a41efa09 | bb50b50fa3aaef718800f533f043652498043c5f |
| search25_slsqp.py | 4118 | 9d0da9a6 | f1180215fcf2afd76d05c30127cc2f22dacfd016 |
| annular_complex_C24.svg | 3627 | 9b134fbe | c020affa464a433e1eb91a96df3f56332a29a942 |
| SOURCE_REGISTER.csv | 824 | 5e461944 | 2e7433950132bc789131ab4a67aaa9f5ad64ec01 |
| witness24_rational.csv | 199 | bb6ede15 | 88e36d11f976f4c4411b6724b7249d1b32b5b3cf |

### PAJAMY_EXP_MATH_007_V0_12_UNIVERSAL_COMPLEX.zip

- ZIP bytes: 66421
- GitHub ZIP blob SHA-1: 37c7002e470f55c8a0251ff49c9782988ee8b88f
- Recomputed ZIP blob SHA-1: 37c7002e470f55c8a0251ff49c9782988ee8b88f
- ZIP hash match: **PASS**
- Extracted non-directory members: 40

| Member | Bytes | CRC-32 | Git blob SHA-1 |
|---|---:|---|---|
| run_all_checks.bat | 37 | 2ae60507 | 84e80bb4bd74a16c9d9deb1506bd68ac5dec84a6 |
| UNIVERSAL_HOLE_AWARE_CONSTRUCTION_TH.md | 8496 | a340caca | 42317222f1a27bcc27a2a5d7ea5c65a6d9a5fa09 |
| candidate25_rational_template.csv | 7 | 95e24557 | 3612995d6ff5fe2f008cbf7370fdd5d44ade2354 |
| BOUND_CONTROL_AND_LIMITATIONS_TH.md | 2970 | ec089404 | 0c6777cae5e5fce7fcb1d75cab1427ed2b540a57 |
| make_parent_triangulation_scipy.py | 1474 | 1a7ff600 | cb120a97c7dd889e150b7ec93b8b14ac1a9762b9 |
| RATIONAL_WITNESS_SEARCH_REPORT_TH.md | 1982 | d263a638 | 8e6ec9e5d9cee16463d2b46541041dd017a5b601 |
| hole_aware_complex.py | 5476 | 3ac7e8fa | 04d1c3e4bbcd918c2a8a89fab4591592a8073b2b |
| search25_best_float_v012.csv | 848 | dfea7995 | 82cfbcc229314d1aecb1a2a340a15b300e480d3d |
| NEXT_STEPS_V0_13_TH.md | 2449 | 6789b4f7 | f37e116adcedf980931ea02894f9465a79d0b7eb |
| verify_rational_witness.py | 2040 | 3ecac9fd | 74b217098c3a2a9aef4ac5641c24f1582eaff3bd |
| rational_search_log_v012.txt | 632 | 2963b18f | 3646711150bc36b3e8a92dfd7576690ccaf75d4b |
| FG_THEOREM_AUDIT_TH.md | 3006 | cfcd1276 | 796328eac44f2e7f24bc0c504004d1f48c9d7f61 |
| search25_slsqp_v012.py | 4118 | 9d0da9a6 | f1180215fcf2afd76d05c30127cc2f22dacfd016 |
| SHA256SUMS.txt | 3732 | 5f1077a2 | 9aca898588de575bd9d1728154e0f55d40fc74e7 |
| ENVIRONMENT_V0_12.json | 118 | 9d64a1a0 | f57774ceea58807e8ca1fb75551e9a8f87b0a5db |
| RESULTS_REPORT_TH.md | 2216 | 7b26eb2f | 5713f8184c049a8421b4347a2601d79b1e22b14b |
| pruned_C24/edges.csv | 439 | abc6865a | 87513094510083b3a3d3d28e8d34859dc725dbd6 |
| pruned_C24/construction_report.json | 544 | ba2671f0 | ded5de97881ce5587ec43c377449b01cf5493a6d |
| pruned_C24/triangles.csv | 322 | 830cfbb6 | a80fdebece8c3efcad0742baee881bfe7fd33df4 |
| pruned_C24/exact_certificate_audit.json | 871 | ce451dc0 | 98b9c0a80b93bd591c09c933a413dbf32281f7c6 |
| pruned_C24/vertices.csv | 248 | 60fa7c26 | b84af767dfd90c5cbc4e9eb5c6fe9370dae0ff35 |
| CONSTRUCTION_RUN_LOG.txt | 545 | 8fd0d2fe | ef9e3bbbbacbfc65e5e9e41fb00b1fc5bb0f9530 |
| WITNESS_AUDIT_LOG.txt | 150 | 7157e195 | 2e5bcf85ac2bdcc70e3c695828b171e02e65d735 |
| verify_complex_certificate.py | 11034 | f30de141 | bcb423dbff8d8eb98970a8b2e4bb92d46503bb1e |
| README_TH.md | 2503 | 39848a68 | 6d896bd9720a8576371e5ca958650ff9e0cfe92e |
| SOURCE_ACCESS_LOG_TH.md | 754 | d62aca9d | f081e7e776c339aa216f90cca8f10b10e7a0b1e1 |
| CLAIM_STATUS.csv | 1014 | d134d89a | 5a304d2810e828eaf14534f0f9015e2d445ba13b |
| COMPLEX_AUDIT_LOG.txt | 852 | 8215440e | 09950b5903fdbf559aad974440ddcb549f5c1b72 |
| parent_triangulation_C24.csv | 562 | caa962d0 | 79785e71eed126d0f9c07428ec73a29594ff0ff8 |
| __pycache__/search25_slsqp_v012.cpython-313.pyc | 8640 | 7fb0d752 | 1c71f9a00c40c3aad0e6239b0134345d9275ab37 |
| __pycache__/verify_complex_certificate.cpython-313.pyc | 25956 | 40264bc4 | 1c18c02b050b8bdcde0e94744125b46d6f37e473 |
| __pycache__/hole_aware_complex.cpython-313.pyc | 11440 | d985d511 | 9b56c6bcb9bb6f989b622b50de5e1b8806d65fc8 |
| __pycache__/verify_rational_witness.cpython-313.pyc | 3507 | b291d6cc | 5292a734af6d0c329e46c32e16c87f0f500e5651 |
| __pycache__/make_parent_triangulation_scipy.cpython-313.pyc | 3072 | 0419531b | 39b654a0e24d0ad068f4b0e8ad9233c5f2d16a25 |
| annular_complex_triangles_v011.csv | 430 | a41efa09 | bb50b50fa3aaef718800f533f043652498043c5f |
| V0_12_MANIFEST.json | 1308 | 304f82d6 | 65c56e23f2871394b2d0b296a876295d1fd8b3ea |
| run_all_checks.py | 750 | 508b7e52 | 05f5371143b7e6a8f2b77440fd01e34117b76d58 |
| SOURCE_REGISTER.csv | 714 | 3d2c536b | 60f6cddb3afa2479834ec2a0d3d414f91b7e933d |
| witness24_rational.csv | 199 | bb6ede15 | 88e36d11f976f4c4411b6724b7249d1b32b5b3cf |
| pruned_C24_annular_support.svg | 3627 | 9b134fbe | c020affa464a433e1eb91a96df3f56332a29a942 |

### PAJAMY_EXP_MATH_007_V0_13_UNIFORM_CONTROL.zip

- ZIP bytes: 46950
- GitHub ZIP blob SHA-1: cf4859c74b0fe377374c3a9ea6405fb510cf52ca
- Recomputed ZIP blob SHA-1: cf4859c74b0fe377374c3a9ea6405fb510cf52ca
- ZIP hash match: **PASS**
- Extracted non-directory members: 53

| Member | Bytes | CRC-32 | Git blob SHA-1 |
|---|---:|---|---|
| RATIONAL_WITNESS_SEARCH_REPORT_TH.md | 964 | 57008c70 | 51d6e8d508346fbb1e643404cc7f194b1e22f776 |
| NEXT_STEPS_V0_14_TH.md | 2003 | 5ba090a9 | f59b9d65c84d7a98d50b7b5eb88a7d9332c544b2 |
| run_all_checks.py | 1085 | 468a06e4 | b309ced9972bdf34561749a115d53669ddd70880 |
| README_TH.md | 3081 | f42d60c0 | 4a326df46e76f65a31a0731557f298b064b6c28c |
| candidate25_rational_template.csv | 183 | e941d920 | 69d9e4a77f40ea0c241254b65104c27a34693c0b |
| SOURCE_REGISTER.csv | 522 | 34ddc204 | c030443d5e012e967bf49ac4dce62e095545542c |
| MANIFEST.txt | 1902 | 48b23151 | 87dca9131336b1c3d78a1acdb7480b5dca9a958b |
| FG_AND_OLER_SOURCE_AUDIT_TH.md | 2430 | b1fb8ee3 | 16a7fabe1d181c1049f0eec2efebdf29eda7a0f4 |
| witness24_rational.csv | 199 | bb6ede15 | 88e36d11f976f4c4411b6724b7249d1b32b5b3cf |
| build_pure_complex.py | 4249 | a9aadb63 | 3fa4694aaf1dc63b10b4ec5467b0e2116348207e |
| SOURCE_ACCESS_LOG_TH.md | 603 | fecbcefb | b00e1a9ca9428a25bff17fbcf802f51320ff0dac |
| UNIFORM_APCHI_CONTROL_TH.md | 11226 | 6bff72c8 | cca96981cfbb5afa53fdee186bdbd2af036ee5ec |
| VERSION.txt | 383 | 6866db0f | a8380a54f10577c286141de2d924e2c183b1046d |
| search25_slsqp_v013.py | 4033 | a8d40f0d | d8ddf3ab37bcc5d659e893959851006cebd0a8ac |
| FINAL_CHECK_LOG.txt | 562 | 9a5cdabd | acc3b88a8aaaae95f152642836e8dde64db64fb8 |
| CLAIM_STATUS.csv | 1526 | c1b46265 | dc48c21f23c348bb056c8cd0c5d8da8feda23cb1 |
| COUNTEREXAMPLES_AND_TOPOLOGY_TH.md | 2774 | 0ebee3a5 | de882176ae4ffdd41a2556bf5019ba254306587a |
| verify_uniform_bounds.py | 1179 | f733bca8 | 618d804ea23147eafe19530bdf5831a85280fc0d |
| RUN_ALL_CHECKS.bat | 51 | fc09ea69 | f9f3ca631b4a85e54a23510f0d935b0d0b34ee51 |
| RESULTS_REPORT_TH.md | 4097 | fa7ef5a8 | 44a58f8b97327ba1a7f43fa7915e05fd7bf91edb |
| verify_pure_complex.py | 10408 | fbdbccd4 | 044e93b4b8b28e28aae3d68c9255a73c748260ae |
| search25_v013_output/search_report.json | 4018 | 03d3a643 | 6a5744361532f73fecd9e14036735d9553f304b6 |
| search25_v013_output/best_float_candidate.csv | 820 | f34291b5 | cea30b3a9f7ed36737c97b859a0948f14d1f3c08 |
| verify_rational_witness.py | 2040 | 3ecac9fd | 74b217098c3a2a9aef4ac5641c24f1582eaff3bd |
| examples/C24/parent_triangles.csv | 577 | 3fda2f49 | 59f35badbd0f6479486afbdcd08c1d8c0b796a65 |
| examples/C24/vertices.csv | 199 | bb6ede15 | 88e36d11f976f4c4411b6724b7249d1b32b5b3cf |
| examples/C24/pure_complex/edges.csv | 449 | e1141997 | 6f82d61f0725f25bd9f78e45933baa4f1a260fd0 |
| examples/C24/pure_complex/audit.json | 974 | b8395827 | 9c31aee8636b5ba0969f29ac98ccd19d23693e4d |
| examples/C24/pure_complex/build_report.json | 637 | e2306ade | 4684ad3caa9ce5a7e94fa03046abfb7bb7387d19 |
| examples/C24/pure_complex/vertices.csv | 248 | 60fa7c26 | b84af767dfd90c5cbc4e9eb5c6fe9370dae0ff35 |
| examples/C24/pure_complex/triangles.csv | 337 | 9ef92721 | 770494e23dece8b14f66fff167f6afb3fcb4bbc3 |
| examples/seed25_float_v012.csv | 848 | dfea7995 | 82cfbcc229314d1aecb1a2a340a15b300e480d3d |
| examples/triangle_convex/parent_triangles.csv | 53 | caaabd84 | c75ef81022cfcc4f1811992a8325a015eb053b12 |
| examples/triangle_convex/vertices.csv | 25 | dbd62bd4 | 2d850879fb9e421b82adfe6eedc3f1c1b344e615 |
| examples/triangle_convex/pure_complex/edges.csv | 44 | ef59c5e7 | 8aa10bd1a7842b95d5f3d18ba59ff8d637c2704a |
| examples/triangle_convex/pure_complex/audit.json | 986 | 02ba1425 | 97561f2f2b6413b9400310bba478d69a1371089e |
| examples/triangle_convex/pure_complex/build_report.json | 633 | 5ad7f387 | d575d6c82dc94f2fda7f13644110e5785676e62b |
| examples/triangle_convex/pure_complex/vertices.csv | 38 | f9134f0e | 55a742afa550b140947f1f3ef0285126a07fc732 |
| examples/triangle_convex/pure_complex/triangles.csv | 38 | 74fa91d3 | f04d4ff8b5600dda822ca32abce174e2df7f1abe |
| examples/triangle_hole/parent_triangles.csv | 69 | a4427b04 | 7a92cbf7a216d32261e842e16220f172ec9f5ba9 |
| examples/triangle_hole/vertices.csv | 41 | 3ddbc49f | c088fddb995d32b6986ff8f80962a985c8cc96c5 |
| examples/triangle_hole/pure_complex/edges.csv | 17 | 0c104518 | 8135ab5a72bc9e64d7179d4ce235babbe939212f |
| examples/triangle_hole/pure_complex/audit.json | 965 | e1a955bc | f0e72f55c4dc1ae2d7ef53e983dee4c87c27e913 |
| examples/triangle_hole/pure_complex/build_report.json | 633 | 2f094708 | ebbb7149992d9b2ea2ac37f8b4d213786eb14461 |
| examples/triangle_hole/pure_complex/vertices.csv | 54 | 992527ef | 9d371b220319d544805269a6d4d5fb83ae3de4f0 |
| examples/triangle_hole/pure_complex/triangles.csv | 25 | 6ec71d85 | 09b715b16f2249c4a90ed55b36bdedd7d0429c49 |
| examples/triangle_cycle_edges/parent_triangles.csv | 56 | eb6ae0e0 | 40d5e0eede0dd393ae9f1139de4d034efb36b26b |
| examples/triangle_cycle_edges/vertices.csv | 30 | 93dc3ae1 | 61212e6d91d9b2bfd2344dd130bb3d15fe6d1aed |
| examples/triangle_cycle_edges/pure_complex/edges.csv | 17 | 0c104518 | 8135ab5a72bc9e64d7179d4ce235babbe939212f |
| examples/triangle_cycle_edges/pure_complex/audit.json | 960 | 4844c0fd | fdd4b74d7ab16ac08d676519199bd4efb65df0d3 |
| examples/triangle_cycle_edges/pure_complex/build_report.json | 633 | 2f094708 | ebbb7149992d9b2ea2ac37f8b4d213786eb14461 |
| examples/triangle_cycle_edges/pure_complex/vertices.csv | 43 | 8aef36d2 | 853ebaac9bce39ae748e4b8a17ac08260b737676 |
| examples/triangle_cycle_edges/pure_complex/triangles.csv | 25 | 6ec71d85 | 09b715b16f2249c4a90ed55b36bdedd7d0429c49 |

### PAJAMY_EXP_MATH_007_V0_14_BOUNDARY_AUDIT.zip

- ZIP bytes: 27498
- GitHub ZIP blob SHA-1: 5170efe47161c31042f52f3cd0aace70d7297977
- Recomputed ZIP blob SHA-1: 5170efe47161c31042f52f3cd0aace70d7297977
- ZIP hash match: **PASS**
- Extracted non-directory members: 20

| Member | Bytes | CRC-32 | Git blob SHA-1 |
|---|---:|---|---|
| verify_boundary_certificate_v014.py | 6409 | f922e56b | 60b4ad7008640e4e8f05a42691869be52178c006 |
| README_TH.md | 2180 | c63d53ec | e2cd7856a423280fd111f131761cf70251e75b60 |
| run_all_checks.py | 368 | 6f2da08a | 3c510fff95e45cbb7aa62b78a7e7d8b5c40cc9eb |
| SOURCE_ACCESS_LOG_TH.md | 853 | 176a6c1b | 09323ed79f103b37bcfb7f1ba5088d8f37419f4f |
| UNIFORM_BOUNDARY_CONTROL_TH.md | 5135 | 5b40fb87 | e0aa9d6edcb8094f0c011aa57d020dcca04b63f4 |
| boundary_audit_C24.json | 2044 | 29b108af | 4d1b3bc3561069ae6e93ffe2e5bc2e0d6941ff04 |
| CLAIM_STATUS.csv | 1433 | db961130 | df9a1431e61145f291d5eb73d73de103da65dbb9 |
| BOUNDARY_EDGE_DECOMPOSITION_TH.md | 8697 | 0262c08a | 8707b326766ed1c4da6cc7b6f9f86e06048c8c25 |
| DATA_REPAIR_AND_REPRODUCIBILITY_TH.md | 2258 | a852c9f1 | 133e7da5d8c9e5079ee85829e06412c73a3b35d5 |
| build_and_audit_v014.py | 13933 | 90f3dab1 | d9e760070a22ae6e13538014454d86ac9ced419a |
| triangulation_statistics.csv | 475 | fb2e7f26 | d621b07c8fb68ebb8e375e8279106d364190dfea |
| edge_ledger_C24.csv | 2672 | 34bf4da7 | 688cfd9925d5d3a1adccea3c3671b278bdbd192d |
| witness24_rational.csv | 199 | bb6ede15 | 88e36d11f976f4c4411b6724b7249d1b32b5b3cf |
| C24_BOUNDARY_DECOMPOSITION.svg | 4206 | bac607ce | baba63fafca5166db63278ed770bc8d9c17ff54c |
| V0_14_CHECK_LOG.txt | 2505 | 6f3bb9d9 | 0f785d8ca4ba53474035a069b7783e7949bcb7cf |
| parent_triangulation_C24.csv | 577 | ef7f0324 | 02202bc87b20762c5d18ad51f9395276fcdaeeeb |
| SOURCE_REGISTER.csv | 450 | 6020bf99 | 76f9d6164ca2a04d7bc26ea2db329acbba84bd54 |
| RESULTS_REPORT_TH.md | 3645 | 94d91364 | 789f2ce4c1ec8db7bac8dc515815697be053633a |
| kept_triangles_C24.csv | 469 | c3d2fe2d | 44f4a5286f08e7489b8209e9955a80b51fcd8af2 |
| NEXT_STEPS_V0_15_TH.md | 3259 | a84ad202 | 8d9e057398f853ff725c7578e47fa168d542e087 |

### PAJAMY_EXP_MATH_007_V0_15_TRIANGULATION_CYCLE.zip

- ZIP bytes: 29285
- GitHub ZIP blob SHA-1: 5d04f716a4ec2089aec2972457a66b43cc133025
- Recomputed ZIP blob SHA-1: 5d04f716a4ec2089aec2972457a66b43cc133025
- ZIP hash match: **PASS**
- Extracted non-directory members: 24

| Member | Bytes | CRC-32 | Git blob SHA-1 |
|---|---:|---|---|
| TRIANGULATION_LOCAL_OPTIMUM_TH.md | 4126 | 5316f330 | 619f6b7facee5d33bb96127e9b202edeb82c7f73 |
| README_TH.md | 1953 | cf1e4d0e | 8940e3a8cc09ac48fb08eeb584f5906b046879df |
| run_all_checks.py | 448 | b5297987 | 7116025911e9bc3a7f3dfe18b8012d7259fb1add |
| verify_parent_triangulation.py | 2655 | f1d7fba0 | c35b26f7f4b6ce5d17c97bf6cf6b37abcb7378c2 |
| one_flip_neighborhood.csv | 7387 | 2c59d9ee | 21c79b0826dd8b54f4464ad3042bf4bacd70912f |
| CLAIM_STATUS.csv | 993 | b0453544 | f976ff7592e0286a4221e85ac3d78d05fddcb182 |
| shortest_cycle_certificate.json | 2889 | a35a1e98 | d8468d867dcfdc6dd261e8ef4f5cb63ffd6f57b1 |
| NEXT_STEPS_V0_16_TH.md | 2619 | 862af573 | 6bebff41ca68e20b56c839264fa223a82a1957b6 |
| verify_shortest_cycle.py | 2171 | dd137ea7 | fcb8cefbf1d33e3af07aa6aa833b982fd90ff8ba |
| witness24_rational.csv | 199 | bb6ede15 | 88e36d11f976f4c4411b6724b7249d1b32b5b3cf |
| C24_SHORTEST_CYCLE.svg | 2158 | 6327ab28 | fada55dc04068f414addbe48f98344cae79fda8a |
| V0_15_CHECK_LOG.txt | 1363 | 356248ef | 7446aea95b0ecc76a83b4730de1da1e5cc34ddf2 |
| eligible_separator_edges.csv | 3175 | 2689f1c1 | a49c9c5a7b3850167b947573aa659d50ebf0c9e6 |
| core.py | 11392 | edeb6e52 | 0a93bacebb422b323c97c89faebe082cef6e9e0b |
| search_triangulations.py | 3553 | f5e03082 | ca66f106df490a3313806f86991249f510c5dc1c |
| local_optimum_parent_triangulation_C24.csv | 577 | ef7f0324 | 02202bc87b20762c5d18ad51f9395276fcdaeeeb |
| SHORTEST_SEPARATING_CYCLE_TH.md | 3795 | 79373d69 | 0d4583331f8ceb31cb5c8f7dd4b824c8dd809057 |
| parent_triangulation_C24.csv | 577 | ef7f0324 | 02202bc87b20762c5d18ad51f9395276fcdaeeeb |
| triangulation_search_summary.json | 1344 | 2ac30a29 | 1f7100492b4fe65137e0489d22289b32e842a4fb |
| verify_one_flip_local_minimum.py | 1181 | 07270153 | cf34def612840697e880c101adcd7466ab4b210e |
| RUN_ALL_CHECKS.bat | 37 | 2ae60507 | 84e80bb4bd74a16c9d9deb1506bd68ac5dec84a6 |
| SOURCE_REGISTER.csv | 411 | 7feb27d8 | 6193bf285091475ba7617d509d33c90079625ec3 |
| UNIFORMITY_LIMITATIONS_TH.md | 2684 | 36f8d87d | 1f22415d24cbfd490cdb7802a17eb27b45e116aa |
| RESULTS_REPORT_TH.md | 4131 | d3c4e903 | 083ff5fc54ff704679580c47ab2d68d8588d43de |

### PAJAMY_EXP_MATH_007_V0_16_HULL_CONTAINMENT.zip

- ZIP bytes: 20627
- GitHub ZIP blob SHA-1: 02369669d671fa58b285565b06f64c2671a29c02
- Recomputed ZIP blob SHA-1: 02369669d671fa58b285565b06f64c2671a29c02
- ZIP hash match: **PASS**
- Extracted non-directory members: 13

| Member | Bytes | CRC-32 | Git blob SHA-1 |
|---|---:|---|---|
| V0_16_CHECK_LOG.txt | 525 | 20dcc800 | 9fc37873cc215d2fd9dfafcccaf3d7ede863181b |
| structural_bound_certificate.json | 1423 | aca7f3a8 | 863449c399f08503e1a74d97149a463fc736ae58 |
| verify_v016.py | 6812 | b75a666b | b58b2bcc4b67c42643477160c037397e010e3cd3 |
| CLAIM_STATUS.csv | 723 | efc14139 | e128622bf8f26755449be6ea7f65712b4d1ad61e |
| README_TH.md | 2216 | fd4297d0 | 9f9bd1757c91467b68d44ff9d1a9b61a86b6122a |
| witness24.csv | 100 | b8bf6128 | 9ae7f8f05aac5ca56a1c3fe54ad63cd0aca9d797 |
| STRUCTURAL_HULL_THEOREM_TH.md | 12394 | 36d5ebe0 | ff59e0bd1b8a16f19cf87abca80c1cf69fb45423 |
| RUN_ALL_CHECKS.bat | 70 | 0a448820 | 8c63ecd4542c20bb3ee7db8bb64785b3b3377bc9 |
| __pycache__/verify_v016.cpython-313.pyc | 10131 | 22c01f1d | f680fff5cd24cec38f00af2e7daa67940f7a67bf |
| RESULTS_REPORT_TH.md | 3181 | 01eb2b57 | 53f891328075b02ae7d9791605b84e16341e890c |
| SOURCE_REGISTER.csv | 458 | 55fc7923 | dbf53af3857e11173fba815b1d833b179b3c4d64 |
| NOTES_FOR_V017_TH.md | 1246 | d8329381 | 8f2d2bcf4ed1f7e740f4004b850b0ab79abfa76e |
| run_all_checks.py | 91 | c2270c7a | 619ee545ea6b19ac5de3ff93fce9adbcf38be8be |

## 3. IN-014 proof-level close-out from V0.16

### 3.1 Retrieved source files

V0.16 includes STRUCTURAL_HULL_THEOREM_TH.md (12,394 bytes), structural_bound_certificate.json (1,423 bytes), verify_v016.py (6,812 bytes), witness24.csv (100 bytes), V0_16_CHECK_LOG.txt (525 bytes), RESULTS_REPORT_TH.md (3,181 bytes), CLAIM_STATUS.csv, SOURCE_REGISTER.csv, README_TH.md, and run_all_checks.py. The exact member Git blob IDs appear in the V0.16 manifest above.

### 3.2 Correct statement

Let Q=[0,4]^2, c=(2,2), and Ω1=Q minus the open unit disk centred at c. For every finite 1-separated set S contained in Ω1, V0.16 proves:

**If |S| ≥ 24, then the closed unit disk centred at c is contained in conv(S).**

### 3.3 Line-by-line proof audit

1. Suppose the open unit disk is not contained in H=conv(S). Choose q in the open disk but outside H. Since H is a compact convex hull of finitely many points, strong separation gives a unit vector u and d with H contained in the half-plane u·(x−c)≤d and d<u·(q−c)<1. Thus H is contained in Q_u=Q intersect {u·(x−c)≤1}.
2. By square dihedral symmetry, reduce to u=(a,b), a≥b≥0, a²+b²=1. After translating c to the origin, the removed cap is aX+bY>1 inside [-2,2]².
3. Case I a−b≥1/2: the line X=(1−bY)/a remains between the two vertical sides for Y in [-2,2]. Integrating the right-hand cap gives C=∫[-2,2](2−(1−bY)/a)dY=8−4/a. Put δ=a−b; then a=(sqrt(2−δ²)+δ)/2, which is increasing on [1/2,1]. Hence a≥(sqrt(7)+1)/4>9/10, using 175>169, and C>32/9. The inequality 32/9>9−4sqrt(2) is equivalent to 2592>2401.
4. Case II a−b<1/2: the removed cap is a right triangle with area C=(2r−1)²/(2ab), where r=a+b and r²=1+2ab. Thus C(r)=(2r−1)²/(r²−1). The range is sqrt(7)/2<r≤sqrt(2); C'(r)=2(2r−1)(r−2)/(r²−1)²<0, so C≥C(sqrt(2))=9−4sqrt(2).
5. Both cases imply A(H)≤A(Q_u)≤7+4sqrt(2). Also P(H)≤16 because H is convex and H is contained in Q; planar convex perimeter is monotone under inclusion (Cauchy's width formula).
6. If S is collinear, its extent is at most the square diagonal 4sqrt(2); unit separation gives |S|≤floor(4sqrt(2))+1=6. Otherwise Oler (1961) gives |S|≤2A(H)/sqrt(3)+P(H)/2+1≤9+(14+8sqrt(2))/sqrt(3)<24. The last inequality reduces to 14+8sqrt(2)<15sqrt(3), then 224sqrt(2)<351, then 100352<123201.
7. Therefore |S|≤23, contradiction. The open disk is contained in H. Since H is closed, it contains the closure of the open disk, i.e. the closed unit disk.

**Audit decision: IN-014 = RETAINED.** The previous open flag is closed: the original proof contains the full direction reduction, both cap-area cases, perimeter comparison, Oler substitution and the collinear branch. This is a structural theorem only; it neither proves N*=24 nor improves the global upper bound 27. It also extends to any hole radius t≥1 by Ω_t being a subset of Ω_1; no extension to t<1 is claimed.

### 3.4 Exact versus numerical checks in V0.16

The exact integer comparisons in verify_v016.py are 175>169, 2592>2401, and 100352<123201. The verifier also checks the 24-point witness and its 276 pair distances exactly. It additionally performs a 20,001-direction floating-point angular scan against polygon clipping; the source labels this explicitly as a sanity check only. The universal theorem is proved by the analytic two-case argument, not by the scan.

The bundled V0_16_CHECK_LOG.txt reports PASS. This audit inspected the source and re-derived the integer comparisons; it does not claim that the V0.16 Python script was executed independently in this session.

## 4. Certificate provenance and source-content audit

### 4.1 C24 witness and early cover records

- POND V0.1/V0.2 retain the integer-grid C24 witness and the 60-/32-cell diameter covers. The exact archive/member bytes are represented in Section 2.
- The C24 witness is also included as witness24.csv in V0.16. Its source checker declares 24 distinct points, 276 pair checks, minimum squared pair distance 1 and minimum squared center distance 1.
- These are witness/lower-bound records; they do not independently establish an upper bound on arbitrary continuous configurations.

### 4.2 q=8, q=12 and q=16 are different evidence classes

**q=8 and q=12 solver records:**
- q=8: 896 candidate points, 58,032 conflict pairs; the archived HiGHS run reports OPTIMAL with objective 24 on that finite grid.
- q=12: 1,964 candidates, 286,364 conflict pairs; the archived HiGHS run reports OPTIMAL, MIP gap 0 and dual bound 24 on that finite grid.
- The q=8/q=12 status is solver-run evidence. No separate portable rational dual certificate for those two runs was identified in the audited package members; this report therefore does not relabel those solver outcomes as independently verified exact certificates or newly rerun results.

**q=16 chronology:**
- V0.4/V0.4 refinement: 3,432 candidates and 897,084 conflict pairs. Full MILP did not return final solver status; the target-25 run was terminated during presolve. The archived status is INCONCLUSIVE. A 24-point witness was checked, but that alone did not prove finite-grid optimality.
- V0.6: the result was later closed by a different proof object: exact_clique_cover_certificate_q16.json, with 644 weighted midpoint cliques, total exact rational weight 24, 101,936 memberships, minimum exact coverage 1 and zero undercovered candidates. The corresponding exact verification result records upper bound 24 and a 24-point witness whose 276 pairs have minimum scaled squared distance 256. Thus N*_{q=16}=24 is certified **for the denominator-16 finite grid only**.
- The V0.6 source checker is verify_exact_certificate.py (8,576 bytes; Git blob SHA-1 5627d44f440a93d1684d09d6ad3a5522957c7b56). The 44,918-byte certificate has Git blob SHA-1 13e84820fa5169e0a992df4722e5afe3b9f0c334 and is byte-identical in V0.6 and V0.7. The verifier's proof logic uses exact rational weights and Fraction arithmetic.
- V0.7 records a rational point (7/10,7/10) whose coverage under the finite-grid certificate is below 1; this confirms that q=16 cover cannot be extended to a continuous cover by simply reusing those weights.

### 4.3 V0.11 — the C24 annular complex

The source builds a square annulus from 12 unit squares, each split into two triangles along the SW–NE diagonal. The exact counts are V=24, E=48, F=24, Euler characteristic 0 and area 12. The boundary has 24 unit edges, giving Folkman–Graham perimeter P=24. The resulting right-hand side is 12+8√3<26, hence the theorem gives alpha_0≤25 for this particular complex. This is a per-witness audit only; it is not a universal construction for arbitrary feasible point sets and does not rule out 25 points globally.

Source identity: ANNULAR_COMPLEX_C24_TH.md and FOLKMAN_GRAHAM_AUDIT_TH.md are listed in the V0.11 manifest. The source audit explicitly warns that the annular support is tied to C24.

### 4.4 V0.12 and V0.13 — universal construction and pure-complex checks

- V0.12 UNIVERSAL_HOLE_AWARE_CONSTRUCTION_TH.md proves face-closure and support containment for a hole-aware subcomplex built from a parent triangulation. It explicitly does **not** guarantee connectedness, annular topology, or Euler characteristic 0.
- V0.13 verify_pure_complex.py (10,408 bytes; Git blob SHA-1 044e93b4b8b28e28aae3d68c9255a73c748260ae) uses Fraction arithmetic to check witness points, parent triangulation validity, retained safe triangles, triangle-pair intersections, exact edge-face closure, and the absence of dangling edges. For C24, the archived example has 24 vertices, 24 retained triangles and 48 edges.
- V0.13 verify_uniform_bounds.py (1,179 bytes; Git blob SHA-1 618d804ea23147eafe19530bdf5831a85280fc0d) checks rational coefficient/constant inequalities for the coarse uniform A/P/chi estimates. The corresponding result is deliberately too weak to improve Oler's bound 27.
- Terminology caveat: the project's term “pure” means no dangling 1-simplex in this construction. Since singleton vertices are retained even when no safe 2-simplex meets them, isolated vertices can remain; this must not be presented as standard pure-2-dimensionality without an extra hypothesis.

### 4.5 V0.14 — boundary decomposition, exact ledger and checker

The V0.14 source defines the safe/unsafe parent triangles, separates incidence-1 edges into outer-boundary and pond-cut classes, and records the C24 data:
- parent triangulation: 30 triangles, 53 edges, area 16;
- safe/unsafe split: 24 / 6 triangles;
- pure complex: V=24, E=48, F=24, A=12, chi=0;
- boundary ledger: 16 outer unit edges and 8 pond-cut unit edges, so P_outer=16, P_cut=8 and P=24;
- Archimedes' bound gives 2π<44/7<8, disproving the conjectured universal P_cut≤2π for this construction.

The exact checker verify_boundary_certificate_v014.py uses Fraction and tests the 24-point witness, all 276 pairs, triangle intersection/area/incidence, safe/unsafe classification, boundary edge classes and Folkman–Graham instance arithmetic. Its Git blob SHA-1 is 60b4ad7008640e4e8f05a42691869be52178c006. The edge ledger edge_ledger_C24.csv is 2,672 bytes and has Git blob SHA-1 688cfd9925d5d3a1adccea3c3671b278bdbd192d; boundary_audit_C24.json has SHA-1 4d1b3bc3561069ae6e93ffe2e5bc2e0d6941ff04.

### 4.6 V0.15 — one-flip neighborhood and shortest-cycle certificate

**One-edge flip:**
- core.py uses exact Fraction geometry and cross-product tests to enumerate legal flips of the C24 parent triangulation.
- verify_one_flip_local_minimum.py checks 29 legal flips: 26 equal objective signatures, 3 worse signatures and 0 improving; for each worse neighbor A=23/2, P=24+√2 and chi=0. The objective increase is √2/2−1/√3>0 because 1/2>1/3 after squaring positive terms.
- one_flip_neighborhood.csv (7,387 bytes) has Git blob SHA-1 21c79b0826dd8b54f4464ad3042bf4bacd70912f; checker verify_one_flip_local_minimum.py has SHA-1 cf34def612840697e880c101adcd7466ab4b210e; core.py has SHA-1 0a93bacebb422b323c97c89faebe082cef6e9e0b.

**Shortest C24 separator:**
- The proof reduces to convex cycles because convexification does not increase perimeter and retains a subset of C24 vertices.
- core.py orders vertices by polar angle, allows directed edges only when the exact cross product is positive and exact segment-to-center distance squared is at least 1, and uses an exhaustive cyclic-DAG shortest-path dynamic program.
- There are 160 eligible directed angular edges. Each edge receives the rational lower weight floor(10^9 sqrt(|e|^2))/10^9, computed by integer-square-root arithmetic. The DP lower bound is 8.
- The expanded witness is the 8-edge square cycle around the unit disk; all eight edges have exact length 1, area is 4, and every edge has minimum squared distance 1 from the center. Hence the finite C24 separator optimum is exactly 8.
- shortest_cycle_certificate.json (2,889 bytes) has Git blob SHA-1 d8468d867dcfdc6dd261e8ef4f5cb63ffd6f57b1; verify_shortest_cycle.py has SHA-1 fcb8cefbf1d33e3af07aa6aa833b982fd90ff8ba. The archived V0_15_CHECK_LOG.txt records PASS and explicitly says the local flip result is not a global triangulation minimum.

### 4.7 V0.16 — structural hull certificate

V0.16 source contents, proof and checks are detailed in Section 3 above. Its exact member hashes are in the V0.16 manifest. Important distinction: source and log were inspected, and the exact integer comparisons were re-derived in this pass; the packaged Python verifier was not executed in a new runtime.

### 4.8 Execution and evidence boundary

All 18 complete ZIPs and all 308 non-directory members passed byte-integrity checks in Section 2. The source code, certificate files and archived logs identified above were inspected. This does **not** mean every Python checker was executed again in this session. A packaged PASS log remains an archived run record; it must not be relabelled as a fresh independent rerun. The mathematical claims are closed only to the extent supported by their proof text and exact certificate logic, with scopes stated above.

## 5. Close-out and remaining work before IN-019–IN-032

### Closed in this pass

1. **IN-014 proof-level audit:** closed and status set to retained. The original V0.16 proof text has been inspected line by line, including both cap-area cases, perimeter monotonicity, Oler substitution, exact integer comparisons and the collinear branch.
2. **Archive/member provenance:** closed for all 18 original ZIP archives and 308 non-directory members. All complete ZIP Git blob hashes matched the repository objects; every extracted member passed size and CRC-32 checks.
3. **Certificate/source crosswalk:** closed at source-inspection level for IN-001–IN-014. The report now links the principal claims to their exact archived witnesses, proof documents, checkers, machine-readable certificates, member hashes and historical run logs.
4. **Claim-scope corrections:** q=8/q=12 solver-reported finite-grid results are separated from the q=16 exact rational weighted-clique certificate; q=16 V0.4's interrupted MILP remains INCONCLUSIVE; V0.6 is the later exact finite-grid closure. V0.11–V0.15 are described as witness-specific or local/finite results, not global bounds.

### Still open — independent execution, not provenance

- The Python verifier suites in V0.1–V0.16 have **not all been re-executed** in a fresh controlled runtime during this audit. Their source files and archived logs have been inspected and their exact file identities recorded, but the archived PASS logs are not fresh runs. A later reproducibility task may execute selected checkers with recorded environment/package versions, commands, stdout/stderr and output hashes.
- q=8/q=12 are retained as archived HiGHS OPTIMAL solver-run records on their respective finite grids; no separate portable rational dual certificate was identified in the audited package members. Do not describe them as independently replayed exact proofs.
- NO99's original 75,112,674-combination computational elimination remains unreproduced by P.A.R.A.M.Y. The 136-record/D4 reconstruction and source-coordinate audit are not a substitute.
- Proceedings [17] cited for the proof-of-correctness of NO99 Theorem 3 remains a separate source-access item if the project intends to inspect that supplementary proof.

**Decision:** the proof and archive audit work needed before beginning IN-019–IN-032 is complete at the documented source/provenance level. Independent script execution and full NO99 reproduction remain separate, explicitly open reproducibility work packages; they do not keep IN-014 open and must not be represented as completed.


## 6. Related documents

- PROOF_LEVEL_AUDIT_SHEETS_IN001_IN018_2026-12-06_TH.md
- THEOREM_LEMMA_INVENTORY_V0_1_TO_V0_23_2026-12-06_TH.md
- MASTER_TOC_VERSION_CROSSWALK_WORKING_2026-12-06_TH.md
- V0_17_TO_V0_20_THEOREM_DEPENDENCY_AUDIT_2026-12-02_TH.md
