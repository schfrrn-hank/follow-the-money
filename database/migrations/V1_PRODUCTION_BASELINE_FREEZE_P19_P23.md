# V1 Production Baseline Freeze — P-19 Semantic Lineage / P-23 Governance Refresh

**Date:** 2026-09-01

**Status:** FROZEN AND ACTIVE — Product HQ-authorised governance-reference successor baseline

**Freeze branch:** `governance/product-decision-id-integration-p19-p23-2026-09-01`

**Freeze commit:** this artefact's containing commit; its remote-durable SHA is the exhaustive governance authority ref

**Governance integration commit:** `1b35a1f072b1b3fc0ad229a79547a1241d5c17b3`

## 1. Authority and scope

Product HQ authorised one consistent correction of all Product Decision ID collisions discovered in the complete register scan. The earlier decisions retain P-12, P-13, P-14 and P-19. The later decisions now carry P-21, P-22, P-23 and P-20 respectively.

This is a governance-reference refresh of the successfully implemented P-19 baseline. It changes no P-19 semantic, Methodology rule, model field, Coding Manual rule, validator behaviour, qualification outcome or canonical record.

## 2. Immutable lineage

The predecessor chain remains immutable and reconstructible:

1. original V1 Production Baseline artefact: `database/migrations/V1_PRODUCTION_BASELINE_FREEZE.md`;
2. original durable baseline ref: `22912c2f9712513c3daab2468bebb05b0278e74a`;
3. P-19 semantic implementation commit: `933d881cd63276c6a7f3195928113685a353b017`;
4. P-19 successor-baseline ref: `73a13e18c46c75cdf74ca8c4fdace0087f33940d`;
5. Product Decision identity integration commit: `1b35a1f072b1b3fc0ad229a79547a1241d5c17b3`;
6. this containing freeze commit and its verified remote branch ref.

The former mechanisms-first-class branch commit `c6c95b21e389cecf146906b91978c3de8c64f8b9` remains historical decision lineage. It is not an operative authority ref.

## 3. Exact successor baseline

SHA-256 values identify file bytes at governance integration commit `1b35a1f072b1b3fc0ad229a79547a1241d5c17b3`. The containing freeze commit adds this manifest and updates navigation without changing the listed governed components.

| Component | Authoritative path | Version / status | SHA-256 |
|---|---|---|---|
| Product Brief | `governance/01_PRODUCT_BRIEF_v1.3_FINAL.md` | v1.3 FINAL | `d0e69c72f47f479e85fd1ed206b8fe2f4a80498aaf3c9f63d6926c66a08c8f65` |
| Product Decisions | `governance/PRODUCT_DECISIONS.md` | approved; unique P-01 through P-23 | `98b13b51594b5bd69d218726af6d84542eb94433c59fd749fac9e1f8b95c5c7c` |
| Decision-ID supersession metadata | `governance/PRODUCT_DECISION_ID_SUPERSESSION_P19_P23.md` | operative | `477d29e2ef72ca0caedcffab5ace7aafdc394b4093f492887dcf55d056811edb` |
| Decision-ID uniqueness validator | `governance/validate_product_decision_ids.py` | PASS 23/23 | `393767452f8055842772ff9fe34426194dd12f1faf18a981d98e3bb680a61195` |
| Minimum V1 Model | `database/schema/MINIMUM_V1_MODEL_v1.0.md` | FROZEN internal v1.2; unchanged | `e95026baf3ed2848cdf667ab4316f9ff0681a42b71fc65ec36c0eefaf787a348` |
| V1 Coding Manual | `database/schema/V1_CODING_MANUAL_v1.0.md` | FROZEN internal v1.2; unchanged | `8c89343ccfbe6b769784888d35008f72669e39210fc7033dbbbe870a3adf73ff` |
| Methodological Constitution | `methodology/02_METHODOLOGICAL_CONSTITUTION_v1.6.md` | active canonical v1.6; unchanged | `6a110e91442df1b2d5470ec062e0ecfaf5fc99441eb9545d9b97d26698a51123` |
| Economic Reconstruction Coding Manual addendum | `methodology/V1_CODING_MANUAL_ECONOMIC_RECONSTRUCTION_ADDENDUM_v1.6.md` | active normative v1.6; unchanged | `c2e4b0f2fc7c510b06b975baa86bc4571ed7574a39f94916abf6c87259a53907` |
| Mandatory migration gate | `database/schema/v1_migration_gate.py` | semantics `v1.1-p19-b2.4-mechanism-na`; unchanged | `e88f424c41eef37a8d9624b7f27bcdc699cd6ede5c433236d6adbe179b9bc4f8` |
| Governed validator tests | `database/schema/tests/test_p16_p17_validator.py` | suite `v2.0-p19-b2.4-mechanism-na`; 37 cases; unchanged | `ec1c88e0b67cb05a401ab732616907d08601a897103b071768f91cd2acd6dee8` |
| Migration QA protocol | `database/migrations/V1_MIGRATION_QA_PROTOCOL.md` | mandatory v1.3; identity references corrected | `e912fbae1148ee10f0fba09e4ac9a0feb097568f3043c9e3bd33b91bab513668` |
| Migration plan | `database/migrations/V1_MIGRATION_PLAN.md` | v1.0; unchanged | `022c6dced319cffb31d93ccd60ec847837bf70dfed32f2700c1305be54bdf0e2` |
| Canonical Batch 1 | `database/source/batch_01_adjudicated.yaml` | canonical; unchanged | `63ba7af2e1616daad1054cff89b2885fbd6443d0cb932638582295ce9c6c75ed` |
| Canonical Batch 2 | `database/source/batch_02_adjudicated.yaml` | canonical; unchanged | `5b4f9284dc51f11bcb454faa2775528a5fbecc047b351a674fb5ef4c25799922` |
| P-19 implementation report | `database/migrations/P19_B2_4_MECHANISM_NA_IMPLEMENTATION_REPORT.md` | PASS; unchanged | `2d3a1e2134f7d22081578897b45141d0fc7825978b0d908e322f32fbe5ae0691` |
| P-19 compatibility verifier | `database/migrations/verify_p19_compatibility.py` | PASS; unchanged | `46b5df138a4506ebcc3f2c5e1dfbba6fc6347920b4c6e9081c6f80beb1ef87ff` |
| Decision-ID integration report | `database/migrations/PRODUCT_DECISION_ID_INTEGRATION_REPORT_P19_P23.md` | PASS | `b9a98865e4979c1999d5bfe841f00057e12143fa5e2d7a47648b5c993b91bba3` |
| Decision-ID integration verifier | `database/migrations/verify_product_decision_integration.py` | PASS | `84576bc5ca13f754888394368027633c0a9397afe9a161f6da0273c30d9e727b` |

## 4. Validation

Verified at the integration commit and again before freeze activation:

- complete Product Decision scan: **23/23 unique; P-01 through P-23; no additional collisions**;
- P-19 substantive decision: **byte-identical**;
- P-20, P-21, P-22 and P-23: **byte-identical after authorised ID normalisation**;
- governed regression: **37/37 PASS**;
- canonical Batch 1 gate: **zero violations**;
- canonical Batch 2 gate: **zero violations**;
- canonical source bytes: **unchanged**;
- P-19 technical components, validator and test bytes: **unchanged**;
- predecessor/current validator output on canonical Batch 1/2: **byte-identical**;
- existing canonical encoding changes: **zero**.

Reproduce:

```text
python3 governance/validate_product_decision_ids.py

PYTHONDONTWRITEBYTECODE=1 python3 -B -m unittest -v \
  database.schema.tests.test_p16_p17_validator

PYTHONDONTWRITEBYTECODE=1 python3 -B \
  database/schema/v1_migration_gate.py \
  database/source/batch_01_adjudicated.yaml \
  database/source/batch_02_adjudicated.yaml

PYTHONDONTWRITEBYTECODE=1 python3 -B \
  database/migrations/verify_p19_compatibility.py

PYTHONDONTWRITEBYTECODE=1 python3 -B \
  database/migrations/verify_product_decision_integration.py
```

## 5. Operative authority and downstream gate

After remote push and advertised-HEAD verification, this freeze's containing remote HEAD is the single exhaustive governance authority ref for the joined E-23/F-119 FR/SR/BR process.

The predecessor P-19 branch and the divergent mechanisms-first-class branch remain historical lineage only and are not operative reader authority. Successful activation clears only the governance-ID collision blocker. It permits resumption of already-authorised pre-start controls; it does not encode, stage, canonicalise, promote or publish either record.

No Batch 4 is created. Batch 3 remains `ADJUDICATION GATE / NOT PROMOTED`.
