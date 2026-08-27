# Batch 1 — FR-1 / SR-1 reconciliation

```
STATUS: RECONCILIATION RECORD — non-canonical. No record promoted. No batch authorised.
```

**Role:** Database & Schema, reconciliation session (not FR-1, not SR-1, not BR).
**Date:** 2026-08-27
**Branch:** `migration/batch-01-reconciliation`, cut from the approved pre-start gate `6cd8592`.
**Authority:** P-10; `V1_MIGRATION_QA_PROTOCOL.md` v1.1 §1 (reconciliation), §3 (the fourteen areas), §6 (escalation), §11 (Research Economics); Product HQ assignment of 2026-08-27, Decisions A–E.

**Companion artefacts:** `batch_01_reconciliation_register.yaml` (the material disagreement register, Task 2) and `BATCH_01_ADJUDICATION_PACKET.md` (the packet for the Human Adjudicator, Task 5), both in this commit.

**Inputs, both read in full:**

| Read | Branch | Commit | Artefacts |
|---|---|---|---|
| FR-1 | `migration/batch-01-fr1` | `212c80d` | `database/staging/batch_01_fr1.yaml`, `database/migrations/BATCH_01_FR1_LOG.md` |
| SR-1 | `migration/batch-01-sr1` | `9d8ea51` | `database/staging/batch_01_sr1.yaml` |

All three commits were verified against the values Product HQ supplied before any comparison began.
The information barrier between FR and SR has served its purpose for these two reads (Decision A) and
both encodings are therefore held together in this session. **BR remains outside this session and is
not begun** — see §5.

**What this document is not.** It is not verification, not an audit and not human review. Under QA §1
FR/SR agreement is permission to proceed to G3 and nothing more, and this session has treated
agreement as a fact to be explained rather than as evidence of correctness (§2.2 below is the
consequence). No Product or Methodology question is resolved here.

---

## 0. Summary

- Both staging files pass G1 independently: **0 violations of implemented validation rules** on each.
- Both readers produced **9 Objects and 1 rejected candidate** from the ten records, with identical
  legacy lineage. Object count agrees exactly.
- **Verdicts agree on 6 of 10 records** (`F-03`, `F-10`, `F-108`, `F-118`, `F-128`, `F-134`) and
  **disagree on 3** (`F-37`, `F-73`, `F-121`). `F-114` reaches the same verdict from a **different B2
  state vector**.
- Verdict agreement is a poor summary of this batch. On `F-10` both readers say *qualifies* and
  qualify the Object on **different relationships, in different directions, with different Payers**.
- **Six grouped material disagreements** are referred to the Human Adjudicator (`BATCH_01_ADJUDICATION_PACKET.md`).
  Two further material disagreements are **deferred behind existing Methodology parks** rather than
  sent to a human now.
- The **CM-09 / R11 inconsistency is located inside the frozen documentation**, not in the gate. §4.
- **The mandatory blind re-encode of `F-118` cannot be run blind.** The frozen Minimum V1 Model states
  its disposition and its Leg count outright. Per Decision C this session **stops before BR and
  escalates**. §5.

---

## 1. Method

Comparison ran field-by-field across the fourteen mandatory G2 judgement areas of QA §3, on all ten
records, from the parsed YAML rather than from either reader's prose summary. Legs were matched by
economic identity — function, from-endpoint, to-endpoint — and **not by `leg_id`**, because the two
readers number legs differently and the same identifier denotes different relationships in the two
files. `F-03-L3` is the capital-deployment leg in FR-1 and the revenue-in leg in SR-1; comparing by id
would have reported a false agreement on `b2_2` support.

Each difference was then traced to the earliest substantive divergence rather than recorded where it
surfaced. Most of this batch's visible disagreements resolve to a small number of upstream
judgements; §3 states them.

---

## 2. Task 1 — systematic comparison, all ten records

### 2.1 Per-record reconciliation status

| Record | FR-1 verdict | SR-1 verdict | Status | Earliest substantive divergence |
|---|---|---|---|---|
| `F-03` | unresolved | unresolved | **reconciled** (+1 item to adjudicate) | B2 states identical; the recorded facility size differs |
| `F-10` | qualifies | qualifies | **adjudicate** | which relationship carries the Nature Relationship |
| `F-37` | unresolved | qualifies | **adjudicate** | whether the manager entity is the Object's entity |
| `F-73` | qualifies | unresolved | **adjudicate** | whether a distinct financing structure exists at all (B2.1) |
| `F-108` | unresolved | unresolved | **adjudicate** | at which level the £25m WYPF capital sits |
| `F-114` | unresolved | unresolved | **parked — adjudication deferred** | whether an auction award evidences a payment (B2.2) |
| `F-118` | rejected | rejected | **agreed on disposition; BR blocked** | — |
| `F-121` | qualifies | unresolved | **adjudicate** | whether the mécénat contribution is a payment or capital |
| `F-128` | qualifies | qualifies | **adjudicate** (narrow) | whether an identified Nature Payer is recorded |
| `F-134` | unresolved | unresolved | **parked — adjudication deferred** | whether an unevidenced borrower revenue relationship exists |

### 2.2 Agreement that does not mean what it looks like

Three of the six verdict agreements conceal materially different underlying reasoning, and one of the
three verdict disagreements resolves to a single narrow upstream judgement. Both directions were
required to be traced under Task 1, and both occur.

**`F-10` — same verdict, opposite economics.** Both readers derive *qualifies*. They qualify the
Object on different relationships:

| | FR-1 | SR-1 |
|---|---|---|
| B2.3 support | the USD 36m disbursement to Mombak **and** the CRU receipt from HSBC | the CRU-linked **variable coupon paid to investors** |
| IBRD → Mombak | `procurement_payment_in_substance`, Payer `class_identified`, `payment_object: carbon_outcome` | `downstream_movement_of_identified_nature_payment`, Payer `not_applicable` |
| CRU receipt into IBRD | an evidenced `revenue_in` Leg, `existence`, `revenue_source: carbon_payment` | **no such Leg exists** |
| variable-coupon attribution | `attributable_to_specific_engine` / `instrument_mechanics` | `unresolved` / `not_established` |
| derived `qualifying_payment_state` | `contracted` | `unresolved` |

Money flows outward to a Nature outcome in FR-1's encoding and inward to investors in SR-1's. The
verdict is the same and almost nothing else is. Recording this batch as "9 of 10 areas agreed on
`F-10`" would be false.

**`F-03` — same verdict, different support set.** Both record `met / met / unresolved / unresolved`
and both cite `[F-03-L1, F-03-L3]` for B2.2 — but under each reader's own numbering those are
different Legs (capital-in plus deployment for FR-1; capital-in plus revenue-in for SR-1). Both
subsets are present and evidenced in **both** encodings, so this is `reconciled`, not material. It is
recorded because the identifier collision would otherwise be read as exact agreement.

**`F-121` — different verdict, one upstream cause.** The whole verdict split rests on one judgement:
whether corporate *mécénat* into the fund is a `revenue_in` payment whose object is Nature
(FR-1: `existence`) or `capital_in` (SR-1: `unclear`). Everything downstream — B2.3, B2.4, the Payer,
the R11 gate interaction — follows from that single choice.

### 2.3 Disagreement by G2 judgement area

Denominator throughout: the ten Batch-1 records. No corpus-level or prevalence claim is made or
implied (QA §7).

| # | G2 area | Records with a difference | Material | Class |
|---|---|---|---|---|
| 1 | B2 condition state / basis | `F-37`, `F-73`, `F-114`, `F-121` (state); `F-03`, `F-10`, `F-128` (basis only) | 4 | material ×4, non-material ×3 |
| 2 | `nature_relationship` per Leg | `F-10`, `F-114`, `F-121`, `F-73` | 4 | material |
| 3 | `independent_evidence_basis` | `F-10`, `F-114`, `F-121` | 3 | material (follows area 2) |
| 4 | `support_type` / `revenue_source` | `F-10`, `F-114`, `F-134` | 3 | material |
| 5 | `attribution.state` / `link_basis` | `F-10`, `F-37`, `F-121` | 3 | material |
| 6 | Payer identity / state / object / driver / benefit | `F-10`, `F-37`, `F-73`, `F-121`, `F-128` | 5 | material — **systematic**, see §3.3 |
| 7 | `allocation_boundary` | none | 0 | agreed (`F-128`: `not_identifiable` / `parent_vehicle` in both) |
| 8 | `return_expectation` where not `unresolved` | `F-10` | 1 | material |
| 9 | evidence `linkage` / `confidence` | `F-03`, `F-108`, `F-128`, `F-134` | 4 | **routed to G3**, see §3.5 |
| 10 | `deployment_class` | `F-10` | 1 | material (follows area 2) |
| 11 | negative findings | none | 0 | agreed (`F-118`: both carry a verification protocol) |
| 12 | `rejected_candidates` disposition | none | 0 | agreed (`F-118`: `rejected_no_entity_retained`, B1, both) |
| 13 | cross-level relationships under D4 | `F-10`, `F-108` | 0 | non-material: FR-1 records observations, **neither reader created a D4 Leg** |
| 14 | `object_boundary` | `F-37`, `F-73`, `F-134` | 3 | material — **systematic**, see §3.1 |

Two areas of the fourteen — 7 and 11 — reached exact agreement including the reasoning, and area 12
agreed on the disposition. Areas 2, 3, 5, 6, 10 and 14 carry material disagreement.

### 2.4 Classification of every difference found

**Exact agreement (value and basis):** object count and lineage on all ten records; `F-128`'s P-07
allocation boundary (`not_identifiable`, `parent_vehicle`, prohibition declared) including its
reasoning; `F-118`'s rejection rule, disposition and negative-finding protocol; `F-114`'s
`object_class: unresolved`; `F-134`'s B2.3 `unresolved` **and the reason for it** — both readers
independently failed to recover the sustainability-linked / MSA.km² mechanism and both refused to
complete the claim; `F-108`'s B2.2 failure for want of a named beneficiary contract; `F-03`'s B2
vector; concessionality of the BNDES financing on `F-114`.

**Non-material, reconciled:** leg-identifier collisions (§2.2); `object_uid` conventions
(`NF-F003-REC` vs `F-03#rec`); entity-key conventions (`EN-EIB` vs `EN-EIB-NCFF`); `aggregation_boundary`
placement on `F-37`'s offtake legs (`at_entry` vs `at_delivery` — see the mechanical note below);
representation of `F-128`'s covenant as a `contractual_term` Leg (FR-1) versus inside the allocation
basis (SR-1); `F-03`'s Dutch Postcode Lottery support as a Leg with `payer_state: unknown` (FR-1)
versus a named unresolved item (SR-1); FR-1's `cross_level_observations` on `F-10` and `F-108`, which
SR-1 does not record but does not contradict.

**Source-access-driven (Decision D):** see §3.4. Recorded as research-environment differences, not as
barrier breaches.

**Mechanical / schema / gate:** the `leg_id` collision; the `object_uid` and entity-key conventions;
`aggregation_boundary` on `F-37` — the frozen model's F11 worked chain puts a purchaser paying for an
outcome at `at_entry`, which is FR-1's placement, and SR-1 uses `at_delivery` on the same
relationships; this is a consistency item for G3, not an adjudication item, but it must be settled
before any figure from this batch is aggregated (F11 forbids summing across boundaries). SR-1's
`F-108` carries `parked: true` in its Research Economics block and no `parked` flag on the record
itself; FR-1 flags `F-114` and `F-134` as parked on the records. To be reconciled at G3.

**Unresolved evidence difference:** `F-03`'s facility size (§3.6); `F-108`'s £25m (§3.2); `F-134`'s
borrower revenue (§3.2); `F-114`'s two undrafted revenue Legs, which SR-1 declares as an
incompleteness in its own pass rather than an omission — this is a gap in SR-1's read, not a
disagreement, and it means `F-114` has not received a complete second read.

---

## 3. Task 3 — the named divergence candidates, and what was found beyond them

Product HQ named eight. All eight were inspected. Two of them turned out not to be FR/SR
disagreements at all, and two disagreements Product HQ did not name are larger than several that were.

### 3.1 `F-37` — leg granularity, CM-21 against D5 — **and the real divergence, which is elsewhere**

On the named question the readers **agree**. Both represent the twenty-odd named LPs as a single
class-identified `capital_in` Leg of USD 1.24bn rather than as one Leg per investor. Only FR-1 raises
the CM-21/D5 tension as a Coding Manual gap; SR-1 codes the same way without flagging it. Under QA §6
a Coding Manual gap goes to **Database & Schema**, is recorded and is **not patched in flight** — it
is recorded at §6.1 below and does not reach the adjudicator.

The verdict split on `F-37` has a different cause, and it is the most consequential single divergence
in the batch. FR-1 sets `vehicle_entity: null` for the Latin American Reforestation Strategy: no
source names a legal entity for the strategy itself, and both recovered sources attribute the
Microsoft and Meta offtakes to *the manager*, "BTG Pactual TIG". FR-1 therefore records B2.4
`unresolved`, reasoning that coding `met` would infer the contracting party from proximity in a press
release (CM-21, CM-75). SR-1 sets `vehicle_entity: EN-BTG-TIG` and reads "BTG Pactual TIG (the fund
itself)" as the Object's own entity, making B2.4 `met` on the same two sentences.

Everything else about `F-37` agrees: both readers reach B2.1, B2.2 and B2.3 `met` on the same
evidence, both record the same two offtakes, the same `carbon_payment` revenue source, the same
USD 1.24bn close. One judgement — *is the manager the Object's entity?* — moves the record between
`unresolved` and `qualifies`. It recurs on `F-134` (SR-1 routes both Legs to `EN-SIENNA-IM`; FR-1
leaves the endpoint unknown) and on `F-73` (FR-1 records that R12 does not exercise because
`vehicle_entity` is null, and assesses B2.4 on the organising limb instead).

→ **DECISION 1.**

### 3.2 `F-108` and `F-134` — unevidenced legacy rationale (Decision E)

**`F-134`.** Both readers reach the same place on the hard question and both comply with Decision E
without having been told to: neither could confirm the sustainability-linked interest-rate mechanism
tied to an MSA.km² biodiversity proxy that is the legacy record's central structural claim and the
manager's own framing, and both refuse to complete it. SR-1 additionally fetched the manager's own
announcement page and records that it does **not** contain the mechanism. Both leave B2.3 `unresolved`.
This is the batch's clearest case of two independent reads preserving an evidence gap.

They diverge on one thing. FR-1 records **no `economic_support` at all**, because no borrower, loan,
amount or deployment is evidenced. SR-1 records `earned_revenue_or_payment` / `credit_service` on an
inferred borrower Leg, rated by SR-1 itself as `record_level_only` / `analyst_interpretation` /
`low`. SR-1's coding follows the frozen model's own worked statement at Part 4.1 — a credit fund's
revenue source *is* `credit_service` — while FR-1's follows the rule that a relationship must be
evidenced before its object is classified. Decision E bears on this directly. The record is parked by
FR-1 pending the CM-28a Methodology question, so this session **defers the adjudication** rather than
spending a human decision on a record that cannot proceed either way. §6.2.

**`F-108`.** Both readers reach `met / unresolved / unresolved / unresolved` and both give the same
reason: no named, dated beneficiary-payment contract exists in any recovered source. Beneath that
identical verdict the readers disagree about whether the Object has **any** Legs at all. FR-1 records
**zero Legs**, on the ground that the evidenced capital is at the wrong level — West Yorkshire Pension
Fund's own release of 9 September 2024 describes WYPF as "a significant minority shareholder" *in
Rebalance Earth*, which is equity in the operating company and outside the Object population under
CM-01 and P-05. SR-1 records **three Legs**, including a £25m `capital_in` to the fund taken from the
operator's own site ("cornerstone portfolio seeded with £25m"), plus a beneficiary `revenue_in` Leg
for a revenue model it simultaneously states is not evidenced by any named contract.

The difference decides whether the corpus will show a £25m commitment to this fund. Decision E names
`F-108` explicitly. → **DECISION 5.**

### 3.3 The Payer divergence — not on Product HQ's list, and the largest in the batch

"Who pays" is a headline product claim (QA §3 area 6) and the two readers do not agree about it
anywhere.

| | FR-1 | SR-1 |
|---|---|---|
| Legs eligible for a Payer block (`existence` / `terms` / `unclear`) | 23 | 16 |
| of those, carrying a Payer block | **23 (100%)** | **4 (25%)** |
| Legs recording an `identified` or `class_identified` Nature Payer | **6** | **0** |

Across ten records SR-1 identifies **no Nature Payer at all**. FR-1 identifies six: the Gabonese
Republic on `F-73`; Microsoft and Meta on `F-37`; BNG-liable developers on `F-128`; French corporate
*mécènes* on `F-121`; a class of CRU purchasers on `F-10`. On `F-37` and `F-128` the two readers hold
the **same Leg, from the same sources**, and disagree only about whether a Payer is recorded on it.

This is one methodological divergence, not five record-level ones. CM-71 — *silence is `unknown`* —
points toward FR-1's practice of recording a Payer block with an honest state rather than omitting
it; but the gate enforces only that a Payer block is **absent** on `none` relationships and
`not_applicable` on `terms`, never that one is **present** where permitted, so SR-1's file passes G1
with twelve eligible Legs carrying no Payer block. That enforcement gap is recorded at §6.1.
→ **DECISION 3.**

### 3.4 `F-114` — the financing rate, and what it actually shows (Decision D)

The anticipated FR/SR disagreement **does not exist**. Both readers recovered the same single source
(Carbon Herald), both read "around 2% annual interest, with terms of up to 25 years and grace periods
of approximately five years", both coded `return_expectation: concessional` on the stated terms rather
than on the lender's identity (CM-39), and both flagged the divergence from the legacy record's ~1%.

The conflict is between the two 2026 reads and **the frozen Coding Manual**, which at CM-39 carries
`F-114`'s pilot encoding as its single worked example of evidenced concessionality — "~1% p.a.,
25 years, 5-year grace". Two independent reads of the live source both produce ~2%. Per the repository
constraints this is **flagged, not repaired**: the frozen manual is not modified here. §6.3.

The real `F-114` disagreement is upstream. FR-1 holds B2.2 `unresolved` — the source names winners,
clearing prices and volumes but states that "Contracts will run for 25 years" in the future tense and
describes the BNDES terms as something winning projects "may access"; recording `met` would convert an
award into a contract. SR-1 holds B2.2 `met`, and B2.3 `met` with the Petrobras offtake as an
`existence` relationship and `carbon_payment` revenue.

Two facts bear on this and are recorded rather than weighed. First, SR-1's B2.2 basis states the
outcome was "independently confirmed via the program's own primary source and corroborated by an
independent trade-press report", while **SR-1's own source-access log for the same record** shows only
carbonherald.com recovered and the Petrobras primary source returning HTTP 404. Second, SR-1 declares
that two of the three revenue Legs on this record were "not fully drafted in this SR-1 pass". Both
readers reach B2.1 `unresolved` and the record is parked by FR-1 on a Methodology question that may
moot the B2.2 dispute entirely, so adjudication is **deferred**. §6.2.

### 3.5 `F-03` — conflicting EIB-published facility-size figures

Both readers found the conflict independently and from different EIB artefacts. FR-1 has EUR 6 million
(EIB press release 2017-102) against EUR 2,000,000 (EIB project database FP20150607) and records
**`value: null`** under CM-81, listing the reconciliation as a named unresolved item. SR-1 has EUR 6
million (EIB story page) against EUR 2m within a ~EUR 14m total project cost (EIB pipeline page) and
records **6,000,000** with a note that the tension is unresolved.

The B2 assessment is unaffected. What differs is whether the product can display a size for this
facility. → **DECISION 6**, grouped with `F-121`, where the same question arises in a different form:
FR-1 records EUR 2,000,000 collected in 2023 (realised); SR-1 records EUR 40,000,000 (the ten-year
target) as a `contracted` `capital_in` amount.

### 3.6 Evidence linkage and confidence — routed to G3, not to the adjudicator

Batch 1, ten records, stated denominator:

| | FR-1 | SR-1 | pilot (for reference only) |
|---|---|---|---|
| evidence pointers | 97 | 27 | 176 |
| `explicit` linkage | 95 (98%) | 22 (81%) | 16% |
| `high` confidence | 44 (45%) | 11 (41%) | 5% |

FR-1 raised its own distribution as the thing SR-1 should attack. SR-1 did not attack it; it produced
a much smaller pointer set at a similar profile. On the individual pointers where the readers hold the
same relationship they do differ — `F-128`'s qualifying revenue Leg is `explicit` / `explicit_fact` /
`high` for FR-1 and `record_level_only` / `analyst_interpretation` / `medium` for SR-1 — but QA §4
assigns the linkage-and-confidence **distribution** check to G3 and §5 makes an unusually confident
batch a batch-level investigation, not a per-pointer dispute. It is therefore recorded here and
carried into G3 rather than sent to the adjudicator, which keeps a scarce human decision for the
questions only a human can settle.

Both readers' methods bear on the number and both declared them: FR-1 records that it reached web
sources through a fetch tool returning an extraction rather than the raw document, so `explicit`
linkage rests on that extraction wherever a basis carries no verbatim quotation; SR-1 records that it
did not attempt 12 of the 29 manifest source lines, for time-budget reasons.

### 3.7 Source-access and research-environment differences (Decision D)

None of the following is treated as an information-barrier breach. All are recorded as
source-access/research-environment differences, and the two where they plausibly explain a coding
disagreement are marked.

| Finding | Effect |
|---|---|
| FR-1 pursued all 29 manifest source lines; SR-1 recovered 18 and left **12 not attempted** on a time budget | **Material to comparability.** On `F-108`, `F-134` and `F-73` FR-1 read artefacts SR-1 never opened |
| FR-1 recovered the West Yorkshire Pension Fund release (not in the manifest); SR-1 did not | **Plausibly explains DECISION 5.** The "minority shareholder" wording is the whole of FR-1's reason for placing the £25m outside the Object |
| FR-1 recovered the Impact Investor article on `F-108`; SR-1 recorded it unrecoverable from the citation as given | Explains part of the `F-108` divergence |
| FR-1 recovered the DFC press release on `F-73`; SR-1 recovered TNC and DFC but not the Bank of America release | Contributes to the `F-73` object-identity divergence |
| `web.archive.org` was unreachable from the FR-1 environment | The manifest's standing fallback could not be exercised once by FR-1; whether SR-1's environment could reach it is not recorded |
| **The intended §4 handover did not happen.** FR-1's log §9 directs that §4 alone — access positions only — be extracted and issued to SR-1. SR-1's barrier confirmation states it opened no section of that log, including §4 | The two readers were **not on the same access basis**, contrary to the manifest's own rule 1. The deviation runs in the conservative direction: SR-1 was more isolated than the protocol intended, not less. It is a protocol-execution finding for Product HQ, not a breach under QA §8.6 |

**No retroactive source sharing has been performed.** Neither reader's recovered evidence or
conclusions have been transferred to the other (Decision D).

---

## 4. CM-09 / R11 — assessment and recommendation (Decision B)

### 4.1 What the inconsistency is

Four frozen statements bear on whether a **contractual term** can carry B2.3.

| Where | Text | Effect |
|---|---|---|
| `MINIMUM_V1_MODEL_v1.0.md`, R11, operative clause | "`b2_3` met requires a support whose Nature Relationship is `existence`, **or** a designated allocation" | admits **two** support forms |
| `MINIMUM_V1_MODEL_v1.0.md`, R11, rider in the same table row | "An `existence`/revenue Leg is *not* required where qualification validly arises through allocation **or contractual term**" | promises a **third** |
| `V1_CODING_MANUAL_v1.0.md`, CM-09 | "B2.3 does **not** require an existence/revenue Leg where qualification validly arises through a designated allocation **or a contractual term**" | promises the third |
| `V1_CODING_MANUAL_v1.0.md`, CM-28 | "Where a Leg is not the appropriate representation — a designated allocation, **a contractual term** — the support is referenced directly" | promises the third |

`v1_migration_gate.py` implements the operative clause exactly:

```python
ok = any(kind == "allocation" or item.get("nature_relationship") == "existence"
         for kind, item in items)
```

A `contractual_term` Leg carries `nature_relationship: terms` (C4/R3: a `terms` relationship has
`payer_state: not_applicable` and no Payer by construction), so it can never satisfy `existence`. The
third path is promised three times in the frozen documents and defined nowhere.

### 4.2 Exactly how it affects FR-1 and SR-1 coding

**It binds SR-1 and not FR-1, and the reason is upstream of the rule.** The two readers chose
different Leg representations of the same evidenced facts, and only one representation meets R11.

- **`F-73`.** FR-1 represents the annual conservation payment as a `revenue_in` Leg (`F-73-L3`,
  Gabon → the independent Conservation Fund, USD 5m/year, `nature_relationship: existence` with an
  `independent_evidence_basis`) **and separately** as a `contractual_term` Leg for the marine
  covenants (`F-73-L5`, `terms`). It cites the `existence` Leg for B2.3. R11 is satisfied and never
  bites. SR-1 represents the covenants **only** as a `contractual_term` Leg with `terms`, hits R11,
  records that CM-09's prose would allow the path while the enforced gate does not, defers to the
  gate and leaves B2.3 `unresolved`.
- **`F-121`.** The same shape. FR-1 codes the *mécénat* contribution as `revenue_in` / `existence`
  and cites it; R11 is satisfied. SR-1 codes it as `capital_in` / `unclear`, leaving the ORE
  contractual term as the only Nature-linked Leg; R11 blocks; B2.3 `unresolved`.

**The consequence for the adjudication is that resolving CM-09/R11 does not by itself resolve either
record.** On `F-121` the deciding question is whether the *mécénat* is a payment or capital
(DECISION 2); R11 only matters if the answer is capital. On `F-73` the deciding question is whether a
distinct financing structure exists at all (DECISION 4); R11 sits two steps downstream and is moot
while B2.1 is unresolved. Both affected judgements are isolated in the register and neither has been
resolved by convenience.

SR-1's handling was correct under QA §6 rule 1: it deferred to the enforced gate, recorded the tension
under CM-97 and did not resolve it in flight.

### 4.3 Recommendation to Product HQ

**Option 2, with one precision: R11-as-implemented is a faithful implementation of R11-as-written.**

The gate reproduces the operative clause of R11 verbatim, including its `or a designated allocation`
limb. It is not a coding defect and it is not a divergence from the frozen model. The inconsistency
sits **inside the frozen documentation**, between R11's own operative clause and R11's own rider, and
between that clause and CM-09 and CM-28 — three statements that assert a qualification path which no
frozen rule defines, for which no support form exists in the schema, and which the gate could not
implement from the text as written even if instructed to.

This session makes no recommendation as to how a patch should resolve it. Two directions exist and
they are Product HQ's to choose: **open the path** (add a contractual-term limb to R11 and to the
gate, which requires deciding what evidentiary standard a `terms` Leg must meet to carry
qualification, given that R13's circularity guard attaches to `existence` relationships only and would
not cover it); or **close the promise** (delete the rider from R11, CM-09 and CM-28, which makes
`existence` and allocation the only paths and requires no code change). Both are versioned changes to
frozen v1.0 under change control, and neither is made here.

**`F-73` and `F-121` may remain unresolved pending that decision**, as Decision B permits. Neither is
promoted.

---

## 5. Blind reproduction and BR — assessment (Decision C)

### 5.1 The BR blindness condition on `F-118` is not satisfiable

`MINIMUM_V1_MODEL_v1.0.md` is a **mandatory input for BR** under QA §9. Part 13 of that document
states:

> "`F-118` has zero Legs, deliberately."
> "`rejected_candidates` now carries two dispositions: `rejected_no_entity_retained` (`F-118`) and
> `entity_retained_leaves_object_population` …"

That is the complete material outcome of encoding `F-118`: it is a rejected candidate, its disposition
is `rejected_no_entity_retained`, and it has no Legs. A blind re-encoder is handed the answer by a
document it is required to read before it opens a source. There is nothing left for the blind
re-encode to reproduce independently, and a BR run under these conditions would measure nothing while
producing an artefact that looks like it measured something.

Both readers reached exactly that disposition and exactly zero Legs. Their agreement therefore carries
**no evidential weight** as to reproducibility.

**Per Decision C this session STOPS before BR and escalates this specific conflict.** BR has not been
started. `F-118` is not promoted. QA §5's 1-in-10 blind re-encode requirement for Batch 1 is
**unmet and cannot be met on this record**; if Product HQ wants a blind re-encode for Batch 1, the
sampled record has to be one the frozen documents do not disclose — on the analysis below, that means
`F-03`, `F-73` or `F-134`, the three records never encoded in the pilot. Selecting a replacement is a
Product HQ decision and is not made here.

### 5.2 Contamination of the reproduction test, per record

The migration plan's Phase-2 reproduction test asks whether a fresh reader working only from the
frozen documents can reproduce a pilot encoding. That test is graded here against what the frozen
documents actually disclose. FR-1 declared this exposure in its own log §2 and identified the same
seven records; this session reconstructed the finding independently from the documents and confirms it.

| Record | What the frozen documents disclose | Reproduction test |
|---|---|---|
| `F-118` | disposition and Leg count outright | **void** — see §5.1 |
| `F-121` | `payment_object: biodiversity_outcome`; `payer_benefit: unknown` with its reasoning; `deployment_class: downstream_movement_of_identified_nature_payment` on `F-121-L2` with `upstream_payer_leg: F-121-L1`; the at_entry/at_delivery split; the Leg numbering | **contaminated.** FR-1's encoding matches the disclosed pattern element for element. Its agreement with the pilot is not independent evidence, and the FR/SR divergence here cannot be read as evidence about the manual's usability |
| `F-37` | the full investor-return encoding, including its wording: "both evidenced revenue relationships accrue to the fund entity … establishes the **set** of contributing sources"; `link_basis: instrument_mechanics` | **contaminated.** SR-1's attribution basis reproduces that reasoning closely; FR-1 departs from it (`unresolved`). The attribution half of the `F-37` disagreement is partly an artefact of the documentation, not only of the evidence |
| `F-128` | `not_identifiable` allocation boundary; the merge into a single trust Object; the statutory-duty class; `F-128-L4` deployment class | **contaminated.** Both readers reproduce `not_identifiable` / `parent_vehicle`. SR-1 says so explicitly on its own record and declines to treat it as self-corroborating |
| `F-108` | "fails at B2.2 — no contract, counterparty or term"; the `class_identified` → `unknown` correction; the attribution downgrade | **contaminated.** The batch's headline `F-108` finding is stated in a mandatory input. Both readers reproduced it |
| `F-114` | `object_class: unresolved`; "three named winners are three Legs each with its own clearing price"; "~1% p.a., 25 years, 5-year grace"; the CM-02/CM-69 Methodology routing | **contaminated on structure, and contradicted on substance.** FR-1 reproduces the disclosed structure exactly; both readers contradict the disclosed rate (§3.4) |
| `F-10` | the F11 at_entry/at_delivery chain with Leg numbering; two Payer phases both `payer_state: unknown`; fixed coupon `supported_by_general_vehicle_economics`, variable coupon `unresolved`; `F-10-L4` under `ordinary_return_seeking_deployment` | **contaminated, and departed from.** FR-1 diverges from the disclosed pilot on two §3 areas — deployment class (`procurement_payment_in_substance`) and variable-coupon attribution (`attributable_to_specific_engine`). SR-1 matches the disclosed `unresolved` |
| `F-03`, `F-73`, `F-134` | nothing | **clean.** These three were never encoded in the pilot and are not worked cases in the frozen documents |

**Neither read is voided.** Per Decision C, both remain valid independent evidence reads: both readers
complied with the barrier by not opening the pilot staging, and the exposure came through documents
they were *required* to read. What is limited is the **blind-reproduction claim**, on the seven
records above.

One consequence deserves stating plainly, because it cuts against the natural reading of this batch:
**agreement between FR-1 and SR-1 on `F-108`, `F-128` and `F-118` is the expected result of shared
disclosure, not evidence of a reproducible method.** QA §5 already says an agreement rate near 100% is
investigated rather than celebrated. Here the mechanism is identified.

A second consequence is a question this session cannot answer and does not: the frozen model's
worked-case tables report pilot encodings. FR-1 departed from two of them on `F-10` after reading the
sources. Whether those tables are **normative** for new encodings or merely **descriptive** of the
pilot is undecided in the frozen documents, and it changes how `F-10` and `F-114` are read. Routed to
Product HQ / Methodology at §6.3.

---

## 6. Escalations and gaps recorded, not resolved (QA §6)

### 6.1 Coding Manual gaps → Database & Schema, recorded under CM-97, not patched

1. **CM-21 against D5 on endpoint granularity** (raised by FR-1 on `F-37`). Where a single aggregate
   close names many participants without individual amounts, CM-21 argues for one Leg per named
   counterparty and D5 argues for one aggregate Leg. Both readers coded the aggregate. The gap affects
   Leg count only and touches no §3 area. Recorded; not patched.
2. **The gate does not enforce Payer-block presence** where CM-71 implies it. R3 enforces absence on
   `none` and `not_applicable` on `terms`, and nothing enforces that an eligible Leg carries a block
   at all. Twelve Legs in a G1-clean file carry none. This is the enforcement gap through which §3.3's
   divergence passed unflagged. Recorded; not patched. Related to FU-01 in `MIGRATION_FOLLOW_UPS.md`.

### 6.2 Methodological decisions → Methodology; records parked, adjudication deferred

3. **`F-114` — is ProFloresta+ a Mechanism, are the winning suppliers the Objects, or is there no
   Object?** Raised by FR-1; independently reached by SR-1 in its B2.1 basis without being formally
   escalated. Already carried in the frozen manual's index against CM-02/CM-69. The record is parked
   and coded `unresolved` by both readers on B2.1. The B2.2/B2.3 disagreement (§3.4) is **real and
   material but deferred**: the Methodology decision may moot it, and spending a human adjudication on
   a record that cannot proceed either way is exactly what QA §1's standing instruction forbids.
4. **`F-134` — does a dedicated Nature mandate constitute a B7 allocation where the evidence does not
   establish what is financed?** Raised by FR-1; carried in the frozen manual against CM-28a. Record
   parked. The `economic_support` disagreement (§3.2) is **deferred** on the same reasoning, and
   Decision E appears to bear on it directly.

### 6.3 To Product HQ

5. **CM-09 / R11.** §4. Recommendation: option 2, with the precision that the gate faithfully
   implements the operative clause.
6. **The frozen Coding Manual's `F-114` concessionality example (~1% p.a.) is contradicted by both
   independent 2026 reads of the live source (~2%).** Flagged, not repaired. CM-39's worked example is
   the frozen manual's only evidenced `concessional`.
7. **`F-118`'s blind re-encode cannot be run blind.** §5.1. BR stopped before starting.
8. **Are the frozen model's worked-case tables normative or descriptive?** §5.2.
9. **The FR-1 log §4 handover to SR-1 did not occur**, so the two readers were not on the same access
   basis. §3.7. Protocol-execution finding.

Nothing in §6 has been resolved in flight, and no frozen, canonical or legacy file has been modified.

---

## 7. Task 4 — Research Economics, reconciliation portion (QA §11)

Recorded separately from FR time, SR time, source recovery, G1 correction, adjudication, BR and G3, as
required. **No monetary rate is recorded or implied.**

| Measure | Observed |
|---|---|
| **Reconciliation elapsed, this session** | 06:14Z–06:27Z, **~13 minutes** |
| — orientation, repository state, verification of the three supplied commits | ~2 min |
| — mechanical comparison across the fourteen §3 areas, all ten records | ~4 min |
| — close reading of the eight named candidates plus the two found beyond them | ~4 min |
| — CM-09/R11 assessment and BR/contamination assessment against the frozen documents | ~3 min |
| G1 re-run on both staging files | 0 min correction; both exit 0 |
| **Source recovery during reconciliation** | **0 minutes.** No source was opened. Reconciliation compares two completed reads; opening sources here would make this session a third reader |
| G1 correction time | 0 |
| Adjudication events | **0** — prepared, not executed |
| Human-adjudication time | 0 |
| BR time | **0 — not started** (§5.1) |
| G3 time | 0 — not started |

**Disagreement counts, Batch 1, ten-record denominator:**

| Measure | Count |
|---|---|
| Records with at least one difference in a §3 area | 9 of 10 |
| Records with at least one **material** disagreement | 8 of 10 |
| Records reaching exact verdict agreement | 6 of 10 |
| Verdict disagreements | 3 (`F-37`, `F-73`, `F-121`) |
| Same verdict, different B2 state vector | 1 (`F-114`) |
| Same verdict, materially different underlying reasoning | 2 (`F-10`, `F-128`) |
| **Grouped material disagreements referred to the adjudicator** | **6** |
| Material disagreements deferred behind a Methodology park | 2 |
| Material disagreement candidates SR-1 pre-flagged blind | 3 (`F-73`, `F-114`, `F-134`) — all three confirmed as real divergences |

**Disagreement by G2 area (areas 1–14):** area 1 — 4; area 2 — 4; area 3 — 3; area 4 — 3; area 5 — 3;
area 6 — 5; area 7 — 0; area 8 — 1; area 9 — 4 (routed to G3); area 10 — 1; area 11 — 0; area 12 — 0;
area 13 — 0; area 14 — 3.

**Records parked:** 2 by FR-1 (`F-114`, `F-134`), both for Methodology decisions, neither for
unrecoverable evidence. SR-1 records `F-108` as parked in its economics block and not on the record.

**Three constraints on reading any of this.**

1. **Model-session elapsed time is not a human reviewer run rate**, and this session has not
   extrapolated one. Thirteen minutes of reconciliation is not commensurable with the protocol's
   75–105 human-hour estimate and must not be reported against it.
2. **The reconciliation cost scaled with the number of divergences, not with the number of records.**
   `F-128`, where the readers substantially agreed, cost a fraction of `F-10`, where they agreed on
   the verdict and on nothing else. What scales with the corpus is the count of judgements made
   against thin evidence — FR-1's own recommended measure — not wall-clock.
3. **The batch's readers were not equally instrumented.** FR-1 produced 97 evidence pointers from 29
   pursued source lines; SR-1 produced 27 pointers from 18 recovered lines with 12 not attempted. Any
   per-record time comparison between the two reads is comparing different amounts of work.

**No Batch-2 recommendation is made.** Product HQ reviews the observed economics and authorises,
re-scopes or halts (QA §11 rule 4).

---

## 8. Task 6 — what can proceed and what cannot

**No record proceeds to G3 in this session.** QA §1 is explicit that a record does not leave G2 with
an open `adjudicate` item, and G3 is a batch-level review that cannot run on a partial batch (QA §1,
§3, §7). The classification below is the disposition, not a promotion.

| Class | Records | Note |
|---|---|---|
| **Fully reconciled — no material disagreement outstanding** | **none** | `F-03` is the closest: identical B2 vector, agreed support types, one open item (DECISION 6) |
| **Blocked on human adjudication** | `F-03`, `F-10`, `F-37`, `F-108`, `F-121`, `F-128` | six records, six grouped decisions |
| **Blocked on Product HQ resolution of CM-09/R11** | `F-73`, `F-121` | `F-121` **conditionally** — only if DECISION 2 resolves toward SR-1's reading. `F-73` sits behind DECISION 4 first |
| **Parked on existing methodological questions** | `F-114`, `F-134` | adjudication deferred, §6.2 |
| **Blocked on BR** | `F-118` | BR cannot be run blind (§5.1). Its FR/SR disposition agrees; it is not promoted |
| **Ready for G3 after the required gates** | **none yet** | after adjudication, `F-03`, `F-10`, `F-37`, `F-108`, `F-121` and `F-128` would be the candidate set — subject to the replacement BR decision, because QA §5's blind-re-encode requirement is a **batch** condition and is currently unmet |

Carried forward into G3 when it runs: the evidence linkage/confidence distribution (§3.6); the
`aggregation_boundary` inconsistency on `F-37` (§2.4), which must be settled before any figure from
this batch is aggregated under F11; the parked-flag inconsistency on `F-108`; vocabulary first use
across the batch; and the §7 statement of what the batch supports.

---

## 9. Constraints observed

- **Batch 2 was not started.** No record outside the approved ten was opened, read or coded.
- **No canonical record was modified.** No legacy record was modified. `MINIMUM_V1_MODEL_v1.0.md`,
  `V1_CODING_MANUAL_v1.0.md`, the Methodological Constitution and `v1_migration_gate.py` are
  unchanged; `git status` on this branch shows only the three new reconciliation artefacts.
- **No corpus-level count or prevalence claim** appears in this document. Every count states the
  ten-record batch as its denominator.
- **No Product or Methodology question was silently resolved.** Six are referred to a human
  adjudicator, two are deferred behind Methodology parks, and nine are escalated in §6.
- **FR/SR agreement is nowhere described as verification, audit or human review**, and §5.2 sets out
  why part of the agreement in this batch is explained by shared disclosure.
- **Where a frozen-document inconsistency was found, it was flagged and not repaired** — §4, §6.3.
