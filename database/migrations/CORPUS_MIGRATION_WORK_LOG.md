# Corpus Migration Work Log

```
STATUS: IN PROGRESS — BATCH 2
```

**Started:** 2026-08-28  
**Authority:** Product HQ instruction to begin corpus migration  
**Migration branch:** `migration/batch-02-corpus-2026-08-28`  
**Starting baseline ref:** `22912c2f9712513c3daab2468bebb05b0278e74a`

## Immediate start confirmation

- **Corpus migration started:** yes.
- **Frozen baseline:** the branch starts at the exact V1 Production Baseline ref above. Frozen baseline
  components are inputs and are not changed by this workstream.
- **First corpus-migration batch / scope:** **Batch 2, n=12**, taking the first twelve remaining funds-register
  records in immutable register order after excluding the ten already promoted in canonical Batch 1:
  `F-01`, `F-02`, `F-04`, `F-05`, `F-06`, `F-07`, `F-08`, `F-09`, `F-11`, `F-12`, `F-13`, `F-14`.
- **Why this scope is governed:** `V1_MIGRATION_PLAN.md` directs later batches to use the standing 12–15
  guidance, remain mixed, and otherwise proceed in funds-register order. Twelve is the smallest permitted
  ordinary batch and does not pre-empt the separately identified 23-record operator cohort.
- **Next governed return point:** completion of Batch 2 through its batch checkpoint: governed reconstruction,
  staging, whole-batch G1, independent G2, reconciliation and human adjudication where required, blind
  re-encode, the P-14.6 Cross-Reader Consistency Review, G3, and promotion or an explicit held-out disposition.
  Batch 3 is not started before Product HQ receives the Batch-2 checkpoint packet.

## Controls carried into Batch 2

- Legacy inputs remain immutable.
- Reader outputs remain separate and non-canonical.
- The integration owner works post-reconciliation and pre-BR-comparison, performs no new research, and does
  not use Blind Reader output to construct the record of encoding.
- P-14.6 Cross-Reader Consistency Review is blocking before G3/promotion and will record its responsible role,
  inputs, systematic-convention findings, dispositions, and completion state.
- Existing follow-ups do not license changes to frozen schema, Methodology, coding rules, Product Decisions,
  validator semantics/tests, or canonical Batch 1.
- Any empirical representation failure or other early-return condition is documented and escalated without
  redesign in flight.

