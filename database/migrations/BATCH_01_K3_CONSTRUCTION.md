# Batch 1 — construction of the adjudicated encoding (K-3 / gate G3-7)

**Authority:** P-13 (Product HQ decision on K-3, 2026-08-27).
**Artefact produced:** `database/staging/batch_01_adjudicated.yaml` — the **Batch-1 adjudicated encoding
(partial)**. It is not canonical, is not promoted, and has not passed the governance step that would make
it either.
**Information state of the producing session:** post-reconciliation + post-accepted-adjudication +
**pre-blind-reader-comparison**. No Blind Reader output was used, consulted or inferred from in constructing
any record in the file. The one record where this session could not credibly assert that condition is held
out — see §5.

---

## 1. What was constructed from

| Input | Ref |
|---|---|
| FR-1 independent read | `database/staging/batch_01_fr1.yaml` @ `212c80d` |
| SR-1 independent read | `database/staging/batch_01_sr1.yaml` @ `9d8ea51` |
| Reconciliation record and disagreement register | `6d56d33` |
| Adjudication outcome and register | `9fe36a7` |
| Decisions in force | `governance/PRODUCT_DECISIONS.md` P-01…P-13; frozen model v1.1; frozen manual v1.1 |

Not used: the Blind Reader encoding or log; any new source research; any pilot encoding. No frozen
architecture, controlled vocabulary or gate rule was changed. **No reader output was modified** —
`batch_01_fr1.yaml` and `batch_01_sr1.yaml` remain byte-identical to their own branches, verified by object
hash.

## 2. The construction rule, and why the result looks the way it does

For every element the accepted value was determined in this order:

1. **exact agreement** between the two reads → that value;
2. **non-material difference** recorded as reconciled → the resolution the reconciliation recorded;
3. **material disagreement adjudicated** → the reading the human adjudicator adopted;
4. **material disagreement open, deferred or parked** → nothing is written, and the record is held out (§5).

**Neither reader is canonical by default, and neither was treated as such.** On every material disagreement
touching the four encoded Objects the adjudicator adopted FR-1's reading — A-1 on `F-37`, A-2 and A-6 on
`F-121`, A-3 on `F-37`, `F-121` and `F-128`, A-5 on `F-108`. The accepted content therefore **coincides**
with FR-1's on these records. That is the arithmetic of six adjudications that all went one way, not a
preference. Independent confirmation that the result is the accepted state rather than a copy: the B2
vectors and derived verdicts produced by the file match `BATCH_01_ADJUDICATION_OUTCOME.md` §5's
post-adjudication table exactly, element for element.

| Record | B2 vector in the file | Derived verdict | Adjudication outcome §5 |
|---|---|---|---|
| `F-37` | met / met / met / unresolved | unresolved | matches |
| `F-108` | met / unresolved / unresolved / unresolved | unresolved | matches |
| `F-121` | met / met / met / met | qualifies | matches |
| `F-128` | met / met / met / met | qualifies | matches |
| `F-118` | rejected candidate, `rejected_no_entity_retained`, zero Legs | rejected | matches |

Basis prose is carried verbatim from the adopted reading. First-person references inside it are FR-1's and
are not rewritten, because editing a basis to change its voice would change an evidence statement.

## 3. The two places where something other than a straight adoption happened

**3.1 `F-37` investor-return attribution — a consequential application, flagged.** The two reads differ:
`unresolved` / `not_established` against `supported_by_general_vehicle_economics` / `instrument_mechanics`.
No register entry adjudicates this element directly. It is nevertheless disposed of by A-1: SR-1's
attribution basis rests on "two evidenced revenue relationships … both accrue to the same fund entity", and
A-1 is precisely the decision that the manager is not established as the Object's own entity — the
adjudication outcome states for `F-37` that "SR-1's `EN-BTG-TIG` is not adopted" and that the recipient-side
Leg endpoints stay unknown. With its premise not adopted, SR-1's value has no remaining support and the
adopted reading's `unresolved` stands. **This is recorded as a consequential application of A-1 and is
flagged in the file for G3 confirmation, not asserted as an independent decision.** If Product HQ or G3
reads A-1 more narrowly, this element reopens and nothing else in the record moves.

The same record's `qualifying_payment_state` follows by strict derivation, not by choice: it is derived from
`b2_4`, which A-1 sets to unresolved.

**3.2 `F-118` — one stale process note corrected.** The adopted reading's `source_recovery_note` opened
"This is the Batch-1 blind re-encode record." That was true when FR-1 wrote it and is no longer true: the
sample was withdrawn under P-11 §3 and is now `F-03`. Shipping the sentence unchanged in a new artefact
would ship a false statement. The clause is removed and the correction is recorded in the record itself as
`process_note_superseded`. **Nothing about the encoding of this candidate changes** — disposition,
rejection rule, rejection basis, negative findings and B2 assessment at rejection are byte-identical to the
adopted reading.

## 4. What is in the file

Four Objects (`F-37`, `F-108`, `F-121`, `F-128`), one rejected candidate (`F-118`), nine Legs, seven
entities, 43 evidence pointers. Five records are held out. The file is a **partial** batch encoding and is
labelled as such in its own header; it is not a denominator for anything and supports no count.

## 5. What is held out, and why

Absence from the file is never an encoding, a disposition or a verdict. Each hold-out is a governance state,
not an evidence gap.

| Record | Class | Blocking owner |
|---|---|---|
| `F-03` | information state of this integration owner | Product HQ — designate a clean integration session |
| `F-10` | open adjudication item K-2 | Product HQ |
| `F-73` | open adjudication item K-1 | Product HQ |
| `F-114` | parked pending Methodology CM-02 / CM-69; MD-7 deferred; incomplete second read | Methodology |
| `F-134` | parked pending Methodology CM-28a; MD-8 deferred | Methodology |

**`F-03`.** The session acting as integration owner had already read the Blind Reader return in full,
including its encoding summary, in an earlier turn of the same conversation — an involuntary consequence of
this run following the comparison-readiness run. P-13 requires the adjudicated encoding to be constructed in
isolation from the Blind Reader result, and QA §9's controlling principle is that a session which has seen a
prohibited item does not become eligible by being told to ignore it. Producing `F-03` here would make the
later comparison uninterpretable: agreement could not be distinguished from contamination, and the one
measurement the blind re-encode exists to produce would be destroyed to save one record's work. Nothing else
about `F-03` is open — it was reconciled and its single adjudication item was disposed of by A-6.

**Post-review governance (P-14.2, 2026-08-28).** Product HQ subsequently designated the independently
constructed clean PRE-BR artefact as the governed K-3 `F-03` encoding and required it to remain separate from
the BR encoding, the comparison findings and any later canonical encoding. This does not alter this file's
historical statement about why this particular integration session held `F-03` out. See
`BATCH_01_POST_F03_GOVERNANCE.md` §2 for the four-state provenance register and payload-location status. A's
unchanged external artefacts were later archived by an explicitly labelled archival-registration
commit; C's original durable payload remains unavailable and was not reconstructed. No `F-03` data is reconstructed
here.

**`F-10` and `F-73` — and a structural finding.** Both are held out because the open decision cannot be
represented. The frozen schema has **no value meaning "adjudication pending"**: B2 condition states are
`met` / `not_met` / `unresolved`, and `ATTRIBUTION_STATES` offers no such value either. Writing the record at
all therefore requires writing one of the two contested values, which decides K-1 or K-2 silently. Recorded
as **FU-03**; not patched in flight.

**`F-114` and `F-134`.** Both are parked on Methodology and both carry a *deferred* material disagreement —
MD-7 and MD-8 — which is undecided, not resolved. On `F-114` the disputed element is the revenue Legs
themselves, and the record has not had a complete second read (SR-1 declared two of three revenue Legs not
fully drafted), so those elements have no reconciled status at all. On `F-134` the disputed element is
whether an `economic_support` block exists; recording one adopts SR-1, omitting one adopts FR-1, and there
is no third representation. Gate G3-4 already contemplates G3 running "on eight records with two parked",
which is the same treatment applied here.

## 6. Findings recorded, not decided

**Mandatory-input disclosure, batch-wide.** Eight of the ten authorised records are named in the frozen
Minimum V1 Model or Coding Manual, and for several the frozen text states judgement values outright. Only
`F-03` and `F-73` are named nowhere in either. Where the two reads agree on an element the frozen text
already states, that agreement is explained by shared disclosure at least as well as by independent
reproduction. QA §5 requires an agreement rate near 100% to be investigated rather than celebrated, and this
is the mechanism that would produce one. It is the same defect class that withdrew the original blind
re-encode sample, found on further records. Carried to G3 and reported to Product HQ; not decided here.

The specific case of `F-10` is set out in `BATCH_01_K1_K2_DECISION_PACKET.md` §K-2, because there the frozen
manual states the contested attribution value itself, which makes K-2 dependent on K-7.

**Subsequent operational disposition (2026-08-28):** P-17 supersedes the prior CM-53 worked-case outcome and
K-2 is operationally closed. F-10's variable coupon is
`attributable_to_specific_engine` / `instrument_mechanics` / `carbon_payment`, limited to evidenced economic
support by the CRU engine. See `BATCH_01_P17_OPERATIONAL_ADJUDICATION.md`. This does not retroactively rewrite
the historical partial K-3 construction, run G3 or promote F-10; the later clean full Batch-1 construction must
consume the operational adjudication.

## 7. Gate

```
python3 database/schema/v1_migration_gate.py database/staging/batch_01_adjudicated.yaml
  objects: 4   rejected/entity-only: 1   entities: 7   legs: 9   evidence pointers: 43
  0 violations of implemented validation rules.   exit 0
```

Clean on the first run. Stated in the only permitted phrasing (CM-93): the gate is a floor, not a warrant —
not evidence that the Coding Manual was followed, and not a quality claim. `v1_migration_gate.py` is
unmodified (object `620cb19`, identical on every Batch-1 branch); no rule was bypassed, disabled or
partially run.

## 8. What this artefact is not

- Not canonical, not promoted, not the completed Batch-1 record of encoding. Half the batch is held out.
- Not the counterpart of the `F-03` Blind Reader comparison. That counterpart is `F-03`'s adjudicated
  encoding, which does not exist and cannot be produced by this session.
- Not a basis for any count, proportion, prevalence figure or extrapolation, at any denominator.

## 9. Full Batch-1 construction update — 2026-08-28

**Status:** complete staging construction; validator clean; not promoted; G3 not run.

The later authorised construction at
`database/staging/batch_01_adjudicated.yaml` supersedes this log's historical partial-file description for
the current staging state. It consumes the governed F-03 state D, P-16, P-17 and PH-F114-1/2 without
rewriting the historical reader files or the earlier adjudication records. All ten authorised records are
now represented: nine Objects and the rejected F-118 candidate.

### 9.1 Construction dispositions

| Item | Classification | Construction disposition |
|---|---|---|
| F-03 provenance and strict Vehicle result | resolved during construction | Governed state D copied as the sole F-03 payload; A/B declared immutable and not modified; B identified only as provenance; C not reconstructed. B2.3, B2.4 and qualification remain unresolved. |
| F-10 K-2 / P-17 | resolved during construction | Variable `outcome_linked_payment` is separately represented as `attributable_to_specific_engine` / `instrument_mechanics` / `carbon_payment`, with the basis bounded to economic support. Fixed `coupon` remains separately `supported_by_general_vehicle_economics` / `instrument_mechanics`; CRU receipt and investor return Legs remain distinct. |
| F-73 K-1 / P-16 | resolved during construction | `vehicle_entity: null`; F-73-L3 B2.3 path retained; B2.4 and qualification corrected to unresolved; historical B2.4 `met` not carried. |
| F-114 PH-F114-1/2 | resolved during construction | Three separate Petrobras-to-supplier prospective existence relationships represented; B2.2/B2.3 met, B1/B2.1 and B2.4 unresolved, qualification unresolved. Payer scope and unknown fields are bounded exactly as adjudicated. |
| F-37 Vehicle entity and Investor Return | empirical unresolved but representation-valid | Manager is not substituted for Vehicle entity; return form and attribution remain unresolved because no capital-return relationship is established. |
| F-108 relationship and Vehicle path | empirical unresolved but representation-valid | B2.2/B2.3/B2.4 remain unresolved; the operating-company GBP 25m is not attributed to the fund. |
| F-118 Object candidacy | empirical unresolved but representation-valid | Candidate remains rejected under B1/B3 with no manufactured Object or Legs. |
| F-121 payer/return separation | resolved during construction | Qualifying WWF France structure retained; mécénat receipt remains separate from affirmative `no_financial_return` / `not_applicable`. |
| F-128 P-14/P-07 path | resolved during construction | Valid designated-allocation path, TPUT entity, directional evidence and P-16 pass retained; no unit-holder return or return attribution manufactured. |
| F-134 entity/allocation/return | empirical unresolved but representation-valid | Vehicle entity, B2.3 allocation route, B2.4 and Investor Return remain unresolved; no thematic mandate is converted into a designated allocation. |
| Evidence-linkage/confidence distribution and reader-pointer differences | G3-only consistency check | Retained for G3; no corpus-quality conclusion is made during construction. |
| Cross-record entity identity and endpoint normalisation | G3-only consistency check | Full-file references resolve and the validator is clean; substantive consistency review remains G3 work. |
| Cross-record amount/quantity and lifecycle consistency | G3-only consistency check | Construction preserves adjudicated figures, prospective states and unresolved conflicts; comparative QA remains G3 work. |
| Any future change to P-15/P-16/P-17 semantics or the schema | Methodology decision | None is required by this construction and none was made. |
| Promotion readiness decision after G3 | Product HQ decision | Construction does not authorise promotion. |

### 9.2 Validator result

```text
python3 database/schema/v1_migration_gate.py database/staging/batch_01_adjudicated.yaml
objects: 9   rejected/entity-only: 1   entities: 26   legs: 31   evidence pointers: 99
0 violations of implemented validation rules.
```

Per CM-93, this is a floor and not evidence that the Coding Manual was followed or a quality claim.

### 9.3 Contradictions and representation problems

None found. Every authoritative adjudication is representable in the frozen model and the approved
P-16/P-17 validator. Remaining unknowns are empirical unresolved states or expressly deferred G3 checks;
they are not silently converted into negative findings or positive qualification claims.
