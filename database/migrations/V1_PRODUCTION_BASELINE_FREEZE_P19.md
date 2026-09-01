# V1 Production Baseline Freeze — P-19 Successor

**Date:** 2026-09-01

**Status:** FROZEN AND ACTIVE — Product HQ-authorised successor baseline

**Freeze branch:** `governance/b2-4-mechanism-na-v1-6-2026-09-01`

**Freeze commit:** this artefact's containing commit; the durable commit
SHA is the reproducible successor-baseline ref

**Implementation commit:** `933d881cd63276c6a7f3195928113685a353b017`

## 1. Authority and scope

Product HQ approved `BLK-E23-B24-NA-R1-001` with implementation
authority and authorised a successor baseline after compatibility and
regression PASS. P-19 records the decision.

This successor adds the positive B2.4 Mechanism-inapplicability state and
class/path-specific R1 derivation. It does not change the Object/Leg/Entity
architecture, canonical data, Vehicle P-16/R12 semantics, Batch 3 state,
or publication status.

The historical predecessor remains immutable:

- artefact: `database/migrations/V1_PRODUCTION_BASELINE_FREEZE.md`;
- durable predecessor baseline ref: `22912c2f9712513c3daab2468bebb05b0278e74a`;
- implementation starting ref: `b23b6f982c747f23eb44472fbcadc139ec7999c8`.

This file supersedes the predecessor only as the active operational
baseline. It does not rewrite or invalidate its historical hashes,
decisions or audit trail.

## 2. Exact successor baseline

SHA-256 values identify the bytes at implementation commit
`933d881cd63276c6a7f3195928113685a353b017`. The containing freeze commit
adds this manifest without changing the listed components.

| Component | Authoritative path | Version / status | SHA-256 |
|---|---|---|---|
| Product Brief | `governance/01_PRODUCT_BRIEF_v1.3_FINAL.md` | v1.3 FINAL | `d0e69c72f47f479e85fd1ed206b8fe2f4a80498aaf3c9f63d6926c66a08c8f65` |
| Product Decisions | `governance/PRODUCT_DECISIONS.md` | approved through P-19 | `f275822386fd8b0318670b91aff14eb6f52db1a7e37bb172db00e2232f447971` |
| Minimum V1 Model | `database/schema/MINIMUM_V1_MODEL_v1.0.md` | FROZEN internal v1.2; retained filename | `e95026baf3ed2848cdf667ab4316f9ff0681a42b71fc65ec36c0eefaf787a348` |
| V1 Coding Manual | `database/schema/V1_CODING_MANUAL_v1.0.md` | FROZEN internal v1.2; retained filename | `8c89343ccfbe6b769784888d35008f72669e39210fc7033dbbbe870a3adf73ff` |
| Methodological Constitution | `methodology/02_METHODOLOGICAL_CONSTITUTION_v1.6.md` | active canonical v1.6 | `6a110e91442df1b2d5470ec062e0ecfaf5fc99441eb9545d9b97d26698a51123` |
| Economic Reconstruction Coding Manual addendum | `methodology/V1_CODING_MANUAL_ECONOMIC_RECONSTRUCTION_ADDENDUM_v1.6.md` | active normative v1.6 | `c2e4b0f2fc7c510b06b975baa86bc4571ed7574a39f94916abf6c87259a53907` |
| Mandatory migration gate | `database/schema/v1_migration_gate.py` | semantics `v1.1-p19-b2.4-mechanism-na` | `e88f424c41eef37a8d9624b7f27bcdc699cd6ede5c433236d6adbe179b9bc4f8` |
| Governed validator tests | `database/schema/tests/test_p16_p17_validator.py` | suite `v2.0-p19-b2.4-mechanism-na`; 37 cases | `ec1c88e0b67cb05a401ab732616907d08601a897103b071768f91cd2acd6dee8` |
| Migration QA protocol | `database/migrations/V1_MIGRATION_QA_PROTOCOL.md` | mandatory v1.3; unchanged | `ca962d50195d8faf34a192bcfda032580e0d67b6a2b4cbc2032e0889d70d38e7` |
| Migration plan | `database/migrations/V1_MIGRATION_PLAN.md` | v1.0; unchanged | `022c6dced319cffb31d93ccd60ec847837bf70dfed32f2700c1305be54bdf0e2` |
| Canonical Batch 1 | `database/source/batch_01_adjudicated.yaml` | canonical; unchanged | `63ba7af2e1616daad1054cff89b2885fbd6443d0cb932638582295ce9c6c75ed` |
| Canonical Batch 2 | `database/source/batch_02_adjudicated.yaml` | canonical; unchanged | `5b4f9284dc51f11bcb454faa2775528a5fbecc047b351a674fb5ef4c25799922` |
| Implementation report | `database/migrations/P19_B2_4_MECHANISM_NA_IMPLEMENTATION_REPORT.md` | PASS | `2d3a1e2134f7d22081578897b45141d0fc7825978b0d908e322f32fbe5ae0691` |
| Compatibility verifier | `database/migrations/verify_p19_compatibility.py` | PASS | `46b5df138a4506ebcc3f2c5e1dfbba6fc6347920b4c6e9081c6f80beb1ef87ff` |

## 3. Verification and compatibility

The complete governed test inventory in the repository is the P-16,
P-17 and B2.4 Mechanism suite above.

Verified at implementation commit:

- governed regression: **37/37 PASS**;
- new B2.4 Mechanism cases: **10/10 PASS**;
- P-16 cases: **16/16 PASS**;
- P-17 cases: **11/11 PASS**;
- canonical Batch 1 gate: **0 violations**;
- canonical Batch 2 gate: **0 violations**;
- canonical inventory: **20 Objects** — 19 Vehicles, zero Mechanisms,
  one unresolved Object class;
- canonical source bytes: unchanged from pre-implementation ref;
- predecessor/current validator output on canonical Batch 1/2:
  **byte-identical**;
- existing canonical encoding changes: **0**.

Reproduce:

```text
PYTHONDONTWRITEBYTECODE=1 python3 -B -m unittest -v \
  database.schema.tests.test_p16_p17_validator

PYTHONDONTWRITEBYTECODE=1 python3 -B \
  database/schema/v1_migration_gate.py \
  database/source/batch_01_adjudicated.yaml \
  database/source/batch_02_adjudicated.yaml

PYTHONDONTWRITEBYTECODE=1 python3 -B \
  database/migrations/verify_p19_compatibility.py
```

## 4. Active semantic delta

- `not_applicable` is a positive, evidenced classification of genuine
  inapplicability, not `met`, a waiver or an evidence gap.
- Permission is restricted to B2.4 on a positively established Mechanism
  path.
- Vehicles qualify only with B2.1--B2.4 all `met`.
- Mechanisms qualify only with B2.1--B2.3 all `met`, B2.4
  `not_applicable`, and valid R12M.
- No other B2 field/Object/path receives this permission.

## 5. Downstream gate

Successful activation removes only blocker `BLK-E23-B24-NA-R1-001` from
the existing joined E-23/F-119 bounded encoding set. It does not encode,
stage, canonicalise, promote or publish either record. The set resumes at
its governed pre-start point with all prior case boundaries preserved.

No Batch 4 is created. Batch 3 remains
`ADJUDICATION GATE / NOT PROMOTED`.
