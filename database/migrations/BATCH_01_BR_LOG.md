# Batch 1 — Blind Re-Encode (BR) execution log — `F-03`

```
STATUS: BR ARTEFACT — encoding complete, not compared with anything
```

**Record:** `F-03` — Rewilding Europe Capital
**Role:** BR (blind re-encoder), QA protocol v1.2 §5 / §9, Product Decision **P-11** §3
**Basis branch / commit:** `migration/batch-01-br-basis` @ `e8cc4ece63113dc8153ef8064351073993243b39`
**BR branch:** `migration/batch-01-br-f03`
**Encoding:** `database/staging/batch_01_br_f03.yaml`
**Date:** 2026-08-27

**Session identity (QA §9, recorded so a later reader can reconstruct which reads were independent):**
Claude (Cowork), configured model identifier `claude-opus-5`, session `01LDSv4ZsobjSzgi3LprLmCC`, operating in an
Anthropic cloud container with the operator's Obsidian vault and, from partway through the session, the local
`follow-the-money` clone mounted read/write. The session was started by the operator (René Schäfer) on 2026-08-27 and
carried out no Batch-1 work before this BR.

---

## 1. Information-barrier confirmation (handoff §5, per item)

Answered per item, as §5 requires. "No" means this session did not open the artefact and did not receive its content.

| Prohibited item | Exposed? |
|---|---|
| `database/staging/batch_01_fr1.yaml`, `database/migrations/BATCH_01_FR1_LOG.md` (first read) | **No** |
| `database/staging/batch_01_sr1.yaml` (second read) | **No** |
| `database/migrations/BATCH_01_RECONCILIATION.md`, `batch_01_reconciliation_register.yaml` | **No** |
| `database/migrations/BATCH_01_ADJUDICATION_PACKET.md` | **No** |
| `database/migrations/BATCH_01_ADJUDICATION_OUTCOME.md`, `batch_01_adjudication_register.yaml` | **No** |
| Branches `migration/batch-01-fr1`, `-sr1`, `-reconciliation`, `-adjudication` — checkout, diff, log or fetch | **No** |
| `database/staging/v1_pilot_reencoded.yaml`, `database/staging/v1_pilot_selection.md` | **No** |
| `database/audits/` (pilot audit and diff material) | **No** |
| Any Product HQ correspondence, briefing note, return document, session transcript, delivered git bundle or project-memory file carrying a Batch-1 encoding, disagreement, adjudication or disposition | **Partial — disclosed in full below** |

### 1.1 The partial answer, stated rather than smoothed

Three exposures fall under the last row. None of them carries an `F-03` encoding, an `F-03` verdict, an `F-03` Leg
count, an `F-03` figure or any analysis of disagreement about `F-03`. They are recorded here so that Product HQ, not
this session, decides whether the BR stands.

**(a) Automatic project-memory index injection.** The desktop client injects the project-memory index (`MEMORY.md`)
into the session context before the first turn. This was not an access decision. The index is a list of one-line
descriptions of memory files. From it this session involuntarily saw: that Batch-1 reconciliation and adjudication
artefacts exist; the commit identifiers `9d8ea51`, `6d56d33`, `e8cc4ec`, `9fe36a7`; the phrase "CM-09/R11 harmonised
as v1.1"; the phrase "F-03 as replacement BR"; and the phrase "BR stop at F-118".

Assessed against the handoff's own inputs, each of these is independently present in material this session was
*required* to read: the CM-09 / R11 harmonisation is registered as a general rule in `PRODUCT_DECISIONS.md` P-11 §2
and marked in place in the frozen model and manual, all of which are §3 allowed inputs; `F-03` as the replacement
blind re-encode sample is stated in the handoff §0, in QA §5 and in P-11 §3; and the identity of the withdrawn sample
is recoverable from handoff §0 read against the frozen model, which states that record's disposition and Leg count
outright. The exposure therefore adds nothing to what the mandatory inputs already supply, and adds nothing whatever
about `F-03`'s economics, relationships or assessment.

**Mitigation applied:** none of the Batch-1 project-memory topic files was opened — not the reconciliation file, not
the adjudication file, not the FR-1 or SR-1 files, not the migration-batch file, not the V1 pilot file. Only two
memory files were read, both about output conventions and neither about Batch-1 content.

**(b) Filenames in a directory listing.** Listing the operator's project folder while locating the repository exposed
the file *names* `Batch1_FR1_Return_Product_HQ.md`, `Batch1_Reconciliation_Record.md`,
`Batch1_Reconciliation_Return_Product_HQ.md`, `Batch1_Adjudication_Packet_Rene.md` and
`Batch1_Adjudication_Return_Product_HQ.md`. None was opened.

**(c) One URL-pattern grep.** While searching for the repository's remote address, a single `grep` restricted to the
token pattern `(https://github.com/|git@github.com:)<owner>/<repo>` ran across that folder, including the files named
in (b). It returned zero matches; no content from those files was surfaced. Separately, `git bundle list-heads` on a
delivered bundle returned two ref names and their tip hashes and nothing else.

### 1.2 Handling of the basis itself

The local clone had `migration/batch-01-fr1` checked out in its working tree. No file was read from that working tree.
The BR basis was extracted as a single-ref bundle (`git bundle create <file> migration/batch-01-br-basis`) and cloned
`--single-branch`, so the working repository used for this BR contains exactly one branch ref and no prohibited ref.
Reading was then done from a `git archive` export of the §3 allowed paths only, per the handoff's §2 recommendation,
so that the prohibited paths present on the basis commit (`database/staging/v1_pilot_*`, `database/audits/`) were not
in the directory this session worked in.

### 1.3 Position taken

The handoff's Product-HQ-issued stop trigger is exposure to "any prohibited `F-03` outcome or prior encoding", and the
§5 project-memory instruction is "do not open the Batch-1 topic files". Neither was breached. The catch-all clause in
§5 is engaged at index level by (a), which is why it is reported as partial rather than as "no". This session did not
treat the question as its own to settle and did not continue on the basis that it would ignore what it had read: it
recorded the exposure, checked that every element of it is independently mandatory reading, and proceeded on the
operator's instruction. **If Product HQ judges (a) disqualifying, the correct treatment is §8.6 — this BR is void and
is redone by a clean session started without project-memory injection, not repaired.**

**Recommendation, so the question does not recur:** a BR session should be started with project memory disabled for
the project, and the BR basis should be delivered as a self-contained, single-ref bundle. Both are cheap; both remove
a judgement call from the reader.

---

## 2. Source recovery (handoff §4, per source line)

Manifest entry: `BATCH_01_SOURCE_ACCESS_MANIFEST.md` v1.1 §3, `F-03` — two legacy citations. The manifest was used as
an access aid only. Every source below was opened by this session.

### 2.1 Manifest source lines

| # | Legacy citation | Attempted | Recovered | Result |
|---|---|---|---|---|
| 1 | `EIB Projektdatenbank FP20150607 (eib.org)` | EIB public project database, searched by project number `20150607` | **Yes** — `https://www.eib.org/en/projects/pipelines/all/20150607`, retrieved 2026-08-27 | Full project record: promoter, status `Signed`, signature date 07/04/2017, EIB finance amount EUR 2,000,000, total cost EUR 14,000,000, description, environmental aspects, procurement. The manifest's declared status was `publisher_named` + project ID; the artefact resolved directly from the ID. The manifest's recorded limitation ("whether it also documents downstream lending is unknown until opened") resolves as: it does not — the entry documents the EIB facility only. |
| 2 | `Rewilding Europe Capital Seite (rewildingeurope.com/rewilding-europe-capital/)` | Direct address | **Yes** — retrieved 2026-08-27 | Instrument mechanics (maximum 100,000 euros, 2–6% interest, maximum 8-year repayment), cumulative disbursement 2.3 million euros, 22 loans provided, 152 businesses supported, and the funder sentence naming the EIB and the Dutch Postcode Lottery. |

### 2.2 Fallback route attempted and refused

The manifest's **standing fallback** (a `web.archive.org` snapshot at or near the legacy retrieval date, here
2026-06-10) was attempted for source 2, which the manifest flags as self-published and changing over time. The request
was refused at this session's egress proxy (HTTP 403). No alternative retrieval method was used, and no archived state
is asserted.

**Consequence, recorded rather than worked around:** source 2 is cited at its live state on 2026-08-27, not at a
stable snapshot. Its evidence pointer is capped at `medium` confidence for that reason. The difference between the
legacy register's `~€2,4M` at 2026-06-10 and the page's `2.3 million euros disbursed` at 2026-08-27 therefore cannot
be characterised — as a page revision, a definitional change or a legacy transcription difference — and no attempt was
made to characterise it. The legacy register is not a source (manifest rule 1.5) and was not used to settle it.

### 2.3 Sources reached outside the manifest (handoff §4.5)

Permitted where reached honestly from the record's own evidence trail. How each was found is recorded; none came from
a prior encoding, anyone's notes, or any §5 document.

| Source | How reached | What it added |
|---|---|---|
| EIB press release 2017-102, "Bank On Nature: First loan agreement backed by Natural Capital Financing Facility signed in Brussels", 11/04/2017 | The EIB's own publication for the signature of project 20150607, reached from the EIB site while recovering source 1 | "The EUR 6 million loan agreement with Rewilding Europe Capital"; NCFF as an EIB/European Commission partnership providing loans "backed by an EU guarantee"; target sectors; the Natura 2000 site count; the jobs target |
| EIB, "Interest payments in wild horses", 09/08/2017 | EIB site, same operation | "the European Investment Bank just lent them EUR 6 million"; "the EIB loan to Rewilding Europe Capital is still expected to be repaid in euros" |
| EIB news, "New Rewilding Europe Capital loans to enable transformative rewilding projects in Finland and Portugal", 11/01/2019 | EIB site, same operation | The facility/tranche characterisation ("approved a 6 millon euro loan facility … agreeing a 2 million euro loan under this facility in April 2017"); the named Snowchange loan of 75,000 euros for the purchase and conservation of the Linnunsuo wetland; two named borrowers |

### 2.4 Attempted and not recovered

| Artefact | Attempt | Outcome |
|---|---|---|
| Environmental and Social Completion Sheet (ESCS, 30/12/2025) listed as a related document on the project page | Located a candidate PDF in the EIB attachments register via search and opened it | **Wrong document** — it is the ESCS for project 2018-0067, a Polish motorway. The correct ESCS and ESDS for 20150607 were not located from the project page, which lists them without resolvable links in the retrieved rendering. Not substituted, not inferred. |
| Archive snapshot of source 2 at 2026-06-10 | `web.archive.org` | Refused at the egress proxy (HTTP 403) |
| Loan terms of the EIB facility (rate, tenor, security, guarantee attachment) | Sought in all five recovered sources | **Not established.** No recovered source states them. `return_expectation` is `unresolved` in consequence; `concessional` was not inferred from the lender being a development bank (CM-39). |
| Any counterparty or transaction documentation | Sought | None exists among the cited sources, consistent with the manifest §5 statement that no route to counterparty or transaction documentation is named on any Batch-1 record |

### 2.5 Evidence limitations that bear on the encoding

1. **The two authoritative figures do not reconcile cleanly.** The EIB project database records EUR 2,000,000 as the
   EIB finance amount for the signed operation; two EIB publications from 2017 describe EUR 6 million as the loan
   agreed and lent; a third EIB item from 2019 describes EUR 6 million as an approved facility under which EUR 2
   million was agreed in April 2017. The 2019 reading would reconcile them, but adopting it means preferring one EIB
   publication over two others. Under P-11 §1 distinction 7 the canonical amount stays unresolved and all four
   statements are preserved verbatim on the record.
2. **The operator's page is undated and mutable**, and the archive route is unavailable in this session.
3. **Nothing below the facility is documented at transaction level** except the single Snowchange loan.
4. **Whether Rewilding Europe Capital has separate legal personality is not established.** The EIB names it as
   promoter and "a special purpose financial intermediary"; its own page calls it a facility of Rewilding Europe.
   Recorded as unresolved; no vehicle or SPV invented (P-11 §1 distinction 1).

---

## 3. Assessment of the fourteen mandatory judgement areas (QA §3)

Signed **per area**. "Signed" here means: this reader assessed the area from the sources it recovered itself, and the
value on the record is the value it reached. No area was assessed against, or adjusted toward, any other reader's
output, because none was seen.

**1 — Each B2 condition state and basis.** B2.1 `met` (an identifiable Vehicle: a facility with its own capital and
stated instrument mechanics). B2.2 `met` (a signed capital relationship, evidenced deployments, and a contractual
term). B2.3 `unresolved` (no `existence` relationship evidenced; the remaining B7 allocation path turns on an
unsettled methodological question — ESC-BR-F03-01). B2.4 `met`, assessed independently and written so that it asserts
only that the Object is on the receiving, organising or intermediation side of the relationships evidenced on it, and
nothing about whether any of them qualifies. Verdict `unresolved`, derived. Conditions were assessed in order and the
verdict was not formed in advance. — *signed*

**2 — `nature_relationship` on every Leg.** Seven Legs: `none` on F-03-L1, L2, L3, L5, L7; `terms` on F-03-L6;
`unclear` on F-03-L4. No Leg carries `existence`. The reasoning that matters is on L5: the facility's revenue is
`credit_service`, and the borrowers' tourism, forestry, fisheries and nature-product sales are below the Object
boundary (CM-13) and are conventional revenue in any event (B4). The legacy register's `flow: SME-Umsätze` is the
look-through CM-13 forbids and was not carried forward. L4 is `unclear` and not `existence` because B2.3 is
unresolved (CM-33). — *signed*

**3 — `independent_evidence_basis` on every `existence` relationship.** Not engaged: there are no `existence`
relationships. Recorded as a genuine nil, not as an omission. — *signed*

**4 — `support_type` and `revenue_source`.** One `economic_support` entry: `earned_revenue_or_payment` /
`credit_service`, supported by F-03-L5. The EIB relationship is repayable debt and was therefore not typed as
`non_return_public_funding`; the Dutch Postcode Lottery's support has no established form and was therefore not typed
as `philanthropic_grant` — typing it would have been the inference CM-43 exists to prevent. No Object-level support
was authored without a supporting relationship (CM-48). — *signed*

**5 — `attribution.state` and `link_basis`.** `unresolved` / `not_established`. Only one revenue source is observed,
and "no other engine evidenced" is not "no other engine exists" (CM-52). `supported_by_general_vehicle_economics` was
considered and not used, because the vehicle's own economics are themselves only partly established — an unquantified
second funder and no evidence of revenue actually received. — *signed*

**6 — `payer_state`, payer identity, `payment_object`, `payment_driver`, `payer_benefit`.** No Payer is identified
anywhere on this record, and none was invented (P-11 §1 distinction 6). Payer blocks sit only where the model admits
them: `not_applicable` on the `terms` Leg (F-03-L6, mandatory under C4/R3) and `not_applicable` on the identified
deployment (F-03-L4, an ordinary return-seeking deployment under CM-40, written explicitly rather than omitted). No
payer block on any `none` relationship (R3). `payment_object`, `payment_driver` and `payer_benefit` are not engaged,
because no Nature payment is evidenced; they are not filled for completeness (CM-95), and `payer_benefit` in
particular is never inferred (CM-75). — *signed*

**7 — `allocation_boundary` on every designated allocation.** No `designated_allocation` is recorded, deliberately,
and the reason is on the record: writing one would answer the antecedent question of whether a dedicated Nature
lending mandate is a B7 allocation at all, which is the open CM-28a issue owned by Methodology and which QA §6
standing rule 1 forbids resolving in flight. An observation is held for whoever decides it — no narrower financing
boundary below the facility appears identifiable, because the sub-loans have no capital of their own and no separate
financing counterparty (CM-28b) — recorded as an observation and not coded as a value, so that the P-07 test is still
owed if the antecedent question is answered yes. — *signed*

**8 — `return_expectation` where not `unresolved`.** Both `capital_in` Legs are `unresolved`. No loan terms were
recovered. The forbidden inferences were available and were declined: the lender is a development bank, the facility
is described as providing "concessional loans" *to its borrowers*, and neither fact establishes the expectation on
the capital coming *in* (CM-39). — *signed*

**9 — Evidence `linkage` and `confidence` on every pointer.** Five pointers, all `explicit` linkage — every one
points at a page or release this session opened, and each names the specific fact it supports. Three `high`
(the EIB project database entry, the EIB press release, the EIB news item — institutional publications stating the
facts unambiguously), two `medium` (the operator's self-published and undated page, whose stable archive citation
could not be retrieved; and the EIB editorial story, whose figures are stated without the project record's precision).
No `record_level_only` pointer and therefore no R8 exposure. No confidence was raised because a classification looked
obvious (CM-89). — *signed*

**10 — `deployment_class`.** Both deployments are `ordinary_return_seeking_deployment`, on evidenced instrument
mechanics (2–6% interest, maximum 8-year repayment term), and both therefore carry `not_applicable` for Payer
(CM-40). Neither is `non_return_capital_funding_qualifying_activity`: that class would put a Payer on the Leg, and
nothing in the evidence makes REC a payer for a Nature outcome rather than a lender. — *signed*

**11 — Negative findings.** None recorded, and that is the finding. Nothing on this record is asserted not to be the
case. The absence of a Nature payment, of loan terms, of evidence of repayment received and of the Dutch Postcode
Lottery's contribution is `unresolved` throughout. Source silence was not converted into `none` (CM-83), and no
verification protocol was run that would have supported a negative finding (CM-84). — *signed*

**12 — `rejected_candidates` dispositions and rejection rules.** Not engaged. `F-03` produces one Object and no
rejected candidate. Rewilding Europe, the operating foundation, is retained as an Entity in the ordinary way and was
not tested as a candidate Object, because this record's candidate is the facility, not the foundation (CM-01,
CM-01a). — *signed*

**13 — Cross-level relationships under D4.** None created, and the temptation is recorded rather than hidden. Two
cross-level facts were available and both were declined: the EU guarantee and the European Commission's LIFE funding
sit at the NCFF level above this Object, and no recovered source establishes an evidenced cross-level contractual
reference that would let the analysis travel upward; the borrowers' operating economics sit below it, and CM-13 stops
the analysis there. Both are recorded as `cross_level_observations` so a later reader can see what was considered and
declined (CM-14). — *signed*

**14 — `object_boundary` where a record splits or merges.** Neither. One legacy record, one Object, placed at the
facility, where the external counterparties transact (D2, CM-12). The individual sub-loans were tested as candidate
narrower structures and are not: no capital of their own, no separate financing counterparty (CM-28b). The boundary
statement is on the record. — *signed*

---

## 4. Escalations (QA §6) and Coding Manual gaps (CM-97)

Neither is resolved in flight.

**ESC-BR-F03-01 — Methodological decision → Methodology.** Does a dedicated Nature lending mandate — a facility whose
whole capital is designated to lending to third-party operating businesses selected for biodiversity restoration,
with biodiversity indicators required in the contractual frameworks of the underlying investments — constitute a B7
designated allocation that itself satisfies the object-of-payment condition, or is it a B3 thematic investment tilt
that does not qualify on its own? B7 admits qualification through an allocation "where the allocation itself satisfies
the object-of-payment condition"; B3 excludes thematic investment tilts; and the Coding Manual already carries the
same question as an open UMI against CM-28a. This record does not settle it in either direction, which is why it is
escalated rather than decided: the evidence about what is financed is better than nothing — one loan's stated object
is a named wetland's purchase and conservation — and short of complete. *Effect:* B2.3 `unresolved`; the record is
parked on this point; migration continues.

**ESC-BR-F03-02 — Coding Manual gap → Database & Schema (CM-97).** The monetary `economic_type` vocabulary has no
value for an approved-but-undrawn facility ceiling. `capital_target` is a target raise; `expected_financing` is an
expectation of financing; neither describes a lender's approved committed facility of which a smaller amount has been
drawn. On this record the point is moot, because the amount is unresolved for an independent reason, but the gap
would bite where a ceiling and a drawn amount were not in dispute. Recorded, not patched.

**Not escalated, and recorded as the normal case (QA §6, standing rule 2):** every other gap on this record is an
evidence gap. There are nine of them and they are listed on the record under `unresolved`.

---

## 5. G1 result

```
python3 database/schema/v1_migration_gate.py database/staging/batch_01_br_f03.yaml
gate: database/staging/batch_01_br_f03.yaml
objects: 1   rejected/entity-only: 0   entities: 5   legs: 7   evidence pointers: 5

0 violations of implemented validation rules.
exit 0
```

Clean on the first run; no corrections were required, mechanical or otherwise. Stated in the only permitted phrasing
(CM-93): **0 violations of implemented validation rules.** This is not evidence that the Coding Manual was followed
and it is not a quality claim.

---

## 6. Research Economics (QA §11)

Observed wall-clock elapsed time, logged as it was spent, from machine timestamps recorded during the run. No
monetary rate. No extrapolation.

| Measure | Minutes |
|---|---|
| Reading the allowed inputs (handoff, manifest, legacy record, frozen model, Coding Manual, QA protocol, Product Decisions, gate) | ~1.5 |
| Source recovery (locating, opening and reading sources; including the refused archive route and the wrong-document ESCS) | ~6.5 |
| Encoding | ~3.3 |
| G1 correction | 0 |
| **Total BR blind-re-encode time** | **~11.3** |

**Recorded separately, and not attributed to the record:** approximately 15 minutes of wall clock across two turns
were spent on basis access before the BR could start. The Blind Reader basis had been delivered to the operator's
vault only as incremental bundles whose prerequisite commits were absent, there was no clone inside the connected
folders, and no repository remote address was recorded anywhere in the vault. The run was stopped and escalated; the
operator then granted access to the local clone, from which a single-ref bundle was exported. This is the kind of
ugly case QA §11 rule 3 asks to be recorded rather than smoothed.

**The measurement caveat that matters more than the numbers.** These are elapsed minutes of a model session. They are
not human reviewer minutes and they are not comparable to the 75–105 hour estimate the protocol declines to treat as a
run rate. What this record measures usefully is the *shape* of the cost, not its size: source recovery took roughly
twice the encoding time, and the dominant cost inside it was not reading the two manifest sources — both resolved
directly — but establishing that four institutional statements about the same loan do not reconcile, and pursuing
three artefacts that were refused, wrong or absent. That is consistent with the protocol's prediction that source
recovery, not encoding, is where the time goes.

**Record parked because evidence could not be recovered:** no. The record is complete as an encoding, with B2.3
parked on a methodological question rather than on missing evidence.

---

## 7. What this artefact is not

- It is **not** compared with FR-1, SR-1, the reconciliation, any adjudication, or any pilot encoding. None was seen.
- It is **not** a verification, an audit or a review of anyone's work.
- It is **not** canonical data, and it does not promote `F-03` to `database/source/`.
- No G3 was performed. No Batch-2 work was performed. No corpus-level claim is made, and nothing here is
  extrapolated from `F-03` or from Batch 1.

The comparison of this encoding against the batch's is not this reader's and was not performed. Product HQ routes it.
