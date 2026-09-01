# E-23/F-119 — P-23.6 Cross-Reader Consistency Review / F-119 Blind Comparison

```text
STATUS: FAIL — MATERIAL BLIND-READER DIVERGENCE
BLOCKER: BLK-F119-P236-BR-DIVERGENCE-001
G3: NOT STARTED
K-3: UNCHANGED
```

**Date:** 2026-09-01

**Governance authority:** `fdecf98c42aa20bd7dcb7fcaad429addc0f795b8`

**Frozen K-3:** `debfa97a3a303decf0c5fe24fb938a047df71cff` — `database/staging/e23_f119_k3.yaml`

**P-21 isolated basis:** `b6c560e484791ae5c8f72e139c0924e2d3c74b70`

**Committed blind result:** `f63057f10d8428c45c15e71d5d4a997b47627b6e` — `database/staging/e23_f119_br_f119.yaml`

**Sequence attestation:** the integration owner committed K-3 before the Blind Reader was launched and did not inspect any BR material until the BR output was independently complete and committed.

## 1. Blind-reader validity

The F-119 Blind Reader confirms a no-history, no-project-memory session and use of only the sealed root tree. It did not receive FR, SR, reconciliation, adjudication, K-3, canonical, research, legacy-record, or Product HQ material. All three frozen official PDFs were opened; their checksums matched the seal. The Blind Reader committed its output before comparison.

Its migration-gate result was:

```text
objects: 1
rejected/entity-only: 0
entities: 3
legs: 9
evidence pointers: 25
0 violations of implemented validation rules
```

The blind read is valid. Validator silence is not treated as substantive correctness.

## 2. Material convergence

K-3 and BR independently converge on all of the following:

- one Vehicle Object at the bounded 2016 DC Water Environmental Impact Bond;
- Rock Creek Project A as the financed activity/performance reference, not a second financing Object;
- B2.1–B2.4 `met` and derived `qualifies`;
- a P-14 designated allocation of the bounded USD25 million capital base to Project A as the sole B2.3 path;
- investor capital-in as `terms`, never `existence`;
- no separate procurement/self-Payer `existence` Leg;
- the same nine economically material relationship types: two capital-in, one conventional-revenue support, two fixed-coupon return, two contingent outcome-return and two investor risk-cover relationships;
- contingent performance/return relationships as `terms` and `not_realised`;
- USD3.3 million as aggregate contingent exposure, not issue size or realised payment;
- zero contingent transfer in both directions;
- no Nature-payment engine funding investor return;
- unresolved executed agreement, tender/refinancing/settlement and investor-specific allocations.

This independently reproduces Product HQ's Option A B2.3 representation and the main Object/qualification/economic architecture.

## 3. Structured differences

| Area | K-3 | Blind re-encode | Class / materiality |
|---|---|---|---|
| Object/Entity identifiers | operational IDs `F-119`, `EN-*` | reader-local IDs | B — editorial only |
| Conventional revenue upstream boundary | source identity `unknown`; support attribution stops at DC Water; explicit no-ratepayer-look-through | `class_identified: DC Water system customers / ratepayers` | C — **material prohibited attribution** under the binding Product HQ boundary |
| Revenue-support realisation | `continuing` | `unresolved` | C — material lifecycle/evidence-sufficiency difference |
| Realised result | exact 19.56% runoff reduction, Tier 2, USD0 both directions | only “within the as-expected band”; zero both directions | F — material omission of two required accepted facts, not a contradictory result |
| Qualifying-payment state | `unresolved`, because qualification rests on allocation and no existence Leg is established | `not_applicable` | C — material derived-state convention difference |
| Mixed economics | `true`, distinguishing allocation/terms from conventional support | `false` | C — material economic-structure convention difference |
| Capital-in conditionality | `performance` | `none` while Nature Relationship remains `terms` | C — relationship-attribute difference requiring governed consistency treatment |
| Capital return expectation | `market` | `unresolved` | C — evidence/classification difference |
| Evidence density | K-3 F-119 carries the joined-set evidence floor and exact accepted result | BR uses 25 pointers and records the supplied PDFs only | B/F — granularity is editorial; omitted accepted result is material as above |

## 4. Central P-23.6 finding

The two encodings reproduce the same Object boundary, qualification, sole designated-allocation B2.3 path, Leg architecture, Nature Relationship treatment and zero contingent-transfer result. They do **not** expose materially the same full economic/support and derived-state representation.

Most importantly, the Blind Reader crosses the explicit Product HQ stopping boundary by assigning conventional revenue upstream to “system customers / ratepayers.” Calling those actors non-Nature Payers does not cure the look-through: the decision states that repayment-support and Payer attribution stop at DC Water and that no ratepayer look-through is permitted. K-3 correctly preserves the upstream source as unknown.

The missing exact 19.56% and Tier 2 values do not contradict K-3 but fail to reproduce two expressly preserved facts. The `qualifying_payment_state`, `mixed_economics`, conditionality, return-expectation and revenue-realisation differences demonstrate additional convention drift.

Therefore the answer to the reproducibility question is **partial but not material convergence overall**. P-23.6 is **FAIL — MATERIAL READER DIVERGENCE**.

## 5. Error / ambiguity / representation assessment

- **Existing adjudication controls the ratepayer issue.** No semantic re-adjudication is needed to know which boundary governs K-3; the BR attribution is rejected for the record of encoding.
- **Reader completeness error candidate:** omission of 19.56% and Tier 2 from the blind output.
- **Operational convention ambiguity:** `qualifying_payment_state`, `mixed_economics`, capital conditionality, return expectation and conventional-revenue realisation are not reproduced consistently.
- **Empirical V1 representation failure:** none established. Both files can represent their selected values and pass the implemented gate.
- **Information-barrier failure:** none.
- **K-3 correction authorised by this review:** none. K-3 remains byte-unchanged.

## 6. Blocking effect and requested disposition

The mandatory blind-comparison gate is not satisfied. G3 is not started.

Because Product HQ required any new material disagreement to return rather than be resolved operationally, Workstream 12 stops here under `BLK-F119-P236-BR-DIVERGENCE-001`.

Recommended next gate: authorise a bounded QA Protocol §5 two-record corrective re-review focused only on:

1. confirming no E-23 or F-119 K-3 relationship is omitted or over-encoded;
2. retaining the already governed no-ratepayer-look-through and exact-result boundaries;
3. adjudicating the cross-reader conventions for qualifying-payment state, mixed economics, capital conditionality, return expectation and revenue-support realisation; and
4. re-running K-3 validation/regression and P-23.6 before G3.

The clean Blind Reader is not void and need not be rerun. No correction may be copied mechanically from BR, and no new research is requested.

## 7. Authority boundary

No G3, canonicalisation, staging into an existing batch, promotion, publication, or Batch 4 action occurred. Batch 3 remains `ADJUDICATION GATE / NOT PROMOTED`.
