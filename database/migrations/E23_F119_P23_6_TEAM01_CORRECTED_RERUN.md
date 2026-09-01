# E-23/F-119 — P-23.6 Rerun After Team 01 Corrective Disposition

```text
STATUS: FAIL — MATERIAL BLIND-READER DIVERGENCE REMAINS
BLOCKER: BLK-F119-P236-BR-DIVERGENCE-001
TEAM 01 CORRECTIVE DISPOSITION: APPLIED AND VALIDATED
BLIND READER: VALID AND IMMUTABLE
G3: NOT STARTED
```

**Date:** 2026-09-01

**Governance authority:** `fdecf98c42aa20bd7dcb7fcaad429addc0f795b8`

**Team 01-corrected K-3:** `0092a5ed829abbadda1ec6bbf8f17f295d893f29`

**Immutable Blind Reader:** `f63057f10d8428c45c15e71d5d4a997b47627b6e`

**Team 01 disposition:** `database/migrations/E23_F119_QA5_TEAM01_CORRECTIVE_DISPOSITION.md`

## 1. Validation

The corrected K-3 passes:

- mandatory migration gate: 2 Objects, 5 Entities, 12 Legs, 61 evidence pointers, 0 violations;
- full governed regression: 37/37 PASS;
- P-19 canonical compatibility: PASS;
- Product Decision integration and uniqueness: PASS;
- canonical Batch 1/2 bytes and validator output: unchanged.

No new research, schema change, controlled-vocabulary change, Methodology change or Blind Reader rerun occurred.

## 2. Convention comparison after Team 01 correction

| Convention | Team 01-corrected K-3 | Immutable BR | Result |
|---|---|---|---|
| `qualifying_payment_state` | `not_applicable` | `not_applicable` | converged |
| `mixed_economics` | `false` | `false` | converged |
| capital-in conditionality | `none` | `none` | converged |
| return expectation | `market` | `unresolved` | **material divergence; BR under-encodes documented mechanics** |
| conventional-revenue realisation | `unresolved` | `unresolved` | converged |

## 3. Other material differences that remain

1. **Prohibited upstream attribution:** K-3 stops support attribution at DC Water and leaves the upstream source unidentified. BR assigns “DC Water system customers / ratepayers,” crossing the explicit no-look-through boundary.
2. **Accepted-result completeness:** K-3 preserves 19.56% runoff reduction, Tier 2 and USD0 contingent transfer in both directions. BR records only the as-expected band and USD0 in both directions, omitting the exact accepted result and Tier.

The Object, qualification, sole P-14 B2.3 path, nine relationship types, Nature Relationship treatment, zero contingent transfer and no-Nature-payment-engine return architecture otherwise converge.

## 4. Relationship completeness

PASS for E-23 and F-119. No relationship correction is required. The corrected K-3 adds no relationship, duplicate, unsupported Payer, ratepayer look-through, second Project A Object or cross-boundary economic import. E-23 is unchanged and continues to keep BCF separate from the Biodiversity Stewardship Payments Fund and Total Fund Deposit.

## 5. Gate result

Three material cross-reader differences remain: one prohibited attribution, one required-fact completeness omission and one governed return-expectation classification difference. The governed answers are established, but the immutable Blind Reader did not materially reproduce them.

Therefore renewed P-23.6 remains **FAIL — MATERIAL BLIND-READER DIVERGENCE**. Under Product HQ's explicit stop condition, Workstream 12 stops and returns the result. G3 is not started, and the Blind Reader is neither rerun nor modified.

This report supersedes the operational conclusion in `E23_F119_P23_6_CROSS_READER_RERUN.md`, which was produced before the delayed Team 01 disposition arrived. Both reports remain in lineage; this Team 01-corrected rerun is the operative comparison.

No Batch 4, canonicalisation, promotion or publication occurred. Batch 3 remains `ADJUDICATION GATE / NOT PROMOTED`.
