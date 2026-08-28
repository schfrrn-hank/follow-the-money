# F-03 — CLEAN CONSTRUCTION LOG

```
STATUS: CONSTRUCTION RECORD — non-canonical. No record promoted. Not a reader output.
        Produced by an isolated integration worker: not FR, not SR, not BR, not the adjudicator.
```

**Record:** `F-03` — Rewilding Europe Capital
**Output encoding:** `F03_ADJUDICATED_ENCODING_CLEAN.yaml` (same directory)
**Date:** 2026-08-28
**Information state:** POST-RECONCILIATION + POST-ACCEPTED-ADJUDICATION + **PRE-BLIND-READER-COMPARISON**
**Governing construction rule:** Product HQ decision **K-3**
**Denominator:** one record. No corpus-level, batch-level, prevalence or extrapolated claim is made (QA §7).

---

## 1. Exact bundle files used

All seventeen files in `/Users/rs/CLEAN_F03_PRE_BR_BUNDLE` were read in full. Every one was used, either as
substantive input or as a constraint on what could be used.

| # | File | Role in this construction |
|---|---|---|
| 1 | `CLEAN_F03_WORKER_README.md` | worker constraints, construction rule, file map, BR prohibition |
| 2 | `CLEAN_F03_BUNDLE_MANIFEST.md` | provenance, extract scope, what was withheld and why |
| 3 | `01_reader_outputs/F03_FR1_ENCODING_EXTRACT.yaml` | **Input A** — FR-1 encoding |
| 4 | `01_reader_outputs/F03_FR1_LOG_EXTRACT.md` | Input A support — FR-1 method, barrier declaration, source recovery, G1 result, self-critique |
| 5 | `01_reader_outputs/F03_SR1_ENCODING_EXTRACT.yaml` | **Input B** — SR-1 encoding |
| 6 | `02_reconciliation/F03_RECONCILIATION_EXTRACT.md` | **Input C** — comparison, classification of every difference, §3.5 the figure conflict |
| 7 | `02_reconciliation/F03_RECONCILIATION_REGISTER_EXTRACT.yaml` | Input C machine-readable — MD-6, CMG-2, the F-03 reconciled/agreed items |
| 8 | `02_reconciliation/F03_ADJUDICATION_PACKET_DECISION6_EXTRACT.md` | Input C/D support — DECISION 6 as put to the adjudicator. **Prepared, not executed: decides nothing** |
| 9 | `03_adjudication/F03_ADJUDICATION_OUTCOME_EXTRACT.md` | **Input D** — the six accepted adjudications (A-3 and A-6 bear on F-03), CM-09/R11 disposition, F-03 disposition, K-3, gate G3-7 |
| 10 | `03_adjudication/F03_ADJUDICATION_REGISTER_EXTRACT.yaml` | Input D machine-readable — A-1…A-6, MD-CM09, F-03 disposition row, K-3 |
| 11 | `04_normative/MINIMUM_V1_MODEL_v1.0.md` | **Input E** — frozen schema/model |
| 12 | `04_normative/V1_CODING_MANUAL_v1.0.md` | **Input G** — coding rules CM-01…CM-97 |
| 13 | `04_normative/METHODOLOGICAL_CONSTITUTION_v1.2_FINAL.md` | **Input F** — A1–A5, B1–B10, C1–C7, D1–D6, E1–E12, F1–F14, G1–G8 |
| 14 | `04_normative/PRODUCT_BRIEF_v1.3_FINAL.md` | Input F support — governing tier above the Constitution |
| 15 | `04_normative/PRODUCT_DECISIONS_EXTRACT.md` | **Input I** — P-01…P-11 |
| 16 | `04_normative/V1_MIGRATION_QA_PROTOCOL_v1.2.md` | **Input H** — G1/G2/G3, the fourteen §3 areas, escalation classes, role definitions |
| 17 | `05_validation/v1_migration_gate.py` | **Input H** — the G1 machine gate, read as well as run |

**Nothing else was opened.** See §10.

---

## 2. Normative basis used — exact versions

| Layer | Document | Version actually used |
|---|---|---|
| Governing tier | Product Brief | **v1.3 FINAL** |
| Methodology | Methodological Constitution | **v1.2 FINAL** |
| Product decisions | `PRODUCT_DECISIONS.md` | **P-01 … P-11** (P-11 §3 withheld under the BR barrier; the register ends at P-11) |
| Model | `MINIMUM_V1_MODEL_v1.0.md` | **STATUS: FROZEN — v1.1**, 2026-08-27 (filename retains `_v1.0`) |
| Coding Manual | `V1_CODING_MANUAL_v1.0.md` | **STATUS: FROZEN — v1.1**, 2026-08-27 (filename retains `_v1.0`) |
| QA / validation | `V1_MIGRATION_QA_PROTOCOL` | **v1.2**, 2026-08-27 |
| Machine gate | `v1_migration_gate.py` | unmodified since the pre-start gate `6cd8592` |

**Three artefacts named in the brief do not exist and were not used, assumed, reconstructed or approximated:**

- **Methodological Constitution v1.3** — does not exist. v1.2 FINAL is authoritative.
- **V1 Coding Manual Economic Reconstruction Addendum v1.2** — does not exist. No addendum of any kind exists; the
  Coding Manual in the bundle is the whole of the manual at STATUS FROZEN v1.1.
- **Product Decision P-12** — does not exist. The register ends at P-11.

No rule, threshold or vocabulary was taken from, or invented in the shape of, any of the three.

**The one live subtlety, checked and recorded.** Model and Manual both moved v1.0 → v1.1 on 2026-08-27 under the
CM-09 / R11 disposition (adjudication outcome §3; P-11 §2). One rider is marked **superseded** in R11, CM-09 and
CM-28: *a `contractual_term` by itself does not satisfy an existence / realised-allocation qualification
requirement.* Superseded text was read as struck, not as deleted. **This disposition does not engage on F-03:** the
constructed encoding contains no `contractual_term` Leg and no `designated_allocation`, so neither the withdrawn
path nor P-07 / CM-28a / R19 / R20 falls to be applied. It is recorded because it had to be checked, not because it
changed anything.

---

## 3. How K-3 was applied

Product HQ resolves K-3 as: neither FR-1 nor SR-1 becomes the Batch-1 record of encoding by default; the encoding is
constructed independently from FR-1 + SR-1 + reconciliation + accepted adjudication + the bundled normative basis.

**Operationally, that meant a fixed order of work on every element, and no other order:**

1. read FR-1's value; 2. read SR-1's value; 3. read the reconciliation's classification of the difference;
4. read any accepted adjudication; 5. state the governed result and the rule that governs it;
6. where no authorised resolution exists, preserve the unresolved / not-established state the normative basis allows.

**What was refused, deliberately:**

- **No default to either reader.** Where a value coincides with FR-1's, the log below states the rule that produced
  it, not the reader that supplied it. Two values coincide with SR-1's convention, one field combines SR-1's
  placement with FR-1's vocabulary value, and several coincide with FR-1 — none by preference.
- **No optimisation for completeness.** The more complete read was not preferred as such. Four elements were moved
  *down* to `unresolved` relative to the more complete reading (§5, items 5–8), and one Leg was retained that the
  more complete reading of the evidence would not have required.
- **No new research.** No source was opened, fetched or re-verified. Every evidence pointer in the output is carried
  from the reader outputs with its reader-assigned linkage, statement and confidence, and the encoding says so in
  terms. Where the readers rated the same pointer differently, the more conservative value is carried (QA §4).
- **No inference from the fact that a reader supplied an answer.** SR-1 supplied a facility size; FR-1 supplied a
  lifecycle block. Neither was adopted because it existed — the first was excluded by A-6, the second retained
  because Model Part 7 requires the dimensions and SR-1's silence is not a competing state.
- **No new methodology.** Where the frozen basis does not settle a point, the point stays open. Nothing was patched,
  extended or read across from an adjacent rule to close a gap (QA §6 rule 1: no reader resolves an escalation in
  flight).
- **The verdict was not authored.** The four B2 conditions were assessed in order, each with its basis written
  before the next was looked at, and `qualification: unresolved` is the derivation from the four states (R1, QA §2).
  It is stated in the encoding as derived, and the derivation was re-checked mechanically (§8).

**Where K-3's residual clause did the work.** Two differences were left unregistered by the reconciliation and
unsettled by adjudication, and both concerned an evidential claim. On both, K-3's instruction — *preserve the
appropriate unresolved / not-established state where no authorised resolution exists* — was applied rather than a
choice between readers: `F-03-L3.conditionality` and, in combination with the frozen definition of `realised`,
`F-03-L4.realisation`. See §5, items 5 and 6.

---

## 4. The one registered material FR-1 / SR-1 disagreement

### MD-6 / DECISION 6 / adjudication A-6 — the EIB facility size

| Step | Content |
|---|---|
| **1. FR-1's encoding** | `amount.value: null`, `economic_type: capital_committed`. Both figures recorded in the basis: EUR 6,000,000 (EIB press release 2017-102) against EUR 2,000,000 (EIB project database FP20150607, signed 7 April 2017). Reconciliation listed as a named unresolved item under CM-81. |
| **2. SR-1's encoding** | `amount.value: 6000000`, `economic_type: capital_committed`, sourced to the EIB story page ("just lent them EUR 6 million"), with a note that the EIB project-pipeline page independently states EUR 2,000,000 within an approximately EUR 14,000,000 total project cost, that both are EIB-published, that the discrepancy could not be resolved, and that the amount is not treated as settled to a single figure. |
| **3. Reconciliation finding** | §3.5: both readers found the conflict independently and from different EIB artefacts. **The B2 assessment is unaffected.** What differs is whether the product can display a size for this facility. Registered as **MD-6**, G2 area 9, P-10 categories 8 and 11, records `[F-03, F-121]`, status `adjudicate`. Characterised as a Product interpretation question — what the product may show — not an evidence dispute. Grouped with `F-121`, where the same question arises as a target rather than a conflict. |
| **4. Accepted adjudication** | **A-6, OPTION A.** *Where authoritative sources report conflicting figures and the conflict cannot be resolved by the approved evidence rules, the canonical amount remains null/unresolved and the conflicting evidence is preserved. One figure is never silently selected.* Reading adopted: FR-1's. Reading **not** adopted: SR-1's EUR 6,000,000 with the tension in a note. Applied to `F-03`: facility size stays null/unresolved; both EIB-published figures preserved in the basis as conflicting evidence; the reconciliation stays a named unresolved item (CM-81); B2 vector unchanged. |
| **5. Governed resolution applied** | `F-03-L1.amount.value: null`, `currency: EUR`, `economic_type: capital_committed`, `period: null`. The basis records **all four** EIB artefacts recovered across the two reads — press release 2017-102 and the story page for EUR 6,000,000; the project database entry for EUR 2,000,000, with SR-1's additional observation that it sits within a stated total project cost of approximately EUR 14,000,000 — and states in terms that neither figure is selected and that the reading not adopted was SR-1's. Preserving both readers' artefacts is not completeness-optimisation: A-6 *requires* the conflicting evidence to be preserved and to stay visible as a conflict, and P-11 distinction 7 requires the same. The economic type `capital_committed` is retained because a signed loan agreement is evidenced; only the magnitude is unresolved. Listed in the record's `unresolved` block. |
| **6. Unresolved status** | **Preserved.** `F-03-L1.amount` remains a named unresolved item. Nothing in this construction narrows it. |

**No other material disagreement is registered against `F-03`.** The reconciliation register's `material_disagreements`
block contains exactly one F-03 entry (MD-6). MD-1…MD-5, MD-7 and MD-8 concern other records and were omitted from the
bundle as out of scope.

---

## 5. Every other FR-1 / SR-1 difference on F-03, and its governed resolution

Eight further differences exist between the two encodings. Four are classified by the reconciliation as reconciled and
non-material; four were left unregistered. All eight are handled in the K-3 order.

### 5.1 Differences the reconciliation classified as reconciled / non-material

**Item 1 — `object_uid` convention.** FR-1 `NF-F003-REC`; SR-1 `F-03#rec`. Reconciliation: reconciled, non-material.
No adjudication. **Governed resolution:** `F-03#rec`. The frozen Model is the only attested authority on the
convention, and its own worked cases use the `F-XX#suffix` form (`F-82#fund-i`, `F-04#MSLF2`). The canonical
`object_uid` is chosen on that attested convention, not because SR-1 used it; `legacy_lineage: [F-03]` carries the
lineage separately (Model Part 1).

**Item 2 — entity keys.** FR-1 `EN-EIB` / `EN-REWILDING-EUROPE-CAPITAL` / `EN-DUTCH-POSTCODE-LOTTERY`, each with an
`entity_type`; SR-1 `EN-EIB-NCFF` / `EN-REC` / `EN-SME-BORROWERS`, each with an `identity`. Reconciliation:
reconciled, non-material. **Governed resolution:** three entities registered, `EN-EIB`, `EN-REWILDING-EUROPE-CAPITAL`,
`EN-DUTCH-POSTCODE-LOTTERY`, with `name` only. Three rules produce this and no reader preference is involved:

- **CM-16 — only named entities enter the registry.** SR-1's `EN-SME-BORROWERS` registers a *class* as a registry
  entity. Model Part 8 and CM-20 place a class on the Leg endpoint with a mandatory `class_basis`, not in the
  registry. The borrower class is therefore carried on the endpoints of `F-03-L3` and `F-03-L4` and holds no
  registry entry.
- **CM-17 / P-11 distinction 1 — represent the legal entity separately from the structure.** The lender is the
  European Investment Bank; the Natural Capital Financing Facility is the facility under which the loan was made.
  `EN-EIB-NCFF` folds an instrument into an entity key. The NCFF fact is carried in the Leg basis and evidence
  instead.
- **D1 / CM-19 — roles are never stored on Entities.** FR-1's `entity_type` values include role descriptions
  (`financial_intermediary`, `lottery_funder`). The frozen Model defines no `entity_type` vocabulary at all, so
  adopting one would author vocabulary the evidence has not exercised (CM-47). Registry entries carry `name` only;
  nothing is lost, because every role appears where the model puts it — on the Legs.

**Item 3 — B2.2 `qualification_support` subsets.** Both readers cite `[F-03-L1, F-03-L3]`, but under each reader's
own numbering those denote different relationships: capital-in plus deployment for FR-1, capital-in plus revenue-in
for SR-1. Reconciliation §2.2: **reconciled, not material** — both subsets are present and evidenced in *both*
encodings; recorded only because the identifier collision would otherwise read as exact agreement. Reconciliation §1
records that legs were matched by economic identity and never by `leg_id`. **Governed resolution:** support cited at
the capital-in Leg and the deployment Leg (`[F-03-L1, F-03-L3]` under this construction's own numbering). R10 requires
support that resolves to a Leg of a function capable of evidencing a payment, allocation or contractual term;
`capital_in` and `capital_deployment` both qualify, and both relationships have an evidenced occurrence — a signed
commitment and a realised disbursement. The revenue relationship is not cited because no realised receipt on it is
evidenced (item 6 below); D5 — granularity follows evidence — governs the narrower citation. The encoding records
that the revenue relationship is nonetheless present and evidenced and was cited by SR-1.
**Leg identifiers in the output are assigned by this construction in function order and are not to be read as either
reader's identifiers.** They coincide with FR-1's numbering; that is an artefact of function order, not adoption.

**Item 4 — the Dutch Postcode Lottery support.** FR-1: a `capital_in` Leg with `payer_state: unknown`, everything
else unresolved. SR-1: no Leg; a named unresolved item, with SR-1 recording that the co-backing appeared in
web-search result titles but was not confirmed in any page SR-1 fetched. Reconciliation: reconciled, non-material —
both representations acceptable. No adjudication. **Governed resolution: the Leg is retained**, on four rules:

- the relationship is explicitly evidenced in a recovered source, by verbatim quotation from the operator's own page
  ("With the support of the European Investment Bank and Dutch Postcode Lottery, Rewilding Europe Capital provides
  concessional loans to small businesses") — this is a source-level fact, not a search-result title;
- **C5 / CM-23** — a non-qualifying Leg is represented where it is a relevant source of capital or support to the
  Object;
- **CM-24 / D5** — a Leg with no amount is a complete Leg, and the relationship is preserved at the evidenced level
  rather than being given manufactured detail;
- **A-3 / P-11 distinction 6** — the relationship is payer-eligible, and a bare unresolved item cannot carry the
  explicit Payer state that A-3 requires. Absence of a Payer block is not an acceptable way of saying "unknown".

The function is recorded as `capital_in` as the *evidenced genus* — capital entering the structure — because both
branches the evidence leaves open (grant or repayable capital) sit inside that function; the branch itself stays
unresolved in `capital_type: [other_evidenced]` and `return_expectation: unresolved`, and no `support_type` is
authored. The encoding states this reasoning and records SR-1's alternative representation. The character, amount and
terms of the support remain a named unresolved item.

### 5.2 Differences the reconciliation left unregistered

These four were found by field-by-field comparison in this construction. None is registered in the disagreement
register, none is settled by any accepted adjudication, and none is resolved here by inference.

**Item 5 — `F-03-L3.conditionality` (deployment).** FR-1 `none`; SR-1 `unresolved`. No reconciliation finding, no
adjudication. **Governed resolution: `unresolved`.** C7 requires the semantic distinction between `none`,
`performance` and `risk_event` to be preserved, and no recovered source addresses whether disbursement was contingent
on a specified performance condition or risk event. K-3's residual clause governs directly: where no authorised
resolution exists, the appropriate unresolved state is preserved. Recorded as a named unresolved item, with FR-1's
alternative stated.

**Item 6 — `F-03-L4.realisation` (revenue-in).** FR-1 `unresolved` ("No realised interest receipt is evidenced");
SR-1 `realised`, on a pointer SR-1 itself rated `record_level_only` / `analyst_interpretation` / `medium`. No
reconciliation finding, no adjudication. **Governed resolution: `unresolved`.** This is decided by the frozen
definition, not by choosing a reader: under **Model Part 7 / CM-64**, a Leg is `realised` only where at least one
payment or transaction is evidenced **on that relationship**. What both readers actually recovered is the *terms* of
the credit relationship — a 2–6% interest rate, a maximum 8-year repayment term, and a borrower requirement to
demonstrate ability to repay principal and pay interest — not a receipt under it. **CM-90** keeps observation and
interpretation apart; **CM-05** makes absent evidence `unresolved`; **QA §0** fixes the bias toward refusing to record
a claim. Recorded as a named unresolved item. *This is the element where this record could most easily have been
overstated, and it is the reason the record's `derived.qualifying_payment_state` question was re-derived rather than
carried.*

**Item 7 — `F-03-L4.aggregation_boundary`.** FR-1 `at_entry`; SR-1 `at_delivery`. No reconciliation finding on F-03
(§2.4 records an `aggregation_boundary` inconsistency only on `F-37`, routed to G3). **Governed resolution:
`at_entry`,** on **F11** as written: `at_entry` is where money enters the Nature Finance system from outside it;
`at_delivery` is where money reaches the Nature activity, project or operator. The flow on this Leg runs from the
enterprises to the facility, which is the opposite direction from `at_delivery`, and the frozen Model's F11 worked
chain places a counterparty paying into the structure (`F-10-L5`) at `at_entry`. This is a determination on the
definition, not a preference between readers. Recorded in the Leg's uncertainty.

**Item 8 — the 22 loans: quantity type and placement.** FR-1: Object-level `quantities`, `quantity_type:
platform_coverage`. SR-1: on the deployment Leg, `quantity_type: contracted_delivery_volume`. No reconciliation
finding. **Governed resolution: on the deployment Leg, typed `platform_coverage`** — deliberately taking the
vocabulary value from one reader's encoding and the placement from the other's, because each is separately governed:

- *type* — `contracted_delivery_volume` denotes units contracted for delivery. 22 loans **disbursed** is a realised
  measure of the facility's own activity, which is what `platform_coverage` denotes. Both values are in the frozen
  vocabulary; the evidence exercises the second (CM-47).
- *placement* — **CM-82** places an observed transaction price on the Leg that produced it; an observed quantity of
  the deployment relationship follows by the same logic, and Model Part 4.2 provides `[quantity]` on the Leg. It is
  recorded once, not at both levels (F7.11 / "the same money is counted once", by analogy).

**Also checked and found to be exact agreement, so requiring no resolution:** object name; `object_class: vehicle`;
`vehicle_entity` and `operating_entity` both the facility itself; `legacy_lineage: [F-03]`; the B2 state vector; the
`class_identified` level on both borrower endpoints; `nature_relationship` on all four relationships
(`unclear`/`unclear`/`unclear`/`none`); `F-03-L1` realisation `contracted`, `capital_type: [debt]`,
`return_expectation: unresolved`, `aggregation_boundary: at_entry`; `F-03-L3` realisation `realised`,
`deployment_class: ordinary_return_seeking_deployment`, `aggregation_boundary: at_delivery`, amount EUR 2,300,000
`capital_deployed`; `F-03-L4` `support_type: earned_revenue_or_payment`, `revenue_source: credit_service`,
`conditionality: none`; the Object's `economic_support` entry; and `investor_return` form `unresolved` with
attribution `unresolved` / `not_established`. `geography` was recorded as `Europe` — FR-1's value — because SR-1's
addition ("rewilding landscapes; European Rewilding Network") introduces a descriptor not evidenced by a pointer in
either read.

---

## 6. Adjudication outcomes applied, and those checked and found not to engage

| Adjudication | Engages on F-03? | Application |
|---|---|---|
| **A-3** — Payer state mandatory on payer-eligible relationships (OPTION A) | **Yes — decisive** | Applied by hand to three Legs. See §7 in full. |
| **A-6** — conflicting figures stay unresolved; targets stay targets (OPTION A) | **Yes — decisive** | Applied to `F-03-L1.amount`. See §4. |
| **A-1** — manager ≠ fund entity (OPTION B) | Checked; satisfied without alteration | The entity carried as `vehicle_entity` / `operating_entity` is the facility itself, named in the evidence, not a manager substituted for it. Both readers reached the same endpoint and the reconciliation records no disagreement. A-1's remedy — preserve the entity relationship as `unresolved` — is not triggered, because the structure's own entity *is* established. |
| **A-2** — linked instruments: Nature payment ≠ investor return | Does not engage | No linked instrument, no investor-facing coupon and no capital-return relationship arises on this record. |
| **A-4** — financial object ≠ legal entity (OPTION A) | Checked; consistent | B2.1 `met` does not rest on the facility being a separate legal entity, and no vehicle or SPV is invented. Recorded in the B2.1 basis. |
| **A-5** — operating-company capital ≠ fund capital (OPTION A) | Does not engage | No capital into a manager or operating company is attributed to this structure; no such candidate arises. |
| **MD-CM09** — CM-09 / R11 disposition (OPTION B) | Checked; does not engage | The encoding contains no `contractual_term` Leg, so the withdrawn contractual-term qualification path is never reached. Recorded because B2.3 is unresolved *for want of exactly the kind of term the withdrawn rider once promised could carry qualification* — had such a term been recovered, it still would not have carried B2.3 `met` by itself. |
| **P-07 / CM-28a–c / R19 / R20** | Do not engage | No `designated_allocation` arises on this record, so no allocation boundary test falls to be run and no Vehicle-level attribution prohibition applies. |
| **Post-adjudication disposition row** | Applied | `F-03`: B2 `met / met / unresolved / unresolved`, derived verdict **unresolved**, G2 status *leaves G2*. The constructed encoding reproduces exactly this vector and this derived verdict. |

**What the adjudication does *not* license.** A-6 settles what may be shown for a conflicting figure. It settles
nothing about B2.3, about the Payer, or about whether any Nature payment exists. A-3 settles that a state must be
explicit and honest, not that any particular identification is correct — the adjudication outcome says so in terms.
Neither adjudication moves this record's verdict, and the outcome record states that the verdict is unchanged.

---

## 7. A-3 treatment — including the `revenue_in` Leg question

**The rule.** A-3 (OPTION A): *every payer-eligible relationship carries an explicit Payer state. This does not
require an identified Payer: identified, class-identified, unknown/unresolved and not-applicable are all valid
outcomes as the frozen model and manual permit. Absence of a Payer block must not ambiguously mean either "not
investigated" or "unknown". Unknown is a valid research result. A Payer is never invented.*

**What makes a relationship payer-eligible.** Model Part 9, CM-70 and gate rule R3: Payer blocks sit on `existence`,
`terms` and `unclear` relationships. **On `none`: no payer block at all** — v2 created them for schema completeness
and v3 forbids it.

**Why this had to be done by hand.** The gate enforces Payer-block *absence* rules (R3 fires on a block attached to a
`none` relationship, and on a `terms` relationship without `payer_state: not_applicable`) and **nothing in it enforces
that an eligible Leg carries a block at all.** This is recorded as reconciliation §6.1 item 2, as register **CMG-2**,
and as **FU-02** in the adjudication outcome. A silent G1 pass says nothing about A-3 conformance, and validator
silence was not treated as establishing substantive correctness.

**The inspection, Leg by Leg:**

| Leg | Function | `nature_relationship` | Payer-eligible? | A-3 outcome |
|---|---|---|---|---|
| `F-03-L1` | `capital_in` (EIB → facility) | `unclear` | **Yes** | **Block required and recorded:** `payer_state: unknown` |
| `F-03-L2` | `capital_in` (Dutch Postcode Lottery → facility) | `unclear` | **Yes** | **Block required and recorded:** `payer_state: unknown` |
| `F-03-L3` | `capital_deployment` (facility → borrower class) | `unclear` | **Yes** | **Block required and recorded:** `payer_state: not_applicable` |
| `F-03-L4` | `revenue_in` (borrower class → facility) | `none` | **No** | **Block forbidden. None recorded.** |

**`F-03-L1` — `unknown`, with the reasoning that makes it a finding rather than a shrug.** C6 means the Payer
question is not engaged on the capital side where capital is provided with a return expectation. But
`return_expectation` on this Leg is `unresolved` — the press release explicitly omits term, rate and repayment
schedule, and the EIB story page states loan conditions are otherwise unspecified — so E5 (non-return capital
directly funding a qualifying Nature purpose) cannot be excluded either. And no qualifying Nature purpose is
established in any event, B2.3 being unresolved. Silence is `unknown`; `none` would require positive evidence
(CM-71). No Payer is invented.

**`F-03-L2` — `unknown`.** If the Dutch Postcode Lottery support were non-return capital directly funding a
qualifying Nature purpose, E5 would make the provider a candidate Payer. Neither limb is established: the character
of the support is unknown, and no qualifying Nature purpose is established. `unknown`, and no `support_type`
authored.

**`F-03-L3` — `not_applicable`, as a substantive finding.** CM-40 / R15 tie deployment Payer treatment to economic
substance. This is an `ordinary_return_seeking_deployment` — loans at 2–6% interest, repayable over a maximum of
8 years, with borrowers required to demonstrate ability to repay principal and pay interest — and that class takes
`not_applicable`. It is expressly not `non_return_capital_funding_qualifying_activity` (the loans carry a return
expectation, so E5 does not arise), not `procurement_payment_in_substance` (nothing is purchased), and not
`downstream_movement_of_identified_nature_payment` (no upstream Nature payment is identified, so there is no
`upstream_payer_leg` to record and R15's mandatory pairing does not arise). Under CM-94 `not_applicable` is distinct
from `unknown`, `none` and `unresolved` and is never collapsed with them.

### The `revenue_in` Leg question, answered directly

**Does the F-03 `revenue_in` Leg require a Payer block under A-3? No — and its absence is a positive finding, not an
omission.**

The reasoning is short and it is the model's, not this construction's:

1. The Leg carries `nature_relationship: none`. Both readers reached `none` independently and the reconciliation
   records no disagreement. It is the correct value: **B4** — a payment for a conventional commodity or service
   produced using Nature is not thereby a payment for Nature; **B5** — conventional revenue does not become a Nature
   payment merely because it sits inside a candidate Object; **CM-30** — conventional revenue stays `none`;
   **CM-13 / Model Part 4.1** — economic analysis stops at the Object boundary, so the facility's revenue source is
   `credit_service`, not its borrowers' ecotourism or nature-product sales, however much those support debt service.
   **R6** enforces the pairing mechanically: a conventional `revenue_source` may sit only on `none` or `terms`.
2. A-3 requires an explicit state on **payer-eligible** relationships, "as permitted by the frozen model and manual".
   A `none` relationship is not payer-eligible.
3. On `none`, Model Part 9, CM-70 and **R3** do not merely permit the absence of a block — they **forbid** creating
   one. Adding a Payer block to `F-03-L4` would be a live R3 violation, and the gate would report it.

**So A-3 bites on exactly three of this record's four Legs, on none of which the validator checks presence; and it
expressly does not bite on the fourth, where the validator would reject a block if one were added.** This is the
distinction A-3 exists to protect: *Payer identified ≠ Payer unknown ≠ Payer not investigated* (P-11 distinction 6),
with a fourth state — *Payer logic does not apply* — kept separate from all three (E3, CM-94).

**Consequence for K-3, recorded because the adjudication outcome flags it.** SR-1's encoding carries no Payer block on
either of its two payer-eligible Legs, so it does not satisfy A-3; the adjudication outcome §1 records this and states
that a reader's output is not edited retroactively, which is why SR-1's file could not serve as the record of encoding
without rework. FR-1's encoding does carry a reasoned block on each of its three eligible Legs. **Neither fact was
treated as making either file canonical.** The three blocks in the output were constructed from CM-70, C6, E5, CM-71,
CM-40, R15 and CM-94 against the evidence in the bundle, and each states its own reasoning.

---

## 8. Validation

```
$ python3 05_validation/v1_migration_gate.py F03_ADJUDICATED_ENCODING_CLEAN.yaml
gate: F03_ADJUDICATED_ENCODING_CLEAN.yaml
objects: 1   rejected/entity-only: 0   entities: 3   legs: 4   evidence pointers: 12

0 violations of implemented validation rules.
exit 0
```

**Result: PASS.**

**What that means, and only this: 0 violations of implemented validation rules (CM-93).** It is not evidence that the
Coding Manual was followed and it is not a quality claim. Most Coding Manual rules are judgements about evidence and
are not machine-checkable; the gate's own docstring says so. In particular the gate did **not** check A-3 conformance
(CMG-2 / FU-02), and validator silence was not treated as establishing substantive correctness anywhere in this
construction — §7 exists because of that gap.

**G2 and G3 were not run and are not this worker's to run.** No cross-record consistency, drift analysis, vocabulary
review, batch statistic or corpus-level claim was attempted. The gate was run on a single-record file; the QA protocol
specifies G1 on the whole batch file so that cross-record checks actually run, and that batch-level run remains
outstanding and is not substituted for by this one.

**Two independent re-checks were run against the output, read-only, and both passed:**

- **R1 derivation re-check.** B2 vector `['met', 'met', 'unresolved', 'unresolved']` → derived `unresolved`;
  recorded `unresolved`; match. The verdict is derived, never authored (R1, QA §2).
- **A-3 / R3 joint re-check.** Every payer-eligible Leg (`unclear` × 3) carries a block; the one non-eligible Leg
  (`none`) carries none. Satisfied on every Leg.

---

## 9. Unresolved matters preserved

Nine named unresolved items are carried on the record. **Not one was closed by inference, plausibility or narrative
tidiness, and none was filled to satisfy a required field.** An honest empty field beats a plausible invented one.

| # | Element | What is missing |
|---|---|---|
| 1 | `qualification.b2_3_nature_object_as_such` | a payment component, allocation or contractual term whose object is a Nature-related asset, activity, outcome or obligation **as such**, distinct from credit extended to nature-based enterprises. An evidence gap, never a negative finding (CM-83) |
| 2 | `qualification.b2_4_receiving_side` | a qualifying relationship against which to test the Object's own entity. Not assessable while B2.3 is unresolved (R12, R13, CM-33) |
| 3 | `F-03-L1.amount` | reconciliation of the two EIB-published figures. **Preserved under A-6**; both figures and all four artefacts retained in the basis; neither selected |
| 4 | `F-03-L1.return_expectation` | documented loan terms for the EIB facility. No concessionality derived from the EU guarantee backing (CM-39) |
| 5 | `F-03-L1.conditionality` | whether the commitment or its drawdown is contingent on a performance condition or risk event (C7) |
| 6 | `F-03-L2` | the character, amount, timing and terms of the Dutch Postcode Lottery support |
| 7 | `F-03-L3.conditionality` | whether deployment is contingent on a performance condition or risk event. **Unregistered FR/SR difference; preserved under K-3** |
| 8 | `F-03-L4.realisation` | evidence of at least one realised interest or principal receipt on the borrower-to-facility relationship. **Unregistered FR/SR difference; resolved on CM-64's definition to the unresolved state** |
| 9 | `lifecycle.capital_formation` / `closure` / `investor_accessibility` | evidence of the state. Absence of closure evidence is `unresolved`, not `open` (CM-59) |

Also preserved, in the Object's `derived` block: `qualifying_payment_state: unresolved` — no qualifying Nature payment
relationship is established, so no realisation state can be derived for one. A realised *deployment* does not make an
Object `operating` (E11 mapping, CM-64).

**`escalations: []`.** No architectural contradiction, methodological decision or Coding Manual gap arises from this
record that is not already recorded at batch level. The Payer-block enforcement gap is already carried as CMG-2 and
FU-02 and is a batch/tooling item, not a record escalation. Nothing was resolved in flight (QA §6 rule 1).

**Two matters remain open above this record and are not touched here:** K-3 itself is registered as a Product HQ
decision, and this construction is the act K-3 governs — the encoding is produced under Product HQ's K-3 resolution
and is not self-authorising. And gate **G3-7** requires, for the batch, that K-3 be decided and the adjudication
outcomes applied *including A-3's Payer states on every eligible Leg*; §7 records what that means for this record and
for this record only.

---

## 10. Explicit confirmation — no information outside the bundle was used

**This construction used the seventeen files listed in §1 and nothing else.**

Specifically, and in terms:

- **No web access.** No source was searched for, fetched, opened or re-verified. No URL cited in any bundled file was
  opened. The evidence base was treated as closed. Every evidence pointer in the output is carried from the bundled
  reader outputs with its reader-assigned linkage, statement and confidence, and the output file states this in its
  header.
- **No access to the NFDB project, to `/Users/rs/follow-the-money`, or to any repository, branch, commit or object
  outside this bundle.**
- **No project memory, no persistent memory file, no prior NFDB session, no chat history, no briefing note and no
  Product HQ correspondence** was read or relied on.
- **No file outside the connected bundle directory** was read. The only files written are the two outputs, written
  inside the bundle directory.
- **No assumed normative artefact.** Methodological Constitution v1.3, the "V1 Coding Manual Economic Reconstruction
  Addendum v1.2" and Product Decision P-12 were not used, not assumed to exist, not located elsewhere and not
  reconstructed in substance. The authoritative basis is the one in §2.
- **No general knowledge substituted for evidence.** No fact about the European Investment Bank, the Natural Capital
  Financing Facility, the Dutch Postcode Lottery, Rewilding Europe or Rewilding Europe Capital was introduced from
  outside the bundle. Where the bundled evidence is thin, that is recorded as a finding, not filled.
- **No corpus-level, batch-level, prevalence or extrapolated claim** appears in either output. The denominator is one
  record.
- **No bundled file was modified.** The two reader extracts, the reconciliation and adjudication artefacts, the
  normative documents and the gate are byte-unchanged; a reader's output is never edited after the fact, and
  adjudication outcomes are recorded *about* the reads, never written *into* them.

---

## 11. Blind-Reader isolation

**No Blind Reader information was sought, received, inferred, reconstructed or used, and none is present in this
bundle.**

- The BR result for `F-03` was **not looked for, not asked for, not guessed at and not reconstructed.** No comparison
  against it was performed and no agreement figure was computed. G3 was not run.
- The encoding was **not shaped around what a re-encoder might produce.** Each element was fixed by the rule that
  governs it, in the K-3 order recorded above, and the log states that rule so the reasoning can be checked
  independently of any later read.
- **Every bundled file was scanned for BR contamination as well as read.** All BR references found are *procedural*
  in the sense the manifest and the README describe: that `F-03` is the **scheduled** blind re-encode sample and that
  the original sample was withdrawn on the eligibility test (QA v1.2 §5 and §9 and its change note; the adjudication
  outcome §5 disposition row and §10; the adjudication register disposition row; P-10 clause 6's strikethrough; the
  README; the manifest); that FR-1's own batch block records the **withdrawn** original sample; and notices in the
  extract headers naming material that was **withheld** under the barrier. **Not one discloses a BR encoding, value,
  judgement, comparison or agreement figure.** Every one of these documents was written before any BR of `F-03`
  existed.
- Accordingly the stop condition was **not** triggered. No contaminated bundled file was found. Had one been found,
  this log would read `CLEAN-SESSION REQUIREMENT FAILED` and name the file, and no encoding would have been produced.

**The objective was met on its own terms: this is the governed F-03 adjudicated encoding that would have existed if
the Blind Reader exercise had never occurred.**

---

## 12. Stop

Construction and validation of `F-03` are complete. Per the hard stop, this worker has **not**: compared with the
Blind Reader; calculated agreement; run G2 or G3; inspected any other Batch-1 record; derived any batch statistic;
performed any Economic Reconstruction Product test; modified the NFDB project or any bundled file; or performed
additional research.
