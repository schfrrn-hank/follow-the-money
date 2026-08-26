# V1 Migration QA Protocol

```
STATUS: MANDATORY — v1.0
```

**Version:** v1.0, 2026-08-26
**Authority:** Product Decision **P-06** — migration may not begin until this protocol is complete
**Governs:** every record migrated from `database/legacy/` into `database/staging/`, and every promotion from staging into `database/source/`
**Governed by:** Product Brief v1.3 FINAL → Methodological Constitution v1.2 FINAL → `governance/PRODUCT_DECISIONS.md` (P-01…P-09) → `MINIMUM_V1_MODEL_v1.0.md` → `V1_CODING_MANUAL_v1.0.md` → this protocol

---

## 0. What this protocol is for

The pilot established that the model can represent the corpus. It established nothing about whether 134 records will be coded *well*. Those are different risks and they fail differently.

The pilot's own numbers say where the risk sits. **78% of evidence pointers could not name a source below record level.** A rule stated in the Coding Manual and not enforced was violated **47 times** in a 16-record pilot by a coder who had written the rule. Twelve of fifteen capital relationships left return expectation unresolved. The corpus does not contain the evidence that a confident encoding would require, and the failure mode at scale is not a crash — it is a plausible, complete-looking record that overstates what is known.

This protocol is built for that failure mode. Its bias is toward **refusing to record a claim**, not toward completing a field.

---

## 1. The three gates

Every record passes three gates in order. A record that fails a gate goes back; it does not proceed with a note.

| Gate | What it checks | Who | Blocking |
|---|---|---|---|
| **G1 — Machine gate** | the machine-checkable rules of the frozen model | `database/schema/v1_migration_gate.py` | yes, absolutely |
| **G2 — Second reader** | the judgement fields, against the sources | a second person, not the coder | yes, on the fields in §3 |
| **G3 — Batch review** | cross-record consistency, drift, and the claims the batch supports | Database & Schema lead | yes, for promotion to `database/source/` |

### G1 — the machine gate

```
python3 database/schema/v1_migration_gate.py database/staging/<batch>.yaml
```

Exit 0 is the only passing result. A record with violations does not enter staging. The gate is run on the **whole batch file**, not per record, so cross-record checks (duplicate leg ids, entity resolution, cross-references) actually run.

**The gate is a floor, not a warrant.** Its output may only ever be described as *"0 violations of implemented validation rules"* (CM-93). It is not evidence that the Coding Manual was followed, and it is not a quality claim: a record can satisfy every rule here and be wrong about every piece of evidence it cites.

### G2 — the second reader

The second reader **re-reads the sources**. A review of the encoding against the coder's own summary is not a second read and does not count. Where the source cannot be reached, the reader records that fact rather than approving on the coder's reading.

The reader's output per record is one of: `confirmed`, `changed` (with what and why), or `escalated` (§6).

### G3 — batch review

Runs on a completed batch, after G1 and G2. Checks §5 (drift), §7 (what the batch supports) and §8 (halt conditions).

---

## 2. The rule that comes before all the others

> **`qualification` is never authored.**

The four B2 conditions are assessed independently, each with its own state, basis, `qualification_support` and evidence. The verdict is **derived** from the four states and nothing else. R1 enforces the arithmetic; the protocol enforces the order of work.

Operationally:

1. Assess B2.1, then B2.2, then B2.3, then B2.4, in that order, writing the basis for each **before** looking at the next.
2. Do not write the verdict at all. Let it derive.
3. If you find yourself reasoning *"this must qualify, so B2.2 must be met"*, stop. That is the failure R13 exists to catch, and it is invisible to the machine gate once the `independent_evidence_basis` is written.
4. A coder who knows the verdict they want before assessing the conditions hands the record to someone else.

The same discipline governs three other derivations, and none of them is ever typed by hand: `mixed_economics`, `qualifying_payment_state`, and any `no_financial_return` conclusion.

---

## 3. Fields that require a second reader

These are the fields where a wrong value produces a confident public claim. All of them are mandatory G2 fields — **the second reader signs each one individually**, not the record as a whole.

| # | Field / element | Why it is on this list |
|---|---|---|
| 1 | each **B2 condition** state and basis | produces the qualification verdict; the pilot changed two records on R2b alone |
| 2 | **`nature_relationship`** on every Leg | `existence` vs `terms` vs `none` vs `unclear` decides whether a payment is a Nature payment (B4/B5, C3) |
| 3 | **`independent_evidence_basis`** on every `existence` relationship | the only guard against circular qualification, and it is a sentence a coder can write to satisfy R13 without meaning it |
| 4 | **`support_type`** and **`revenue_source`** | a grant coded as earned revenue is a false economic claim (CM-43) |
| 5 | **`attribution.state`** and **`link_basis`** | the pilot's v2 coder produced three `attributable_to_specific_engine` values that all failed the v3 re-audit (CM-52) |
| 6 | **`payer_state`**, payer identity, `payment_object`, `payment_driver`, `payer_benefit` | "who pays" is a headline product claim; E2's stopping rule and CM-75's no-inference rule are both easy to breach |
| 7 | **`allocation_boundary`** on every designated allocation | P-07: decides whether a generalist vehicle enters the corpus at all |
| 8 | **`return_expectation`** where not `unresolved` | CM-39's forbidden inferences are the most natural inferences available |
| 9 | **evidence `linkage` and `confidence`** on every pointer | the 47-violation field; see §4 |
| 10 | **`deployment_class`** | decides whether a Payer may exist on the Leg (CM-40) |
| 11 | **negative findings** | a claim that something is *not* the case requires a protocol (CM-84), and source silence is never one |
| 12 | **`rejected_candidates`** dispositions and rejection rules | P-09 surfaces these publicly; the rule must support *"No distinct financing structure established."* and nothing stronger |
| 13 | **cross-level relationships under D4** | the v3 re-audit removed all of `F-116`'s; D4 is not generic look-through (CM-14) |
| 14 | **`object_boundary`** where a record splits or merges | D2 decides how many Objects exist and therefore every count |

Everything else — names, geographies, quantities, lifecycle dimensions, legacy lineage — is single-reader with batch sampling (§5).

---

## 4. The evidence-confidence audit

The single highest-yield check, because it is where the pilot actually failed.

**Per record, mechanically (G1 does this):** `record_level_only` caps confidence at `medium` (R8).

**Per record, by the second reader:**

- Does the `source_ref` point at something that can be opened? If not, linkage is `absent`, whatever the coder wrote.
- Does the cited source contain the specific fact, or only the record it came from? `explicit` linkage requires the former. This is the judgement the machine cannot make, and the pilot's 78% record-level-only share means the honest answer is usually `record_level_only`.
- Is `statement` right? `explicit_fact` means the source states it. If the coder reasoned to it, it is `analyst_interpretation` or `derived_classification`.
- Is `confidence: high` justified? It requires `explicit` linkage **and** a source that states the fact unambiguously. In the pilot, 8 of 176 pointers cleared that bar.

**Per batch (G3):** report the linkage and confidence distribution. A batch whose `explicit` share or `high` share departs sharply from the pilot's (16% explicit, 5% high) is investigated before promotion, in either direction — an unusually confident batch is the more likely error.

---

## 5. Sampling and drift

Second reading covers **100% of the §3 fields on 100% of records**. That is not sampling; it is the protocol.

Sampling applies to the remaining fields and to drift:

| Check | Rate | Trigger |
|---|---|---|
| Full re-encode by an independent reader, blind to the first | **1 in 10 records**, selected before the batch is coded | a material divergence on any §3 field escalates the whole batch to full re-review |
| Coder-vs-coder consistency on the same construct | each batch | two coders assigning different `revenue_source` to the same economic fact |
| Vocabulary first use | every occurrence | a value reaching first use is reviewed and recorded (CM-47) — the pilot leaves `non_return_public_funding`, two deployment classes and several revenue sources unexercised |
| Legacy field leakage | every batch, via R7 | a legacy classification reappearing outside `legacy_snapshot` |
| `unresolved` share per field | every batch | a field whose unresolved share drops sharply is the signature of a coder filling fields for completeness (CM-95) |

**Drift is expected to be downward in honesty, not upward.** The pressure at record 90 is to code faster and more confidently than at record 10. The 1-in-10 blind re-encode exists to make that visible.

---

## 6. Escalation

Four escalation classes. They go to different people and they are not interchangeable.

| Class | Definition | Goes to | Effect on migration |
|---|---|---|---|
| **Architectural contradiction** | the frozen model cannot represent an evidenced economic fact without distorting it | **Product HQ + Methodology** | migration **halts** for the affected construct; see §8 |
| **Methodological decision** | the Constitution does not settle a question that changes qualification, boundaries or permitted claims | **Methodology** | the record is coded `unresolved` and parked; migration continues |
| **Coding Manual gap** | the manual does not cover a case, or two rules point different ways | **Database & Schema** | the record is parked; the gap is recorded (CM-97), **not** patched in flight |
| **Evidence gap** | the source does not establish the fact | nobody — this is the normal case | the element is `unresolved` with its basis; migration continues |

Three standing rules:

1. **A coder never resolves an escalation in flight.** Frozen v1.0 changes through versioned change control only. A record parked pending a decision is better than a corpus quietly coded two different ways.
2. **An evidence gap is not an escalation.** It is the expected outcome, and treating it as a problem to be solved is how records get overstated. The pilot's 48 named unresolved items are the model working.
3. **The escalation is recorded on the record**, so that a later reader can see what was not decided and why.

---

## 7. What a completed batch is allowed to support

Before a batch is promoted to `database/source/`, G3 states in writing what it does and does not support. This is not ceremony: it is the point at which a count becomes publishable or does not.

**Permitted:** counts over the batch with the batch as an explicit denominator; the evidence-state distribution; named unresolved items; per-record findings with their bases.

**Not permitted, at any batch size short of the full corpus:**

- a qualified-structure count presented as a corpus or market figure;
- a proportion extrapolated from a batch to the corpus, or from the corpus to the Nature Finance market;
- any count derived from the pilot, which is a **deliberately adversarial selection** and represents nothing;
- a Mechanism count from `enabler_markets_register`, whose records are candidates only (P-08);
- an aggregation across `at_entry` and `at_delivery` boundaries (F11), or across projected and realised amounts (F8);
- a statement that the corpus is complete market coverage.

**Recorded once, deliberately, as its own migration finding with its own denominator:** how many of the 23 legacy `market_role: operator` records leave the Object population under P-05. This is the sixth pre-migration item from the v3 diff. It is a finding about the migrated corpus, never an extrapolation from the pilot's 3-of-4 operator result.

---

## 8. Halt conditions

Migration stops — not slows — on any of these. Stopping is cheap; a corpus coded two ways is not.

1. **An architectural contradiction is confirmed.** Coding of the affected construct halts pending Product HQ and Methodology. Under P-06 this does not authorise an in-flight model change and does not by itself authorise a further pilot.
2. **The blind re-encode diverges materially on a §3 field in two consecutive batches.** The coding is not reproducible, and more records will not fix it.
3. **The machine gate is bypassed, disabled or run with rules commented out.** Full stop, and every record staged since the last clean full-corpus run is re-gated.
4. **A legacy input is modified in place.** Both registers are immutable. Revert, re-import from source, and re-gate anything downstream.
5. **A published or product-facing artefact carries a claim from §7's not-permitted list.** Correct the claim before continuing to produce more of the data behind it.

---

## 9. Roles

| Role | Owns |
|---|---|
| **Coder** | the encoding, the bases, the escalations raised. Never the verdict (§2). |
| **Second reader** | the §3 fields, re-read against sources. Signs per field, not per record. |
| **Database & Schema lead** | G3, drift, vocabulary first use, batch promotion, the §7 statement |
| **Methodology** | methodological decisions; changes to the Constitution |
| **Product HQ** | architectural contradictions; changes to frozen v1.0; permitted public claims |

A coder may not second-read their own record, and the 1-in-10 blind re-encode is done by someone who has not seen the first encoding.

---

## 10. Per-record checklist

```
[ ] legacy record read in full; lineage recorded; legacy fields in legacy_snapshot only
[ ] object boundary decided under D2; splits and merges recorded with basis
[ ] B2.1 → B2.2 → B2.3 → B2.4 assessed in order, each with a basis, before any verdict
[ ] qualification NOT authored — derived
[ ] every existence relationship carries an independent_evidence_basis that stands alone
[ ] every designated allocation carries the P-07 boundary test, including a negative result
[ ] every evidence pointer: linkage honest, statement honest, confidence earned
[ ] unresolved written explicitly, never left as a null (CM-86b, P-09)
[ ] negative findings carry a verification protocol, or they are not negative findings
[ ] escalations recorded on the record, not resolved in flight
[ ] G1 clean on the batch file
[ ] G2 signed per §3 field by a second reader who re-read the sources
```
