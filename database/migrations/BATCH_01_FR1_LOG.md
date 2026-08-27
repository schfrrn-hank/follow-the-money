# Batch 1 — FR-1 log

```
STATUS: FR OUTPUT — non-canonical
```

**Version:** 2026-08-26
**Role:** FR — first reader / coder (QA protocol v1.1 §9)
**Authority:** Product HQ, Batch-1 FR-1 start authorisation, 2026-08-26, on the pre-start gate commit `6cd8592`
**Batch:** `F-03`, `F-10`, `F-37`, `F-73`, `F-108`, `F-114`, `F-118`, `F-121`, `F-128`, `F-134`
**Output:** `database/staging/batch_01_fr1.yaml`
**Session:** Claude (Cowork) remote session, configured model `claude-opus-5`, 2026-08-26

This log records what FR-1 did, what it could not reach, and where it expects to be wrong. It is
not a second reading and it does not state a corpus-level conclusion.

---

## 1. Scope of this session

FR-1 only. No SR-1, no BR-1, no adjudication, no G3. G1 was run because the QA protocol makes it
part of FR's own output path; its result is reported below with the phrasing CM-93 fixes.

---

## 2. Information barrier — declaration, including the part that leaked

**Not opened, for any Batch-1 record:** `database/staging/v1_pilot_reencoded.yaml`;
`database/staging/v1_pilot_selection.md`; `database/audits/v1_pilot_findings.md`;
`database/audits/v1_pilot_v2_diff.md`; `database/audits/v1_pilot_v3_diff.md`;
`database/audits/v1_legacy_profile.md`; `database/audits/v1_legacy_field_disposition.md`;
`database/audits/v1_enabler_register_import.md`; the pilot-era candidate schema documents on
branches `v3` and `data/v1-minimum-model`; and the two project-note files
`V1_Pilot_Decision_Request_Product_HQ.md` and `V1_Pilot_Handover_Database_Schema.md` in the
Obsidian project folder. No prior FR, SR or BR output exists for this batch, this being the first
read.

**Opened, as permitted:** Product Brief v1.3 FINAL; Methodological Constitution v1.2 FINAL;
`governance/PRODUCT_DECISIONS.md`; `MINIMUM_V1_MODEL_v1.0.md`; `V1_CODING_MANUAL_v1.0.md`;
`V1_MIGRATION_QA_PROTOCOL.md` v1.1; `V1_MIGRATION_PLAN.md`; `BATCH_01_SOURCE_ACCESS_MANIFEST.md`;
`v1_migration_gate.py`; the ten records in `database/legacy/nature_funds_register.yaml.md`; and the
sources FR-1 recovered itself.

**Residual exposure, declared rather than hidden.** The barrier cannot be complete, and pretending
otherwise would be worse than saying so.

1. **The frozen documents carry pilot encodings of seven Batch-1 records as worked examples.**
   `MINIMUM_V1_MODEL_v1.0.md` and `V1_CODING_MANUAL_v1.0.md` are mandatory FR inputs and between
   them state prior coding outcomes for `F-10` (time-basis phases, the F11 at_entry/at_delivery
   chain, the split of fixed and variable coupon attribution), `F-37` (named as the pilot's only
   substantive positive attribution, with "timber + carbon" as its economic support), `F-108`
   (`unknown` plus two `asserted_classes`; failure at B2.2), `F-114` (`object_class: unresolved`;
   `concessional` from "~1% p.a., 25 years, 5-year grace"), `F-118` ("zero Legs, deliberately"),
   `F-121` (`payment_object: biodiversity_outcome`; `payer_benefit: unknown`) and `F-128` (the
   `not_identifiable` allocation boundary and the merge into a single trust Object). The reproduction
   test described in the migration plan is therefore weaker than intended for these seven records:
   FR-1 did not open the pilot file, but the frozen manual told it several of the pilot's answers.
   **This is the most important finding in this log and it is a governance finding, not a coding
   one.** It cannot be fixed for Batch 1. It should be weighed before any conclusion is drawn from
   FR/SR agreement on these seven records, and it applies identically to SR-1 and to BR, who receive
   the same frozen documents.
2. **The session's project-memory index was injected before any file was opened** and carries one
   pilot conclusion in summary form ("12-Record-Stresstest im Repo: 4/12 qualifizieren, 0 realisierte
   Nature-Zahlungen, 9 Modelldefekte"). FR-1 did not open the underlying memory file and has not used
   the figure; it is recorded here because an unrecorded exposure is a breached one (§8.6).
3. **The migration plan and the Coding Manual name three open questions against specific records**
   (`F-114`, `F-134`, `F-108`). FR-1 reached its assessments from the sources first and then found
   them already anticipated; the anticipation is nonetheless prior information and is declared.

**Where the two frozen-document exposures did not bind:** FR-1 diverges from the pilot outcome
stated in the frozen documents on `F-10` attribution (specific engine, not unresolved), on `F-37`
economic support (carbon only, no evidenced timber relationship) and on `F-114` concessionality
evidence (~2% p.a., not ~1%). Those divergences are set out in §6.

---

## 3. Repository state found at start

Two conditions were found and corrected before coding, and both are worth a line in the governance
record:

- **The pre-start gate commit `6cd8592` was dangling.** No branch or ref pointed at it. It was
  reachable only through `git log --all`. FR-1 created `migration/batch-01-fr1` from it.
- **The working tree was left at `main` (`dc5dc6a`) content, not at `6cd8592`.** Six files differed,
  including `governance/PRODUCT_DECISIONS.md`, which in the working tree lacked P-06 through P-10
  entirely. Every differing file matched a committed object, so nothing was at risk; the tree was
  reset to `6cd8592`. Had FR-1 read governance from the working tree without checking, it would have
  coded against a decision register missing the freeze, the allocation-scope decision and the review
  governance.

---

## 4. Source recovery

Every source in the manifest was pursued. Accessibility in the manifest is declared, not verified;
this section verifies it.

| Record | Manifest citations | Recovered | Not recovered |
|---|---|---|---|
| F-03 | 2 | 2 — EIB project database entry FP20150607 located by project number; the operator's facility page opened at the named address | — |
| F-10 | 3 | 3 — both World Bank date-path citations resolved to their articles; the Clifford Chance note located by search. **Plus one artefact not in the manifest and better than all three:** the World Bank's own published transaction case study | bond documentation, as the manifest anticipated |
| F-37 | 3 | 2 — the compound citation reconstructed to the Business Wire release of 28 April 2026 and the manager's own posting. Forest Trends "Gaining Ground" located but not read: it carries a market-level observation only and no pointer here depends on it | Brandi Substack item not pursued; no contract-level artefact exists to reach |
| F-73 | 3 | 2 — TNC newsroom item located by title; Bank of America newsroom release located by date. **Plus** the DFC press release, not in the manifest | Bloomberg, 15 August 2023 — date only, no title, paywall expected |
| F-108 | 3 | 3 — the operator site, the Impact Investor article (the manifest's weakest locator, resolved to 19 September 2024) and the Water Magazine article. **Plus** the West Yorkshire Pension Fund release | — |
| F-114 | 1 | 1 — the Carbon Herald article at its named address | no primary Petrobras or BNDES documentation reached |
| F-118 | 4 | 2 — the re:focus programme report PDF; the Artemis.bm item | **RMS newsroom: gone.** The publisher has been absorbed into Moody's and the URL 302-redirects to a Moody's landing page. **Insurance Insider ILS / Trading Risk: disallowed** to automated retrieval by the publisher's robots policy, no subscription route |
| F-121 | 2 | 2 — both, in French | ORE instruments, as the manifest anticipated |
| F-128 | 3 | 1 of 3 cited — BE News proved openly readable. Carbon Pulse #534126 not accessible; the newsletter aggregation not pursued. **Plus** the manager's own published insight page, which carries the 984 units, the ~£17m over ten years and the 30-plus-year covenant directly | Carbon Pulse |
| F-134 | 5 | 3 — the EIF press release; Alternative Credit Investor; the manager's own launch release, reached by splitting compound citation 4 | New Private Markets; Real Asset Insight; Carbon Cutter |

**Two access findings that generalise beyond this batch.**

1. **The standing web-archive fallback did not work from the FR-1 environment.** `web.archive.org`
   is not reachable here. The manifest names it as the standing fallback for any public web page and
   for three records specifically (`F-03`, `F-108`, `F-121` all carry archive targets at their legacy
   retrieval dates). It could not be exercised once. This did not block those three records, whose
   live pages were readable, but it did block the only remaining route to the RMS newsroom item on
   `F-118`, and it means FR-1 could not check `F-108`'s operator page as it stood at the legacy
   retrieval date — which matters, because that page has changed materially since. **SR-1 and BR
   should be told whether their environments can reach it; if they can and FR-1 could not, the three
   readers are not on the same access basis, contrary to the manifest's rule 1.**
2. **Substituting a better source beats chasing a cited one.** On `F-128` and `F-10` the strongest
   artefacts were not in the manifest at all: the manager's own insight page and the issuer's own
   transaction case study. Both were found by ordinary search in under a minute. Two of `F-128`'s
   three cited sources are subscription trade press and the manifest treats their inaccessibility as
   a source-access outcome to record; in the event the record is well evidenced anyway, from a source
   nobody had listed.

**Retrieval-method caveat, stated because it bears on every confidence value below.** FR-1 reached
web sources through a fetch tool that returns an extraction of the page with embedded verbatim
quotations, not the raw document. Where a pointer basis carries a quotation, the quotation is the
evidence. Where it does not, `explicit` linkage rests on the extraction and is weaker than the label
suggests. SR-1 reopening these sources directly may reasonably reach different linkage judgements,
and that is a real second read rather than a disagreement about facts.

---

## 5. G1 result

```
python3 database/schema/v1_migration_gate.py database/staging/batch_01_fr1.yaml
gate: database/staging/batch_01_fr1.yaml
objects: 9   rejected/entity-only: 1   entities: 26   legs: 31   evidence pointers: 97
0 violations of implemented validation rules.
exit 0
```

**0 violations of implemented validation rules.** That is the whole of what it means (CM-93). It is
not evidence that the Coding Manual was followed and it is not a quality claim.

The gate passed on the first run. FR-1 treats that as a warning rather than a result, because a
clean first pass can mean the encoding was written toward the checker. Two observations follow from
reading the gate rather than from running it:

- **R12 does not exercise where `vehicle_entity` is null.** The check is guarded by `if ve and
  legs_only`. Two records in this batch — `F-73`, whose issuing SPV is named in no recovered source,
  and, as coded, `F-37` — carry a null `vehicle_entity` honestly, and B2.4 therefore passes the
  machine gate without being machine-checked. On `F-73` FR-1 has assessed B2.4 on the organising limb
  and said so in the condition basis. This is a gate-coverage observation, not an architectural
  contradiction, and it is raised so that G3 knows R12's coverage is conditional.
- **`not_applicable` is a permitted `attribution.state` but not a permitted `investor_return_form`.**
  On `F-114`, where no Object with capital providers arises at all, the honest form would be
  `not_applicable`; the frozen vocabulary offers only `unresolved`. FR-1 coded `unresolved` and
  carried the distinction in the attribution state and the basis. Recorded under CM-97 as model
  pressure, not resolved.

---

## 6. Outcomes, and where FR-1 expects to be wrong

Ten records: nine Objects and one rejected candidate. **Batch denominator only. No corpus-level
count, prevalence estimate or extrapolation is stated or implied (QA §7).**

| Record | Object class | B2.1 / B2.2 / B2.3 / B2.4 | Derived verdict | Legs | Parked |
|---|---|---|---|---|---|
| F-03 | vehicle | met / met / unresolved / unresolved | unresolved | 4 | no |
| F-10 | vehicle | met / met / met / met | **qualifies** | 5 | no |
| F-37 | vehicle | met / met / met / unresolved | unresolved | 3 | no |
| F-73 | vehicle | met / met / met / met | **qualifies** | 7 | no |
| F-108 | vehicle | met / unresolved / unresolved / unresolved | unresolved | 0 | no |
| F-114 | unresolved | unresolved ×4 | unresolved | 4 | **yes** |
| F-118 | — | not_met / unresolved / unresolved / unresolved | does_not_qualify — rejected candidate | 0 | no |
| F-121 | vehicle | met / met / met / met | **qualifies** | 3 | no |
| F-128 | vehicle | met / met / met / met | **qualifies** | 3 | no |
| F-134 | vehicle | met / met / unresolved / unresolved | unresolved | 2 | **yes** |

No verdict was authored. Each was derived from four independently written condition states, and R1
checks the arithmetic.

**The five judgements FR-1 expects to lose, or to have to defend hardest.** These are flagged in
advance so that SR-1's independent read is a real test rather than a search for FR's mistakes.

1. **`F-10` variable-coupon attribution — `attributable_to_specific_engine`.** §1 category 7. The
   issuer's own case study states that CRU revenues flow to IBRD through HSBC and "will be used to
   fund the bonds variable coupon", and that underperformance in CRU production means a lower or no
   CRU-linked coupon. FR-1 reads that as the instrument-mechanics limb of CM-52 and R9, not as the
   forbidden inference from "no other engine evidenced". The frozen Coding Manual states the pilot's
   opposite answer for this record, which is precisely why FR-1 has written the reasoning out in
   full rather than deferring to it.
2. **`F-37` B2.4 — `unresolved`.** §1 category 1. Both recovered sources attribute the Microsoft and
   Meta offtakes to "BTG Pactual TIG", the manager, and neither names the contracting seller. FR-1
   declines to infer the fund's party status from proximity in a press release. A second reader may
   reasonably hold that a fund-close announcement describing the offtakes as the strategy's is
   enough. This single judgement is what keeps `F-37` out of the qualifying set.
3. **`F-37` economic support — carbon only.** §1 category 5. The frozen model records "timber +
   carbon" for this record. FR-1 recovered no timber sale, counterparty, contract or amount, only a
   statement of intended return drivers, and CM-48 forbids authoring Object-level support without a
   supporting relationship.
4. **`F-128` payer benefit — `unknown`.** §1 category 6. Developers must buy biodiversity units; what
   they receive is not stated in any recovered source. Coding `permission` would be an inference from
   how the regime is generally understood rather than from what the sources say, and CM-75 forbids
   inferring Payer Benefit. FR-1 considers this the most likely place it will be told it is being
   pedantic, and holds it anyway.
5. **`F-114` return expectation — `concessional`.** §1 category 8. The recovered source states "around
   2% annual interest, with terms of up to 25 years and grace periods of approximately five years",
   offered as programme support. FR-1 codes concessional from the documented terms, with the
   derivation basis recorded as CM-39 requires, while B2.2 on the same record is unresolved because
   the same source describes the financing as something winners "may access". Note the divergence
   from the rate carried in the frozen manual's worked case: **~2%, not ~1%.**

**Two records parked**, both under QA §6 as methodological decisions, both already open questions in
the Coding Manual's own index — `F-114` (is ProFloresta+ a Mechanism, or are the winning suppliers'
structures the Objects?) and `F-134` (does a dedicated Nature mandate constitute a B7 allocation
where the evidence does not establish what is financed?). Neither was resolved in flight.

**One Coding Manual gap raised**, on `F-37`: CM-21 and D5 point different ways where one aggregate
close names fourteen participants with no individual amounts. FR-1 coded an aggregate
class-identified Leg and did **not** park the record, because the gap affects Leg count only and
touches no §3 judgement area. Recorded under CM-97; G3 to classify.

**Vocabulary first uses, for CM-47 review at G3:**
- `derived.qualifying_payment_state: operating` — first occurrence, on `F-121`. The pilot found none.
  Basis: EUR 2 million actually collected in 2023 on a relationship whose Nature Relationship is
  `existence`. Not `continuing`: realisation across two distinct periods is not evidenced.
- `payer_benefit: other_evidenced` — twice, on `F-10-L4` (a contingent CRU-linked coupon) and
  `F-73-L3` (an evidenced reduction in Gabon's cost of debt). Both carry verbatim bases, per CM-75's
  preference for `other_evidenced` over changing the Constitution for vocabulary completeness.
- `revenue_source: biodiversity_payment` on `F-128` and `carbon_payment` on `F-10` and `F-37` were
  already exercised in the pilot; `ecosystem_service_payment` remains **unexercised**. `F-108` was
  this batch's candidate for it and fails at B2.2 before the CM-68/69 separator is reached, so the
  separator is still not empirically tested. `F-118`'s avoided-loss structure poses the same question
  from the other side and also does not answer it.
- `non_return_public_funding` remains unexercised in this batch.

**Legacy claims that the recovered sources do not support.** Recorded as evidence gaps, never as
negative findings (CM-83):
- `F-134`: the sustainability-linked interest-rate coupling to biodiversity performance, and the
  MSA.km² proxy, appear in none of the three recovered sources. This is the legacy record's central
  structural claim and its stated reason for `scope: core`.
- `F-108`: the name RE(Darwin) and the £150m target do not appear on the operator's site as opened
  on 2026-08-26, which instead states a Q4 2026 launch and a £25m cornerstone.
- `F-73`: the $436m repurchase price appears in no recovered source; the conservation-funding total
  is stated as $163m by TNC and DFC and as $125m by Bank of America. No total is recorded.
- `F-03`: the EIB facility is EUR 6 million in the press release and EUR 2,000,000 in the project
  database entry for the same project. No figure is recorded.
- `F-118`: the claim that no resilience bond has been issued in roughly ten years rests on a source
  that could not be reached. The negative finding is bounded to the programme's own publications and
  to 2017.

---

## 7. Evidence linkage and confidence — the number that should be challenged

97 pointers. Linkage: `explicit` 95, `record_level_only` 2, `derived` 0, `absent` 0.
Confidence: high 44, medium 52, low 1. Statement: `explicit_fact` 87, `analyst_interpretation` 8,
`derived_classification` 2.

**That is 98% explicit against the pilot's 16%, and 45% high against the pilot's 5%.** QA §4 says a
batch departing sharply in either direction is investigated before promotion, and that an unusually
confident batch is the more likely error. FR-1 raises it rather than waiting to be asked.

The mechanism FR-1 believes explains it: the pilot's pointers cited the legacy register, which is why
78% could name no source below record level; FR-1 recovered and opened the underlying sources, so its
pointers cite artefacts that state the specific fact. That is what the source-access manifest and
independent recovery were introduced to change, and a shift in this direction is the intended effect.

The reasons FR-1 may still be wrong about it: the retrieval-method caveat in §4 means `explicit` rests
on an extraction wherever the basis carries no quotation; and a large share of these sources are
publications of parties to the transactions they describe, which makes a fact unambiguous without
making it independent. FR-1 applied one downgrade pass — capping `high` at `medium` for trade press,
aggregators, operator pages and any pointer evidencing a target, projection or intention — and
deliberately did not tune the result toward the pilot's 5%, which would be the same error in the
opposite direction.

**This is the highest-value thing for SR-1 to attack.** §4 asks SR to assess linkage and confidence
from the sources rather than from FR's pointers, and this is the batch element where doing so is most
likely to change the answer.

---

## 8. Research Economics — observed, FR-1 portion only

Recorded as observed wall-clock elapsed in this session, per QA §11. No monetary rate is recorded or
implied.

| Measure | Observed |
|---|---|
| Session start to FR-1 completion | 14:01Z to 14:35Z, **34 minutes** |
| Orientation: locating the repository, correcting the dangling-commit and stale-worktree conditions, reading the frozen model, manual, QA protocol, migration plan, manifest and gate | ~5 minutes |
| Legacy extraction, ten records | ~1 minute |
| **Source recovery, all ten records** | **~5 minutes** (14:06Z–14:11Z), 24 retrieval attempts, 21 successful |
| Encoding, ten records | ~20 minutes |
| G1 run and correction | **0 minutes correction** — clean on first run |
| Records parked for evidence that could not be recovered | **0.** Two parked for methodological decisions (`F-114`, `F-134`); neither is an evidence-recovery park |
| Sources unrecoverable | 2 hard (`F-118` RMS newsroom, gone; `F-118` Insurance Insider, robots-disallowed) plus 5 not reached where other sources sufficed |
| FR/SR disagreement counts | not applicable at FR |

**These numbers must not be used as a run rate, and the reason is not modesty.** Three things make
them non-transferable:

1. **A model session's elapsed time is not reviewer time.** The protocol's 75–105 hour estimate for
   this batch is expressed in human reviewer hours. What is measured here is how long an automated
   FR takes, which is a different quantity with a different meaning. Reporting 34 minutes against a
   75–105 hour estimate as though they were commensurable would be the most misleading thing in this
   log.
2. **The prediction the batch was built to test came out the other way.** QA §11 predicts that source
   recovery is the dominant cost, on the strength of the pilot's 78% record-level-only share. In this
   session source recovery was roughly 15% of elapsed time and encoding was roughly 60%. FR-1 offers
   this as a fact about ten records read by one automated reader, not as a refutation: parallel
   retrieval is precisely where an automated reader is least like a human one, and the same ten
   records read by a person would very likely invert the ratio again.
3. **The expensive records were not the expensive-looking ones.** `F-114` has one source and took
   longer than `F-10`, which has four, because a single conditional trade-press article forces a
   judgement on every field while a published transaction case study answers most of them.

**What FR-1 would tell Product HQ to measure instead, if it is deciding Batch 2 scope:** not elapsed
time but the count of judgements made against thin evidence. This batch has 38 named unresolved
items, 3 escalations and 5 flagged likely-material disagreements across ten records. Those scale with
the corpus; wall-clock does not scale in any way this session can measure.

---

## 9. Handover

- **To SR-1:** the manifest as issued, unchanged, plus §4 of this log for access positions only —
  which sources are gone, which are robots-disallowed, and that the archive fallback did not work
  here. SR-1 must not receive this log's §6 or §7. Whoever issues SR-1's brief should extract §4
  alone.
- **To BR (`F-118`):** the manifest, and nothing from this document. FR-1 has recorded on the record
  itself which two of four cited sources are unrecoverable, so that BR reaches the same access
  position without reaching FR's reading.
- **To Product HQ and Methodology:** §2.1 (the frozen documents carry pilot answers for seven of ten
  Batch-1 records), §3 (repository state), §4's two access findings, §5's two gate observations, and
  the two parked records.
