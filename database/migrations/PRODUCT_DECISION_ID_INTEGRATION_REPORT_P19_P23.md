# Product Decision ID Integration Report — P-19 through P-23

**Date:** 2026-09-01

**Status:** CONTROLLED INTEGRATION VALIDATED; BASELINE FREEZE PENDING

**Authority:** Product HQ decision `BLK-P19-DECISION-ID-COLLISION-001 / PRE-EXISTING P-12–P-14 COLLISIONS`

## 1. Scope

This integration resolves every Product Decision ID collision found by the complete authoritative-register scan. It preserves the P-19 technical implementation lineage and integrates the mechanisms-first-class decision as P-20. It corrects the later duplicate identities P-12/P-13/P-14 to P-21/P-22/P-23.

No Product Decision is substantively re-adjudicated. No canonical record, methodology semantic, schema, validator rule, qualification outcome, staging record, promotion state or publication state changes.

## 2. Global uniqueness preflight

The complete top-level Product Decision heading inventory was parsed from `governance/PRODUCT_DECISIONS.md`, not sampled by a bounded ID range.

Result after authorised correction:

- 23 Product Decisions;
- 23 unique IDs;
- exact ordered range P-01 through P-23;
- no additional duplicate or missing ID;
- P-12/P-13/P-14 retain the earlier decisions;
- P-19 retains the implemented B2.4 decision;
- P-20/P-21/P-22/P-23 carry the adjudicated corrected identities.

Reproduce with:

```text
python3 governance/validate_product_decision_ids.py
```

## 3. Identity and provenance treatment

The operative register order is P-01 through P-20, then P-21 through P-23. The historical later decisions were moved as whole sections and received only their authorised ID substitutions, including their self-referential subsection labels.

The mechanisms-first-class text is byte-identical to remote lineage commit `c6c95b21e389cecf146906b91978c3de8c64f8b9` after normalising its former P-19 heading to P-20. P-19 is byte-identical to successor-baseline ref `73a13e18c46c75cdf74ca8c4fdace0087f33940d`.

`governance/PRODUCT_DECISION_ID_SUPERSESSION_P19_P23.md` provides the governed correction layer for immutable historical artefacts. Historical batch, migration, adjudication and provenance bytes are not silently rewritten.

## 4. Operative cross-reference corrections

The active Migration QA Protocol now references:

- P-21 for Blind Reader isolation and the retrospective `F-03` ruling;
- P-22 for the non-reader K-3 integration owner;
- the complete current Product Decision register through P-23.

The methodology navigation index now identifies the current register as unique through P-23. Existing references to Economic Reconstruction P-12, Leg-level classification P-13, designated allocation P-14 and B2.4 P-19 remain unchanged.

## 5. Validation results

- Product Decision uniqueness: PASS — 23/23 unique;
- governed regression: PASS — 37/37;
- B2.4 Mechanism vectors: PASS — 10/10;
- Vehicle P-16 vectors: PASS — 16/16;
- P-17 vectors: PASS — 11/11;
- canonical Batch 1 gate: PASS — zero violations;
- canonical Batch 2 gate: PASS — zero violations;
- P-19 compatibility: PASS;
- P-19 technical components, validator and tests: byte-identical to the active P-19 baseline;
- P-19 substantive decision: byte-identical;
- P-20/P-21/P-22/P-23 substantive decisions: byte-identical after authorised ID normalisation;
- canonical Batch 1/2 source bytes: unchanged;
- existing canonical encoding changes: zero.

Reproduce the integration-specific checks with:

```text
PYTHONDONTWRITEBYTECODE=1 python3 -B \
  database/migrations/verify_product_decision_integration.py
```

## 6. Downstream boundary

The E-23/F-119 joined set remains blocked until the regenerated baseline is committed, all checks pass again, and the integrated branch is pushed with advertised remote HEAD equal to local HEAD. Only then may the governance-ID blocker clear and the already-authorised pre-start controls resume.

This integration authorises no Batch 4, staging, canonicalisation, promotion or publication. Batch 3 remains `ADJUDICATION GATE / NOT PROMOTED`.
