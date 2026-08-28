# F-114 independent second read under P-15

**Status:** COMPLETE — G2 second-read result; F-114 remains held out

**Date:** 2026-08-28

**Owner:** 01 Database & Schema

**Authority:** Methodological Constitution v1.5; Economic Reconstruction Coding Manual Addendum v1.5; Product Decisions P-13, P-15, P-16 and P-17

**Evidence boundary:** existing Batch-1 evidence only; no new research

**Not authorised by this record:** G3, promotion of F-114, Batch 2, schema or validator change

## 1. Independent verdict

`F-114` remains **qualification unresolved**. No eligible V1 Object is established on the existing evidence.

ProFloresta+ is not evidenced as a Vehicle: no own capital structure through which money passes is established. It is not established as a Mechanism under P-15 because the evidence does not establish the complete common rule system required by B1. The three winners do not inherit Object status, and the evidence does not establish a distinct Vehicle or Mechanism for any winner.

This is no longer a normative ambiguity about whether an auction can in principle be a Mechanism. P-15 answers that question. It is an empirical insufficiency in this record.

## 2. B1 / B2 vector

| Test | Result | Basis |
|---|---|---|
| B1 identifiable Vehicle or Mechanism | `unresolved` | Neither Vehicle limb nor all P-15 Mechanism elements are established. |
| B2.1 identifiable Vehicle or Mechanism | `unresolved` | Same B1 finding. |
| B2.2 evidenced payment / allocation / contractual term | `met` | Product HQ decision PH-F114-1 applies the prospective-relationship threshold to the named purchaser, named suppliers, quantities, clearing prices and explicitly described planned purchases. This does not establish an executed agreement, enforceability, payment or realised transfer. |
| B2.3 Nature is the object as such | `met` | Product HQ decision PH-F114-1 confirms that the three prospective purchases concern restoration carbon credits / carbon outcomes as such. |
| B2.4 receiving / organising / intermediation side | `unresolved` | No Object is established. At supplier level, named receipt of an auction award does not establish an independently qualifying Vehicle; at programme level, the full organising rule system is not evidenced. P-16 does not convert an Entity or participant into a Vehicle. |
| Overall qualification | `unresolved` | B2.1 and B2.4 remain unresolved; all four conditions are not met. |

## 3. P-15 Mechanism analysis

| Required P-15 element | Result | Existing evidence assessment |
|---|---|---|
| Identifiable bounded rule system | `unresolved` | A named joint initiative and one auction round are evidenced; the rule boundary and governing artefact are not. |
| Participant roles or classes | `partly evidenced` | Petrobras, BNDES and three named winners are identified, but the complete participant-role rules are not. |
| Economic object | `evidenced` | Five million Amazon restoration carbon credits, split among three winners. |
| Formation rule for award / price / quantity / entitlement | `unresolved` | Results and clearing prices are reported; eligibility, bid evaluation, clearing and allocation rules are not evidenced. Observed results do not establish the formation rule. |
| Transfer/payment rule and material conditions | `unresolved` | Future 25-year contracts and possible BNDES financing are described, but payment due dates, delivery/verification conditions, enforceability and transfer mechanics are not evidenced. |
| Separate B2 and lifecycle assessment | `completed here` | The described offtakes and finance remain prospective on this evidence; no executed or realised relationship is established. |

P-15 therefore does not permit `mechanism`. It also does not permit `not_a_mechanism`: absence of the missing rules from one trade-press article is not affirmative evidence that no such rules exist.

## 4. Exact existing evidence pointers

The only recovered evidence artefact is:

- Carbon Herald, “Petrobras, BNDES pick three firms to supply 5M Amazon carbon credits”, `https://carbonherald.com/petrobras-bndes-pick-three-firms-to-supply-5m-amazon-carbon-credits/`, retrieved by both Batch-1 reads on 2026-08-26. Access route and limitation: `database/migrations/BATCH_01_SOURCE_ACCESS_MANIFEST.md`, lines 128–135.

Material statements already captured from that artefact in the Batch-1 evidence logs:

- Systemica: 2,000,000 tCO2e at USD 55.33/tCO2e — `database/staging/batch_01_fr1.yaml`, F-114-L1 price and quantity evidence.
- brCarbon: 2,000,000 tCO2e at USD 55.76/tCO2e — same file, F-114-L2.
- re.green: 1,000,000 tCO2e at USD 73.82/tCO2e — same file, F-114-L3.
- Contract language: contracts “will run for 25 years” — same file, F-114 B2.2 basis.
- Finance availability language: winning projects “may access” BNDES financing — same file, F-114 B2.2 basis.
- BNDES terms: “around 2% annual interest, with terms of up to 25 years and grace periods of approximately five years” — same file, F-114-L4 evidence.
- Source recovery: the attempted Petrobras primary route returned 404 and was not recovered — `database/staging/batch_01_sr1.yaml`, F-114 source-access log. The SR assertion that a primary source confirmed the result is not supported by its own access log and is not used.

All material judgements above use those captured source statements, not legacy classification, pilot candidacy or either reader's conclusion.

## 5. Leg-level Nature Relationship (P-13)

The following are relationship observations, not canonical Legs on an established Object:

| Candidate relationship | `nature_relationship` | Lifecycle | Basis / confidence |
|---|---|---|---|
| Petrobras → Systemica, prospective restoration-credit purchase | `existence` | `prospective` | The described economic object is restoration carbon credits as such; explicit object, single secondary source; MEDIUM. |
| Petrobras → brCarbon, prospective restoration-credit purchase | `existence` | `prospective` | Same, independently preserved for the named winner, quantity and price; MEDIUM. |
| Petrobras → re.green, prospective restoration-credit purchase | `existence` | `prospective` | Same, independently preserved for the named winner, quantity and price; MEDIUM. |
| BNDES → eligible winning projects, possible concessional debt | `unclear` | `prospective` | The finance is linked to auction winners, but the available statement does not establish whether Nature changes the loan terms or is itself the financing object; MEDIUM-LOW. |

The three purchase relationships are `existence` even though Object-level B2.3 remains unresolved. P-13 requires the Leg-level classification to be independent; unresolved qualification must not force `unclear`.

## 6. Economic Support

No Object-level `economic_support` block can be finalised because no Object boundary is established.

If a qualifying supplier-level Vehicle were later established, each evidenced prospective offtake would be a candidate `earned_revenue_or_payment` / `carbon_payment` source for the relevant supplier only. It must not be aggregated across suppliers. The BNDES offer is return-seeking capital, not earned Economic Support. No realised payment or revenue is evidenced.

The Nature-value four-part claim is unresolved: restoration is the specific Nature factor and sale of restoration credits is the stated pathway, but the correct Object boundary and materiality to that Object's economics are not established.

## 7. Investor Return and attribution

No Financial Investor Return form is established at the ProFloresta+ programme/auction boundary. BNDES is a lender and the article gives indicative concessional terms, but no accepted supplier Vehicle, executed loan, capital-return Leg or repayment mechanics are evidenced.

Accordingly no P-17 attribution claim is available. At the unresolved programme boundary, attribution is `not_applicable`; at any hypothesised supplier Vehicle boundary it remains `unresolved / not_established` until an Object, return form and connecting mechanics are evidenced. The coexistence of an offtake and possible debt is insufficient for specific-engine attribution.

## 8. Payer / Payment Object / Driver / Benefit / Binding

For each of the three prospective `existence` purchase relationships:

- Payer: Petrobras, `identified`, but only as the stated prospective purchaser; no realised-payment claim.
- Payment Object: restoration carbon credits / verified restoration outcome, `identified`.
- Payment Driver: `unknown`; state ownership and programme participation do not establish obligation or discretion.
- Payer Benefit: `unknown`; receipt of credits is evidenced, but the use or benefit claimed by Petrobras is not.
- Binding Instrument: `unknown`; a future contract is described, but no executed contract or material terms are evidenced.

For the possible BNDES debt relationship, Payer is `not_applicable`: it is prospective return-seeking deployment, not a Nature payment. Deployment class is `ordinary_return_seeking_deployment`; concessionality is supported by the reported approximately 2% rate, up-to-25-year tenor and approximately five-year grace period, not by BNDES identity.

## 9. Evidence quality, negative findings and unresolved empirical questions

Evidence linkage is explicit for names, quantities, prices and reported finance terms, but the evidence base is one trade-press article reached via a newsletter. Observation confidence is MEDIUM for the explicit facts and MEDIUM-LOW for inferences about unreported rules or terms. Legacy `confidence: high` is not carried forward.

Negative finding, bounded to the reviewed evidence as of 2026-08-26:

> No executed Nature-linked payment, realised payment, complete ProFloresta+ common rule system, or independently qualifying winner-level Vehicle was established in the reviewed Batch-1 evidence.

This is non-establishment, not evidence of absence.

Unresolved empirical questions:

1. What artefact bounds and governs ProFloresta+?
2. What are the eligibility, evaluation, clearing, quantity-allocation and award rules?
3. What conditions make payment due, including delivery, verification, remedies and termination?
4. Were offtake contracts executed; if so, by which Petrobras entity and on what date?
5. Did any winning project access BNDES finance; if so, through which entity, amount and executed terms?
6. Does any winner have a distinct financing Vehicle satisfying B1 and P-16?
7. What explains the legacy approximately 1% rate versus the recovered approximately 2% statement?

## 10. Post-read comparison with existing state

Comparison was performed only after the independent assessment above.

- First reader: same overall `unresolved` verdict and same B2 vector; same prospective treatment and approximately 2% BNDES terms. Disagreement: FR classified the three purchase observations `unclear`; this read classifies them `existence` under P-13 because their described object is explicit even though B2.2 and Object qualification remain unresolved. FR's Payer `unknown` is replaced by identified prospective payer with driver/benefit/binding uncertainty kept separate.
- Prior SR-1 draft: same overall `unresolved` verdict and B2.1/B2.4; same `existence` classification for purchase relationships and approximately 2% terms. Material disagreement: SR-1 set B2.2 and B2.3 `met` and lifecycle `contracted`; this read keeps both Object-level conditions `unresolved` and lifecycle `prospective` because the only recovered source uses future/availability language and the claimed primary corroboration was not recovered. This read completes all three supplier observations.
- State at completion of this read: the earlier CM-02/CM-69 normative parking reason was superseded by P-15. F-114 remained held out for empirical insufficiency and for the then-open material B2.2/lifecycle disagreement; it was not promoted.

**Subsequent authoritative disposition (Product HQ, 2026-08-28):** PH-F114-1 adopts
`B2.2: met`, `B2.3: met`, and `lifecycle: prospective`. PH-F114-2 adopts `existence` for each of
F-114-L1 through F-114-L3, identifies Petrobras only at the evidenced organisational level as the
prospective purchaser, and keeps Payment Driver, Payer Benefit and Binding Instrument `unknown`.
The exact Petrobras contracting/legal entity remains unresolved. See
`database/migrations/BATCH_01_F114_HUMAN_ADJUDICATION_OUTCOME.md`.

## 11. Human-adjudication and blocker state

Material disagreements submitted for human adjudication:

1. B2.2/B2.3 and lifecycle: `unresolved / unresolved / prospective` here and in FR versus `met / met / contracted` in SR-1.
2. Leg-level P-13/Payer treatment: `existence` plus identified prospective Petrobras payer here versus FR's `unclear / unknown`.

The first disagreement changes whether a qualifying relationship could support an Object if B1 evidence is later recovered. The second changes public payment/Payer claims. Product HQ resolved both as recorded below; neither was silently reconciled.

**Final blocker state: HUMAN ADJUDICATION CLOSED**

Product HQ closed both material disagreements through PH-F114-1 and PH-F114-2. F-114 remains held
out because B1/B2.1 and B2.4 are empirically unresolved. The adjudication does not authorise
promotion and does not establish contracted status.

## 12. Validator implication

No new validator implication beyond the already specified P-16/P-17 work. P-15 Mechanism sufficiency is an evidence judgement, not a label-based mechanical rule. The existing requirement that `existence` and `unclear` relationships carry explicit Payer state remains sufficient; no new schema or validator code is requested.
