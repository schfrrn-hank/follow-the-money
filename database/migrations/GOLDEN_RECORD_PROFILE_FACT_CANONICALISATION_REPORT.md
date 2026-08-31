# GOLDEN RECORD PROFILE FACT CANONICALISATION REPORT

**Date:** 31 August 2026

**Scope:** F-10, F-121 and F-128 only

**Status:** COMPLETE — factual canonical update committed; qualification and Frozen V1 architecture unchanged

**Authority:** Product HQ, Golden Record Profile Fact Canonicalisation

**Research basis:** `research/OSTROM_GOLDEN_RECORD_PROFILE_GAP_CLOSURE_v1.md`

**Canonical dataset:** `database/source/batch_01_adjudicated.yaml`

## 1. Accepted canonical updates by record

### F-10 — World Bank Amazon Reforestation-Linked Outcome Bond

- Separated trade/pricing on 13 August 2024 from issue/settlement on 20 August 2024.
- Added redemption at par, unsecured/unsubordinated status, no issuer call, no holder put, Luxembourg
  listing, ISIN XS2884011011 and Common Code 288401101.
- Added the profile-level variable-coupon formula and its collection-account, receipt, shortfall and
  termination conditions without converting the prospective amount into a realised or quantified return.
- Resolved the distinct bond-level roles of HSBC Bank plc, HSBC Bank USA, N.A., HSBC Securities (USA)
  Inc. and Citibank N.A., London Branch.
- Preserved the payer boundary: HSBC entity precision does not resolve who bears the post-verification
  payment, and Microsoft's project-level CRU purchase does not make Microsoft the issuer, direct note
  payer or direct counterparty to a bond-level relationship.

### F-121 — WWF France Nature Impact

- Preserved the realised EUR 2 million collected in 2023 as a distinct `capital_raised` amount.
- Added EUR 4.4 million total committed through June 2025 and its EUR 2.965 million first-call project
  subset as distinct `capital_committed` Amounts; neither is represented as disbursed cash.
- Added five first-call projects and seven second-call winners to the deployment relationship with
  `committed/selected ≠ disbursed` stated explicitly.
- Updated programme lifecycle to operating and raising and retained EUR 6 million secured through June
  2025 and EUR 7.7 million through end-2026 including future commitments in the capital-formation basis,
  without mis-typing either source-defined total as cash raised or a pure commitment.
- Added the source-reported resource mix — 89% companies, 10% individuals/legacies and 1% public subsidy —
  and 33 supporting companies with the May 2023–June 2025 reporting period retained.
- Preserved `no_financial_return`. Tax-deduction eligibility and ex-ante impact attestations are recorded
  as evidenced payer treatment, not investment yield, a tradeable credit or a capital-return relationship.

### F-128 — Threadneedle Property Unit Trust / Carlshead Farm

- Added NatureReturn as the specialist operating partner for habitat design, regulatory compliance and
  market engagement while retaining Columbia Threadneedle Real Estate as the trust's investment manager.
- Updated the whole-farm acquisition relationship to approximately 491 acres and circa GBP 6 million.
- Added the base-case low-double-digit unlevered IRR as a modelled whole-asset investment-case attribute,
  not realised return and not a unit-holder distribution.
- Preserved the separate 365-acre BNG allocation, its null allocation-specific monetary amount, the
  approximately 984 projected units and approximately GBP 17 million `projected_revenue` over ten years.
- Preserved `investor_return.form: unresolved` and made the absence of a BNG-receipt-to-unit-holder-
  distribution link explicit.

## 2. Rejected or deferred facts and reasons

### F-10

- Microsoft as issuer, direct note payer, bond-level Payer or direct bond counterparty: **rejected**.
  The evidence establishes a project-level Mombak/Microsoft CRU purchase only.
- Final Target CRU Linked Interest Amount, realised Mombak instalments, realised CRU-linked interest and
  secondary-market liquidity: **unresolved**. The reviewed evidence does not establish them.

### F-121

- EUR 6 million secured through June 2025 as `capital_raised`: **rejected**. The evidence does not split
  cash received from commitments.
- EUR 7.7 million through end-2026 as either realised capital or a pure commitment: **rejected**. It is a
  mixed source-defined total that includes future commitments.
- EUR 2.965 million or EUR 4.4 million as realised/disbursed: **rejected**. The source states allocation
  and commitment, not cash payment.
- Absolute amount, provider and receipt state for the 1% public-subsidy share: **unresolved**; no additional
  payment Leg is inferred.

### F-128

- Circa GBP 6 million and modelled IRR as facts of the 365-acre BNG allocation: **rejected**. Both attach
  to the whole-farm asset investment case.
- Approximately GBP 17 million as realised revenue or trust distribution: **rejected**. It remains a
  ten-year projection.
- Registration status/reference, issued or released units, allocated/sold/remaining balances, named
  buyer, executed sale, transaction price, realised BNG receipt and distribution linkage: **unresolved**.
  Source silence is not encoded as zero or `none`.

## 3. Exact canonical representation

| Record | Canonical location | Representation |
|---|---|---|
| F-10 | `F-10-L1.contracted_term` / `attributes` | Pricing and settlement dates, maturity, issue price, par redemption, obligation status, call/put terms, listing and identifiers |
| F-10 | `F-10-L1.intermediary` | HSBC Bank plc — Lead Manager |
| F-10 | `F-10-L2.attributes.bond_agents` | HSBC Bank USA roles and Citibank London global/paying/transfer roles |
| F-10 | `F-10-L3.contracted_term` | Variable-coupon formula, target-amount state and receipt/collection/shortfall/termination mechanics |
| F-10 | `F-10-L5.from_entity` / `intermediary` | HSBC Securities (USA) Inc. as Forward Flow Counterparty; HSBC Bank USA, N.A. as Administrative Agent; Payer remains `unknown` |
| F-121 | `F-121-L1.amount` | EUR 2m, `capital_raised`, period 2023, realised relationship |
| F-121 | Object `amounts` | EUR 40m `capital_target`; EUR 4.4m and EUR 2.965m separately typed `capital_committed`, with the latter explicitly a subset |
| F-121 | `F-121-L2.attributes.programme_activity` | Five first-call projects and seven second-call winners; committed/selected, not disbursed |
| F-121 | `lifecycle.capital_formation_basis` | EUR 6m and EUR 7.7m retained with exact source labels, periods and non-aggregation boundary; mix and 33-company reporting-period fact retained |
| F-121 | `investor_return` / `F-121-L1.payer.payer_benefit` | `no_financial_return`; tax/attestation treatment remains outside Investor Return |
| F-128 | `F-128-L1.intermediary` | NatureReturn specialist operating-partner role |
| F-128 | `F-128-L2.amount` / `quantity` / `attributes` | Circa GBP 6m `capital_deployed`, approximately 491-acre whole asset, modelled low-double-digit unlevered IRR |
| F-128 | `designated_allocation` | 365 acres; allocation monetary amount remains null; whole-asset amount/IRR attribution prohibited |
| F-128 | `F-128-L1.amount` | Approximately GBP 17m, `projected_revenue`, ten years |
| F-128 | `investor_return` / `unresolved` | Return form and BNG-receipt-to-distribution linkage remain unresolved; all material unit/sale/receipt gaps enumerated |

Every added fact carries an explicit basis in the relevant canonical field and/or an evidence pointer to the
approved research packet and its named primary source.

## 4. Storage or representation issues

1. Frozen V1 has no monetary `capital_secured` type. The EUR 6 million and EUR 7.7 million source-defined
   totals therefore remain in the governed lifecycle basis and unresolved register rather than being forced
   into `capital_raised`, `capital_committed` or `expected_financing`.
2. Frozen V1's controlled Quantity vocabulary has no programme-contributor-count or contributor-mix types.
   The 89%/10%/1% mix and 33-company count are retained with their time basis in canonical narrative fields;
   no schema or validator vocabulary was expanded for profile convenience.
3. Frozen V1 has no general Events architecture. The newer programme snapshots and prospective F-128 unit
   states remain period-labelled bases and explicit unresolved items, not an inferred event history.

No architectural failure was found. No schema, methodology, validator or Controlled Vocabulary file was changed.

## 5. Validation results

- Batch 1 standard migration gate: **PASS** — 9 Objects, 1 rejected/entity-only candidate, 31 Entities,
  31 Legs, 105 evidence pointers; **0 violations of implemented validation rules**.
- Batch 2 standard migration gate: **PASS** — 11 Objects, 2 rejected/entity-only candidates, 21 Entities,
  24 Legs, 70 evidence pointers; **0 violations of implemented validation rules**.
- Batch 3 adjudication-gate dataset: **PASS** — 8 Objects, 0 rejected/entity-only candidates, 18 Entities,
  27 Legs, 59 evidence pointers; **0 violations of implemented validation rules**.
- Governed P16 suite: **16/16 PASS**.
- Governed P17 suite: **11/11 PASS**.
- Targeted parsed regression comparison: **PASS**. All non-target Batch-1 Objects are unchanged. For F-10,
  F-121 and F-128, qualification vectors/verdicts, Leg functions, Nature Relationships, realisation and
  conditionality states, core Payer states, economic-support representation, return forms/attribution and
  lifecycle states are unchanged except the authorised F-121 payer-benefit evidence closure.
- F-10 boundary check: **PASS** — Payer remains `unknown`; Microsoft remains project-level only.
- F-121 amount/time check: **PASS** — EUR 2m, EUR 6m, EUR 7.7m, EUR 2.965m and EUR 4.4m retain distinct
  amount meanings, periods, states and aggregation boundaries.
- F-128 boundary check: **PASS** — whole-asset GBP 6m/491-acre/modelled-IRR facts remain separate from the
  365-acre allocation, projected GBP 17m and unresolved unit-holder return.
- Frozen model/manual, validator, validator tests, canonical Batch 2 and staged Batch 3 payload: **byte-unchanged**.
- Staged diff whitespace/error check: **PASS**.

The gate result is not evidence that judgement rules were followed; it means exactly that the datasets have
0 violations of implemented validation rules.

## 6. Final canonical commit

**Canonical data commit:** `3079b461a38d133770dfe0164ad3c936b1be30fb`

**Commit message:** `database: canonicalise golden record profile facts`

**Branch:** `implementation/golden-record-profile-facts-2026-08-31`

The commit contains only the canonical Batch-1 update and the approved research basis. Unrelated pre-existing
methodology, product, UI and repository-index working-tree changes are excluded.

This report is committed separately so that it can name the immutable canonical data commit. Its own durable
SHA is the report's containing commit and is recorded in the final Product HQ return.

## 7. Remote durability status

**Status:** LOCAL ONLY — NOT PUSHED

**Intended remote branch:** `origin/implementation/golden-record-profile-facts-2026-08-31`

**No-push reason:** Remote publication was rejected because the configured GitHub destination was not
explicitly verified and authorised for canonical data and research. Product authority permitted a push only
where current repository governance allowed it; that condition was not established. No remote branch was
created and no alternate publication route was attempted.
