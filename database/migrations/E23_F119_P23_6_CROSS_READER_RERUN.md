# E-23/F-119 — Renewed P-23.6 Cross-Reader Consistency Review

```text
STATUS: FAIL — MATERIAL BLIND-READER DIVERGENCE REMAINS
BLOCKER: BLK-F119-P236-BR-DIVERGENCE-001
CORRECTIVE K-3: COMPLETE AND VALIDATED
BLIND READER: VALID AND IMMUTABLE
G3: NOT STARTED
```

**Date:** 2026-09-01

**Governance authority:** `fdecf98c42aa20bd7dcb7fcaad429addc0f795b8`

**Pre-correction K-3:** `debfa97a3a303decf0c5fe24fb938a047df71cff`

**Corrected K-3:** `8430562b33e8f87a9e6ba50b109a7a396ee16da4`

**Immutable Blind Reader:** `f63057f10d8428c45c15e71d5d4a997b47627b6e`

**Corrective disposition:** `database/migrations/E23_F119_QA5_CORRECTIVE_RE_REVIEW.md`

## 1. Corrective-review result

The bounded QA Protocol section 5 review resolved all five convention questions under existing governance. Four K-3 convention dispositions required correction; `qualifying_payment_state: unresolved` was retained. No new research, Methodology change, schema change, controlled-vocabulary change or Blind Reader rerun occurred.

The corrected K-3 passes the migration gate with 2 Objects, 5 Entities, 12 Legs, 61 evidence pointers and zero violations. The full governed regression is 37/37 PASS. P-19 compatibility, Product Decision integration/uniqueness and canonical Batch 1/2 stability also pass.

## 2. Convergence improved by the authorised corrections

The corrected K-3 now converges with the immutable Blind Reader on four previously divergent conventions:

- `mixed_economics: false`;
- capital-in `conditionality: none`;
- capital-in `return_expectation: unresolved`;
- conventional-revenue Leg `realisation: unresolved`.

These changes were rule-derived and evidence-bounded. They were not made merely to agree with the Blind Reader.

## 3. Material divergences that remain

| Area | Corrected K-3 | Immutable Blind Reader | Renewed assessment |
|---|---|---|---|
| Revenue-support upstream boundary | source identity `unknown`; attribution stops at DC Water; no ratepayer/customer look-through | `DC Water system customers / ratepayers` | **Material boundary divergence.** The BR crosses an explicit Product HQ hard boundary. |
| Realised result completeness | 19.56% runoff reduction; Tier 2; USD0 contingent transfer in both directions | as-expected band; USD0 both directions | **Material completeness divergence.** The exact accepted performance and Tier facts are not reproduced. |
| `qualifying_payment_state` | `unresolved` | `not_applicable` | **Material convention divergence remains in the immutable comparison.** Existing governance requires `unresolved`; the BR positively over-encodes inapplicability. |

The governed answer is known for each item, but the blind output remains materially different. P-23.6 tests cross-reader reproducibility, not only whether later governance can select the correct encoding. The immutable Blind Reader output therefore cannot be treated as materially convergent on these fields.

## 4. Relationship completeness

The bounded completeness review passes for both records:

- neither E-23 nor F-119 omits a sufficiently evidenced governed economic relationship;
- neither record duplicates a relationship;
- K-3 creates no unsupported Payer attribution;
- K-3 imports no project, upstream or downstream economics across the accepted Object boundary;
- E-23 keeps BCF separate from the Stewardship Payments Fund and Total Fund Deposit;
- F-119 preserves Project A as the financed activity/performance reference, the sole P-14 designated-allocation B2.3 path and the DC Water attribution stop.

No K-3 relationship correction beyond the authorised convention corrections is required.

## 5. Gate result and stop

The renewed P-23.6 comparison is **FAIL — MATERIAL BLIND-READER DIVERGENCE REMAINS**.

In accordance with Product HQ's stop condition:

- the valid Blind Reader output is not modified or rerun;
- no further K-3 correction is made;
- G3 is not started;
- no canonicalisation, promotion, publication, Batch 4 action or new research occurs.

Product HQ adjudication is required on the process consequence of a valid blind read that remains materially divergent after the authorised corrective review. Workstream 12 does not locally waive or redefine the P-23.6 pass condition.

Batch 3 remains `ADJUDICATION GATE / NOT PROMOTED`.
