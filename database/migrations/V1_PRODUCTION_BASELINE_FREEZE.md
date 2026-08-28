# V1 Production Baseline Freeze

**Date:** 2026-08-28

**Status:** FROZEN — Product HQ-authorised production baseline

**Freeze branch:** `governance/v1-production-baseline-freeze-2026-08-28`

**Freeze commit:** recorded by this artefact's containing commit; the durable commit SHA is the reproducible
baseline ref.

## 1. Authority and boundary

Product HQ accepted the Batch-1 Economic Reconstruction Product Test as **PASS WITH MATERIAL PRODUCT
LIMITATION**, decided PH-ER1 and PH-ER2, and authorised the V1 Production Baseline Freeze on 2026-08-28. The
decisions are registered as P-18 in `governance/PRODUCT_DECISIONS.md`.

The freeze is a governance state transition only. It makes no substantive normalisation and changes no schema,
Methodology, Coding Manual, validator, governed test, canonical record or product-test record. All governed
unresolved, `not_applicable` and rejected states are preserved.

## 2. Exact frozen baseline

SHA-256 values identify file bytes at the freeze commit. The commit and path together reproduce the governed
baseline.

| Component | Authoritative path | Version / status | SHA-256 before freeze registration |
|---|---|---|---|
| Product Brief | `governance/01_PRODUCT_BRIEF_v1.3_FINAL.md` | v1.3 FINAL | `d0e69c72f47f479e85fd1ed206b8fe2f4a80498aaf3c9f63d6926c66a08c8f65` |
| Product Decisions | `governance/PRODUCT_DECISIONS.md` | approved through P-18 at freeze commit | `63c5c85eb8fcc7a5e46673e7b02d8651fe9b5fca0d2bf6b80f77a852b9e80fc1` |
| Minimum V1 Model | `database/schema/MINIMUM_V1_MODEL_v1.0.md` | FROZEN v1.1; filename retained by change control | `4f1f9024312bffaa39141d4cc2ada6c18a66792cf5f1851636d12d095e5e36e5` |
| V1 Coding Manual | `database/schema/V1_CODING_MANUAL_v1.0.md` | FROZEN v1.1; filename retained by change control | `d75b2cd3d18ec392e6bd92b8bb4306693fd1bdeccf20ec1fc24c426e5274f607` |
| Methodological Constitution | `methodology/02_METHODOLOGICAL_CONSTITUTION_v1.5.md` | active canonical v1.5 | `c17335c62e8d6d8ba0c785aecf4458e8a90048bd14437c860a197df91f87d88a` |
| Economic Reconstruction Coding Manual addendum | `methodology/V1_CODING_MANUAL_ECONOMIC_RECONSTRUCTION_ADDENDUM_v1.5.md` | active normative v1.5 | `499166ea0888df22dd95adbfffc4066f3256e18cadabec769e48067705494f14` |
| Mandatory migration gate | `database/schema/v1_migration_gate.py` | P-16/P-17-synchronised semantics | `b78ed04b0ee34d778d04f94101cf37ec3779a6b5e98e73a7097a62043f467a32` |
| Governed validator tests | `database/schema/tests/test_p16_p17_validator.py` | P-16 16 cases; P-17 11 cases | `e516870a6a6b8843f05fc44271529eef7038d3065438703a219d972f45d252ce` |
| Migration QA protocol | `database/migrations/V1_MIGRATION_QA_PROTOCOL.md` | mandatory v1.3 | `ca962d50195d8faf34a192bcfda032580e0d67b6a2b4cbc2032e0889d70d38e7` |
| Migration plan | `database/migrations/V1_MIGRATION_PLAN.md` | v1.0 | `022c6dced319cffb31d93ccd60ec847837bf70dfed32f2700c1305be54bdf0e2` |
| Canonical Batch-1 dataset | `database/source/batch_01_adjudicated.yaml` | canonical V1; G3-approved and promoted | `bfe3249ed579421bbfe43e8a669efa0c05190dfaac616b4e8d3a8dee6e3c460f` |
| Batch-1 promotion record | `database/migrations/BATCH_01_PROMOTION.md` | completed | `83eeac6941217d2b97a7aff62ec9927bafc2554a9095d25f2a100358528bd8b2` |
| Batch-1 G3 record | `database/migrations/BATCH_01_G3_CONSISTENCY_REVIEW.md` | PASS | `71ea70c79f1f596e094355749a598dc543d121f4acb6428a6fef9650a7655f3f` |
| Accepted Product Test report | `database/migrations/BATCH_01_ECONOMIC_RECONSTRUCTION_PRODUCT_TEST.md` | COMPLETE; PASS WITH MATERIAL PRODUCT LIMITATION | `ac2594b13ebfdbe10172df5bd321f04be100caa6cb3cf46ca36ae5b6d2e12990` |

## 3. Provenance

- Model/manual documentary v1.1 provenance: `e8cc4ece63113dc8153ef8064351073993243b39`.
- Methodology P-17 integration lineage includes `da9d6ed28b2b3ef05cdf8a2dfab4b79d39e68982`; the current frozen
  authoritative versions are the later v1.5 Constitution and v1.5 Economic Reconstruction addendum named above.
- Validator sync: `6e2d333eb0e99f4bd2be47c5807ae058ef662494`.
- Batch-1 construction: `11479340243b2a49ab0c03e403552e6d40238655`.
- Batch-1 G3: `41d4b917258d74d81bd1c04ab94599745dc3d1a6`.
- Canonical promotion: `abb9881aecd4c1f29dfbc312da8821f10ca512e3`.
- Accepted Product Test: `b97788c8b805d61881fd6c35cb5e548022a88fb0`.
- Canonical dataset Git blob at promotion and immediately before freeze registration:
  `a6bea341efa7e82e1f0cb5e7db6fa8869960bb5a` in both states.

## 4. Freeze verification

Run from the repository root:

```text
python3 database/schema/v1_migration_gate.py database/source/batch_01_adjudicated.yaml
python3 -m unittest -v database/schema/tests/test_p16_p17_validator.py
```

Result on 2026-08-28:

- canonical dataset: **0 violations of implemented validation rules**;
- P-16 governed tests: **16/16 PASS**;
- P-17 governed tests: **11/11 PASS**;
- candidates: **10**;
- Objects: **9**;
- rejected candidates: **1**;
- Entities: **26**;
- Legs: **31**;
- evidence pointers: **99**;
- canonical dataset substantive identity/provenance: **PASS** — Git blob matches promotion commit;
- qualification, unresolved and `not_applicable` states: unchanged;
- F-118 rejected-candidate disposition: unchanged;
- F-03 A/B/C/D provenance separation: unchanged;
- P-13 Leg-level semantics: unchanged;
- P-16 Vehicle logic: unchanged;
- P-17 return-attribution semantics: unchanged;
- accepted Product Test finding: registered under P-18/PH-ER2 as Product / UX presentation requirement,
  not as a schema or Methodology change.

## 5. Corpus-migration starting state

Corpus migration is authorised in principle but **was not started by this freeze**. Its starting ref is the durable
freeze commit on `governance/v1-production-baseline-freeze-2026-08-28`, using the exact baseline above.

Existing operational prerequisites remain those already governed by the frozen repository artefacts: use the two
immutable legacy inputs described by `database/legacy/README.md`; follow `V1_MIGRATION_PLAN.md` v1.0 and mandatory
`V1_MIGRATION_QA_PROTOCOL.md` v1.3; construct in staging; apply the mandatory machine gate, independent second read
and G3 before promotion; preserve explicit uncertainty and provenance; and make no corpus-level claim before
migration evidence supports it.

If migration exposes an economically material relationship frozen V1 cannot represent, stop that issue, document
the empirical failure and return to Product HQ. Do not redesign V1 autonomously.

F-10, F-121 and F-128 are priority candidates for a separate future Homepage track only. They were not modified
or reviewed for publication readiness in this freeze.
