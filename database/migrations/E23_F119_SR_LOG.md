# E-23 / F-119 independent second-read log

```text
STATUS: G2 SR COMPLETE — NON-CANONICAL, NOT PROMOTED
SESSION: SR-E23F119-01
DATE: 2026-09-01
STARTING REF: 0419d5a3ae6f1dadf682167c3581352cf039608c
BRANCH: review/e23-f119-sr-2026-09-01
```

## Scope and authority

This is the governed independent second read for exactly `E-23` and `F-119` under the
current governance identity register, Methodological Constitution v1.6, frozen Minimum
V1 Model / Coding Manual internal v1.2, Economic Reconstruction addendum v1.6, the
mandatory QA protocol, and P-19 class/path-specific R1.

The output is `database/staging/e23_f119_sr.yaml`. It is an SR assessment only. It is
not the record of encoding, is not canonical, and authorises no reconciliation,
promotion, publication or Batch 4. Batch 3 was not touched.

## Permitted inputs used

- `governance/01_PRODUCT_BRIEF_v1.3_FINAL.md`
- `governance/PRODUCT_DECISIONS.md`
- `governance/PRODUCT_DECISION_ID_SUPERSESSION_P19_P23.md`
- `methodology/02_METHODOLOGICAL_CONSTITUTION_v1.6.md`
- `methodology/V1_CODING_MANUAL_ECONOMIC_RECONSTRUCTION_ADDENDUM_v1.6.md`
- `database/schema/MINIMUM_V1_MODEL_v1.0.md`
- `database/schema/V1_CODING_MANUAL_v1.0.md`
- `database/schema/v1_migration_gate.py`
- `database/migrations/V1_MIGRATION_QA_PROTOCOL.md`
- `database/migrations/V1_MIGRATION_PLAN.md`
- `database/migrations/V1_PRODUCTION_BASELINE_FREEZE_P19_P23.md`
- `database/migrations/E23_F119_PRESTART_SOURCE_ACCESS_MANIFEST.md`
- only lines 453–470 of `database/legacy/enabler_markets_register.yaml.md`
  (`E-23`) and lines 2880–2899 of `database/legacy/nature_funds_register.yaml.md`
  (`F-119`)
- the original official sources reopened through the manifest routes, listed below

No prior encoding was used as a template. The staging structure was authored directly
from the frozen schema/manual and checked only with the permitted migration gate.

## Information barrier and independence attestation

I attest that `SR-E23F119-01` is a separate second-reader session. Before completing
and recording the assessment, it did not open or receive any FR YAML, FR log, FR notes,
FR reasoning, FR qualification result, FR judgement values, FR branch or FR worktree.
It did not inspect the prohibited reader-controls file, BR material, any prior
`E-23`/`F-119` qualification/read/encoding/reconciliation/adjudication, Product HQ
record-level correspondence or dispositions, Team 03 research/evaluations, Data
Operations Registry/reporting, current project memory, or prior pilot/staging/canonical
encodings. It did not inspect `/private/tmp/ostrom-e23-f119-fr`.

No prohibited content was exposed. Repository filename enumeration displayed the name
of the prohibited controls file, but its contents were never opened, searched or used.
The independent evidence assessment was completed without comparison to another reader.

## Source-access attempts

### E-23

| Ref | Route | Result | Precise location / attempt |
|---|---|---|---|
| `E23-S1` | NSW `Credit obligations` guidance | opened | HTML lines 94–113; updated line 121 |
| `E23-S2` | NSW `Government administration` guidance | opened | HTML lines 94–123; updated line 132 |
| `E23-S3` | NSW `Biodiversity stewardship agreements` guidance | opened | HTML lines 94–101; updated line 118 |
| `E23-S4` | NSW `Understanding the biodiversity credits market` | opened | HTML lines 98–128 and 143–147 |
| `E23-S5` | Biodiversity Conservation Act 2016 current HTML | failed in SR environment | current HTML produced internal fetch error; official PDF and version-history routes returned HTTP 403 |
| `E23-S6` | Biodiversity Conservation Regulation 2017 current HTML | failed in SR environment | current HTML produced internal fetch error; official PDF and version-history routes returned HTTP 403 |

The four opened NSW pages are mutable live guidance. They establish the common scheme
mechanics used here but are not fixed historical snapshots, executed agreements, fund
receipts, credit-register extracts or transaction-level records. No provision-level
claim was taken from the inaccessible Act or Regulation routes. Their failure was not
treated as negative evidence.

### F-119

| Ref | Route | Result | Precise location / attempt |
|---|---|---|---|
| `F119-S1` | current EPA overview | opened | HTML lines 3–7 and 35; official 19 January 2021 snapshot also opened at lines 16–23 |
| `F119-S2` | EPA April 2017 five-page report | opened | PDF pp.1–5; key mechanics p.1 lines 9–29, p.2 lines 39–67, p.5 lines 181–199; NEPIS text fallback opened |
| `F119-S3` | DC Water 272nd Board package | opened after same-domain filename-normalisation redirect | PDF pp.34–35, extracted lines 1220–1264 |
| `F119-S4` | DC Water EIB results fact sheet | opened | PDF pp.1–3, extracted lines 0–67; outcome at p.2 lines 37–41; official landing page opened as locator |

These sources establish issuance, main instrument mechanics, use of proceeds, project
performance and the no-contingent-payment result. They do not supply the executed
Private Placement Agreement, full offering documents, final mandatory-tender settlement,
later refinancing, investor-level cash records, or the independent validation opinion.

## Independent record assessments

### E-23 — NSW Biodiversity Offsets Scheme

**Boundary:** one statewide common-rule-system Mechanism. The Department and Trust are
administrators/intermediaries; no stewardship site, agreement, fund or strategic-delivery
arrangement was split into another Object without D2 evidence.

**B2:** `met / met / met / not_applicable`. The same bounded rule system establishes
typed credit obligations, creates credits through stewardship agreements, constrains
price, governs transfer and retirement, and provides the fund-payment obligation-transfer
route. Under positive P-19/R12M, Vehicle P-16 has no semantic subject on this established
Mechanism path. **Derived verdict: `qualifies`.**

**Economics:** developer classes are the evidenced compliance Payers; the Trust is not
substituted for them where it deploys transferred payments. Credit trades and fund charges
are `biodiversity_payment` paths. No Vehicle capital base or Investor Return is authored.
Official multi-period trade totals support continuing class-level operation but are not
made into synthetic transaction Legs.

**Key limitations:** no provision-level legislation read; no individual credit/fund
transaction, stewardship agreement or current market total; voluntary demand recurrence
not established; SODA details in the legacy note were not independently established.

### F-119 — 2016 DC Water Environmental Impact Bond

**Boundary:** one $25 million bond Vehicle issued by DC Water. Rock Creek Project A is
the bond's use of proceeds and performance reference, not a second financing Object.

**B2:** `met / met / met / met`. The distinct issued bond and its capital relationship
are evidenced; official results material states the proceeds supplied upfront capital for
77 green-infrastructure practices designed to mimic natural processes and manage runoff;
DC Water is the own entity and received the proceeds. **Derived verdict: `qualifies`.**

**Economics:** the original investors are return-seeking capital providers, not inferred
Payers. General DC Water net system revenues support the 3.43% fixed coupon and any
contingent return. The $3.3 million upside payment and downside risk-share are
Nature-performance `terms`, not an incoming Nature-payment engine. Official results
affirmatively establish that neither contingent transfer was due. Principal restoration
is preserved in the assessment but not mislabelled as positive return.

**Key limitations:** no executed PPA or complete offering documents; no final tender,
principal-settlement or later-refinancing evidence; no investor-level allocation; no
claim-level allocation of net system revenue to ratepayer classes; closure unresolved.

## Fourteen-area sign-off

All fourteen QA §3 areas are individually signed for each record in the YAML:

1. every B2 condition state and basis;
2. every Leg's `nature_relationship`;
3. independent basis on every `existence` Leg;
4. `support_type` and `revenue_source`;
5. return attribution state and link basis;
6. Payer identity/state, object, driver and benefit;
7. allocation boundary;
8. evidenced `return_expectation`;
9. evidence linkage and confidence;
10. deployment class;
11. negative findings;
12. rejected candidates;
13. D4/cross-level relationships; and
14. Object boundary.

The Economic Reconstruction areas are also recorded: Object-boundary economic source,
Nature-value four-part assessment, capital-side return form, attribution, lifecycle and
negative-finding protocol. `commercial_operating_revenue` on `F119-L5` is flagged as a
controlled-vocabulary first-use candidate for G3 review; SR did not resolve that later-stage
review in flight.

## Prohibited inference / look-through controls applied

- Legacy `anchor`, `quadrant`, `scope`, `mismatch`, `market_role`, `nature_thesis`,
  `enabler_ref`, register confidence and Mechanism labels were retained only as lineage.
- Capital Provider was not equated with Payer.
- E-23's Trust was not double-counted as upstream Payer on downstream purchases.
- F-119's performance indexation was not converted into a Nature-payment engine.
- DC Water net system revenue was not traced indefinitely to ratepayers, customers or taxpayers.
- Neither record inherited project/site-level economics without an evidenced D4 relationship.
- No ecological effectiveness, additionality, commercial viability, market prevalence,
  realised payment or closure claim was inferred from labels or source silence.
- Principal repayment was not treated as positive Financial Investor Return.

## Research-economics instrumentation

The session environment did not provide a reliable per-record active-time clock. In line
with QA §11, no post-hoc minute estimate was reconstructed. Source-access results and every
attempt are recorded contemporaneously above; neither record was parked because every
minimum official guidance/transaction route other than the two NSW legislation routes was
reached, and those two failures did not prevent claim-level assessment from the opened
official guidance.

## Machine gate

Command:

```text
PYTHONDONTWRITEBYTECODE=1 python3 -B database/schema/v1_migration_gate.py database/staging/e23_f119_sr.yaml
```

Result before commit:

```text
objects: 2   rejected/entity-only: 0   entities: 5   legs: 8   evidence pointers: 46
0 violations of implemented validation rules.
```

Per CM-93, this is only a statement about implemented validation rules. It is not
verification, audit, proof of Coding Manual compliance, promotion authority or a quality claim.
