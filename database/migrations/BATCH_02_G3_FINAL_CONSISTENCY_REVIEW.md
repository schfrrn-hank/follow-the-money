# Batch 2 — final G3 cross-record consistency review

**Date:** 2026-08-28

**Review branch:** `correction/batch-02-g3-yaml-serialization-2026-08-28`

**Reviewed staging state:** `database/staging/batch_02_adjudicated.yaml` after correction commits
`2ef38c0` and `a24840b`

**Frozen V1 Production Baseline:** `22912c2f9712513c3daab2468bebb05b0278e74a`

**Boundary:** fresh cross-record consistency review only. No new research, adjudication,
Methodology/schema/Product Decision/validator change, promotion, Batch 3 or Website/UX implementation.

## 1. Verdict

**G3 PASS — READY FOR AUTHORISED CANONICAL BATCH-2 PROMOTION**

All seventeen Batch-2 YAML scalar-preservation defects identified across the prior G3 runs are now
mechanically corrected. Each correction preserves the exact intended prose reconstructed from the
parsed scalar head and accidental null-valued key fragments. No substantive state changed.

The corrected Batch-2 staging representation is cross-record consistent under the frozen V1 Production
Baseline and mandatory Migration QA Protocol. Remaining unresolved values are evidence-bounded and
representation-valid.

## 2. Machine and structural gates

```text
python3 database/schema/v1_migration_gate.py database/staging/batch_02_adjudicated.yaml
objects: 11   rejected/entity-only: 2   entities: 21   legs: 24   evidence pointers: 70
0 violations of implemented validation rules.

python3 -m unittest database.schema.tests.test_p16_p17_validator -v
Ran 27 tests
OK
```

Additional parsed-structure checks:

- prose-like or punctuation-bearing unexpected mapping keys: 0
- unique Object IDs: 11/11
- unique Leg IDs: 24/24
- Entity endpoint resolution: PASS
- Object/Leg ownership references: PASS
- economic-support and Investor Return references: PASS
- designated-allocation Object references: PASS
- qualification payload preservation: PASS

Evidence distribution: 70 pointers; 60 explicit/explicit-fact/high and 10
explicit/analyst-interpretation/medium.

## 3. Cross-record findings

| Check | Result | Finding |
|---|---|---|
| Object boundaries | PASS | Eleven Objects preserve the governed boundaries. F-09 remains two phase Objects; F-12 retains the Amazon Reforestation Fund rather than substituting Mombak; F-07 and F-14 retain the evidenced vehicle/fund boundary rather than the platform/operator aggregate. |
| Entity boundaries | PASS | All identified endpoints resolve to the 21-Entity registry. Operators, managers and unresolved counterparties are not substituted for Vehicle entities. |
| Relationship / Leg semantics | PASS | Capital in, capital deployment, revenue in and capital return remain directional and distinct. Twenty-four Legs reconstruct economically material relationships without treating contextual evidence as a reason to maximise Leg count. |
| Omission / over-encoding QA class | PASS | The QA §5 additions close the governed omitted-material-relationship findings. No investor return is manufactured from expectations; no issuer use-of-proceeds look-through, platform aggregate, project financing, portfolio-company revenue or continuous payment-to-return chain is added without evidence. |
| P-13 Nature Relationship | PASS | `existence`, `terms`, `none` and `unclear` are assigned at Leg level according to the relationship object. The distributions are 11 existence, 2 terms, 8 none and 3 unclear. |
| Lifecycle / realisation | PASS | Eleven realised, seven continuing and six contracted Legs remain distinct. Contracted commitments and intended deployments are not promoted to completed actuals. |
| Economic Source | PASS | Credit service, biodiversity payment, philanthropic grant and other evidenced support remain analytically distinct. Ordinary capital deployment is not recoded as revenue or payment. |
| Payer vs Capital Provider | PASS | Capital providers are not treated as Payers merely by providing capital. Payer blocks appear only where P-13 requires them; downstream movements point to the upstream Payer Leg rather than double-counting a Payer. |
| Investor Return / P-17 | PASS | F-01 general pooled-vehicle return is separated from credit-service receipts and has no Nature-engine attribution. F-11 outcome-linked return is separately represented and specifically attributed only under evidenced instrument mechanics. No other return is inferred. |
| P-14 designated allocation | PASS | F-04 and the two F-09 phases preserve narrow, Object-specific allocation boundaries. No combined F-09 USD 400 million Object or wider manager/platform allocation is created. |
| Qualification / unresolved | PASS | Six Objects qualify and five remain unresolved. No qualification is authored or changed by the serialization corrections; B2-A1–B2-A7 remain intact. |
| Rejected/entity-only dispositions | PASS | F-06 and F-13 remain entity-retained rejected candidates. Their company-level contextual relationships are not collapsed into synthetic Objects or Legs. |
| Evidence pointers | PASS | All 70 pointers retain source, linkage, statement and confidence fields. Cross-references resolve and no pointer was upgraded during G3. |
| Frozen baseline integrity | PASS | No frozen schema, Methodology, Product Decision, validator or canonical Batch-1 component changed. |

## 4. Per-record status

| Record | Result |
|---|---|
| F-01 | PASS — four separate Legs preserve fund capital, deployment, credit service and investor return; mixed portfolio and Nature attribution remain unresolved. |
| F-02 | PASS — fund capital and ordinary thematic deployment are represented without manufacturing a Nature payment or designated allocation. |
| F-04 | PASS — GCF capital and MSLF2 sustainable-land deployment remain distinct; the allocation is bounded to MSLF2. |
| F-05 | PASS — contracted capital and intended VC deployment remain contracted; completed portfolio investment is not inferred. |
| F-07 | PASS — corporate biodiversity-payment entry and downstream conservation deployment remain two distinct Legs with one upstream Payer identity. |
| F-08 | PASS — investor capital and listed-equity deployment are represented; legal boundary and Nature qualification remain unresolved without look-through. |
| F-09 | PASS — 2021 and 2023 phase Objects, allocations and deployments remain separate. |
| F-11 | PASS — investor capital, foregone-coupon support, GEF biodiversity payment and investor return remain distinct; P-17 attribution is preserved. |
| F-12 | PASS — Object identity is retained while fund-level offtake attribution remains unresolved; no Leg is manufactured. |
| F-14 | PASS — donor payment and downstream project movement remain distinct with no double-counted Payer. |
| F-06 / F-13 | PASS — entity-only rejection dispositions remain bounded and unchanged. |

## 5. Decision

- Blocking inconsistencies: none.
- Empirical V1 representation failure: none observed.
- Product or Methodology decision required: none.
- Substantive changes during scalar repair: none.
- Promotion: authorised condition satisfied; promotion may proceed under the existing Product HQ grant.

