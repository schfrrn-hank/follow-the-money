# F-114 human-adjudication outcome

**Status:** APPLIED — human-adjudication blocker closed; empirical qualification blocker open

**Date:** 2026-08-28

**Authority:** Product HQ decisions PH-F114-1 and PH-F114-2

**Evidence boundary:** existing Batch-1 evidence only; no new research

**Not authorised:** promotion, G3, Methodology change, frozen-schema change or validator change

## 1. Before → after

| Element | Before completed second read | After Product HQ adjudication |
|---|---|---|
| B1 / B2.1 | `unresolved` | `unresolved` |
| B2.2 | `unresolved` | `met` |
| B2.3 | `unresolved` | `met` |
| B2.4 | `unresolved` | `unresolved` |
| Lifecycle, purchase relationships | `prospective` | `prospective` |
| Qualification | `unresolved` | `unresolved` |
| Human-adjudication blocker | open | closed |
| Empirical qualification blocker | open | open |

The record remains held out. Promotion is not authorised.

## 2. Applied relationship observations and evidence pointers

The decision applies separately to the three reported prospective purchase relationships:

| Relationship | Quantity and clearing price | Applied state | Existing evidence pointer |
|---|---|---|---|
| F-114-L1, Petrobras → Systemica | 2,000,000 tCO2e at USD 55.33/tCO2e | `existence`; prospective; B2.2/B2.3 support | `database/staging/batch_01_fr1.yaml`, F-114-L1 |
| F-114-L2, Petrobras → brCarbon | 2,000,000 tCO2e at USD 55.76/tCO2e | `existence`; prospective; B2.2/B2.3 support | `database/staging/batch_01_fr1.yaml`, F-114-L2 |
| F-114-L3, Petrobras → re.green | 1,000,000 tCO2e at USD 73.82/tCO2e | `existence`; prospective; B2.2/B2.3 support | `database/staging/batch_01_fr1.yaml`, F-114-L3 |

All three rely on the already recovered Carbon Herald article, with its access route and limitation
recorded in `database/migrations/BATCH_01_SOURCE_ACCESS_MANIFEST.md`, F-114 section. No new source was
added. These are relationship observations while the Object remains unresolved; they do not create
three qualified Objects or canonical promoted Legs.

## 3. Payer and payment fields

For each of F-114-L1 through F-114-L3:

- `nature_relationship: existence`
- Payer: Petrobras, identified at the evidenced organisational level, prospective
- Payment Object: restoration carbon credits / carbon outcome
- Payment Driver: `unknown`
- Payer Benefit: `unknown`
- Binding Instrument: `unknown`
- lifecycle: `prospective`

“Petrobras identified” does not identify the exact legal entity that would ultimately be liable for
payment. Existing Batch-1 evidence does not establish that contracting entity, so it remains
`unresolved`.

## 4. Adjudication basis and limits

PH-F114-1 applies the prospective-relationship threshold: the named purchaser, named suppliers,
specified quantities, clearing prices and explicitly described planned purchase relationships are
sufficient for B2.2. It does not collapse that threshold into the stricter `contracted` lifecycle
threshold.

PH-F114-2 applies P-13 independently at relationship level: unresolved Object qualification does not
make the Nature Object or named prospective purchaser unknown.

The decision does not establish or permit inference of an executed contract, enforceability, realised
payment, exact Petrobras contracting entity, Payment Driver, Payer Benefit, Binding Instrument, B2.4
or qualification.

## 5. Remaining empirical blockers

F-114 remains empirically unresolved on:

1. B1/B2.1: no eligible Vehicle and no complete P-15 Mechanism rule system is established.
2. B2.4: no qualifying receiving/organising/intermediation side is established.
3. The executed and material terms of any purchase or finance agreement, including exact legal
   counterparties, remain unestablished.

The human-adjudication blocker is closed. The empirical qualification blocker remains open; F-114
stays held out and is not promoted.
