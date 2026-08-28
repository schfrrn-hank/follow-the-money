# F-10 — Publication Readiness Review

**Date:** 2026-08-28

**Branch:** `publication/f10-readiness-2026-08-28`

**Canonical record:** `database/source/batch_01_adjudicated.yaml` →
`NF-F010-AMAZON-OUTCOME-BOND`

**Evidence boundary:** canonical F-10 and already governed Batch-1 evidence only. No new research,
source recovery, adjudication, Methodology/schema work or canonical modification.

## 1. Publication verdict

**B — PUBLICATION READY WITH SPECIFIED PRESENTATION CONSTRAINTS**

F-10 is suitable for the Home V2 demonstrator and a full Record Detail page. Its strongest public value
is the separation of five evidenced economic relationships that a directory entry would otherwise hide.
Publication is conditional on preserving relationship identity, lifecycle state, fixed-versus-variable
return separation, phase-specific Payer states and P-17's bounded attribution claim.

## 2. Exact public identity block

| Field | Classification | Exact public value / wording |
|---|---|---|
| Public record name | PUBLIC | **World Bank (IBRD) Amazon Reforestation-Linked Outcome Bond, due 31 July 2033** |
| Structure type | PUBLIC | **Outcome-linked bond issued by IBRD** |
| Geography | PUBLIC WITH WORDING CONSTRAINT | **Supranational issuer; underlying reforestation activity in the Brazilian Amazon.** Do not label the issuer or bond itself as Brazilian. |
| Relevant organisations/entities | PUBLIC WITH WORDING CONSTRAINT | **IBRD (issuer and bond entity); Mombak (reforestation operator and contracted recipient); HSBC (identified immediate counterparty in the prospective CRU-revenue relationship); institutional bond investors (class-identified capital providers and issuance-phase Nature Payers).** Microsoft may appear only as a separate project-level observation, not as an F-10 Leg or the established Payer on F-10-L5. |
| Lifecycle/status | PUBLIC WITH WORDING CONSTRAINT | **Bond issued and outstanding; capital formation closed; fixed-coupon obligations operating; qualifying Nature-payment relationships contracted, not evidenced as realised; prospective CRU-linked payments expected from July 2028.** |
| Qualification | PUBLIC WITH WORDING CONSTRAINT | **Qualifies under FTM's governed financing-structure criteria (B2.1–B2.4 met).** Do not translate this into an impact rating, certification or performance endorsement. |
| Capital amount/currency | PUBLIC WITH WORDING CONSTRAINT | **USD 225 million bond size at issuance.** Separately: **USD 36 million expected to be mobilised for Mombak in 11 milestone-contingent instalments.** Never aggregate these into USD 261 million or describe USD 36 million as realised disbursement. |
| Relevant dates | PUBLIC | **Priced 13 August 2024; issuer press release 20 August 2024; due 31 July 2033; first CRU-linked coupon payments expected July 2028.** The schedule of the 11 Mombak instalments is not established. |

## 3. Exact Home V2 demonstrator block

**Eyebrow:** Evidence-backed economic reconstruction

**Title:** World Bank Amazon Reforestation-Linked Outcome Bond

**Identity line:** USD 225m IBRD outcome-linked bond · priced 13 Aug 2024 · due 31 Jul 2033

**Status chips:** Qualifies · Bond operating · Nature-payment relationships contracted · CRU revenue
prospective

**Intro:** A directory shows that this bond exists. FTM separates the evidence-supported capital,
reforestation financing, carbon-payment economics and investor returns behind it.

**Minimum five relationship claims:**

1. **Institutional bond investors → USD 225m capital → IBRD bond**  
   `REALISED` · Nature relationship: `TERMS` · Evidence: `ESTABLISHED`
2. **IBRD → USD 36m milestone-contingent support → Mombak reforestation**  
   `CONTRACTED` · Nature relationship: `EXISTENCE` · Evidence: `ESTABLISHED`
3. **HSBC → prospective CRU revenue → IBRD**  
   `PROSPECTIVE` · Economic Source: `CARBON PAYMENT` · Payer: `UNRESOLVED`
4. **IBRD → fixed 1.745% coupon → bondholders**  
   `CONTRACTED` · supported by general IBRD economics · not attributed to the carbon-payment engine
5. **IBRD → CRU-linked variable coupon → bondholders**  
   `PROSPECTIVE` · specifically supported by the carbon-payment engine under P-17 · amount unresolved

**Visible evidence interaction:** Each claim opens its evidence drawer independently. The default drawer
example should be relationship 5 and display: `World Bank case study · explicit fact · high confidence`,
followed by the P-17 limitation: **economic support is established; one-to-one cash pass-through is not.**

**Home visual rule:** Render five separate claim cards or independently selectable lines. Do not connect
them into a single end-to-end arrow sequence.

## 4. Exact Record Detail block

### A. At a glance

- Name: World Bank (IBRD) Amazon Reforestation-Linked Outcome Bond, due 31 July 2033
- Type: Outcome-linked bond issued by IBRD
- Geography: Supranational issuer; reforestation activity in the Brazilian Amazon
- Status: Issued and outstanding; capital formation closed; qualifying Nature-payment relationships
  contracted, not evidenced as realised
- Qualification: Qualifies under FTM criteria; all four governed conditions met
- Bond size: USD 225 million
- Priced: 13 August 2024
- Maturity: 31 July 2033
- Fixed coupon: 1.745% per annum
- Variable coupon: CRU-production-linked; amount unresolved; first payments expected July 2028

### B. Economic Relationships

Display F-10-L1 through F-10-L5 as five individually identified claims using the publication table in
§5. Show source, relationship type, target, realisation, Nature Relationship and Evidence State on every
row/card. Allow filtering by Capital, Deployment, Economic Source and Investor Return without changing
relationship identity.

### C. Economic Source / Payment / Return

- Economic Source: prospective CRU revenue received by IBRD through HSBC under the forward-flow
  arrangement; `earned_revenue_or_payment / carbon_payment`; F-10-L5.
- Nature-linked Payment, issuance phase: USD 36 million of foregone-coupon economics mobilised from the
  investor class for milestone-contingent Mombak reforestation; contracted; F-10-L4.
- Payer, issuance phase: class-identified institutional bond investors whose fixed guaranteed return is
  below ordinary comparable IBRD return.
- Payer, later CRU-revenue phase: unresolved; HSBC is the identified immediate counterparty, but the
  evidence does not establish whether HSBC is principal or conduit or whose resources are ultimately
  diminished.
- Fixed Investor Return: 1.745% coupon; contracted; general IBRD economics; no specific-engine
  attribution.
- Variable Investor Return: prospective CRU-linked outcome payment; carbon-payment engine attribution
  established under P-17; amount and complete mechanics unresolved.

### D. Evidence

Provide one evidence drawer per Leg, never one record-level evidence badge. Show title/publisher, source
date where governed, recorded reference or partial URL, supported claim, Evidence State and limitation.
Use the package in §7.

### E. Unresolved / bounded claims

- F-10-L5 Nature Payer identity is unresolved.
- Whether HSBC is principal or conduit is unresolved.
- CRU-revenue amount and variable-coupon amount are unresolved.
- Overall investor return expectation—market or concessional—is unresolved.
- No realised USD 36 million instalment, CRU receipt or variable-coupon payment is established.
- Offering circular, pricing supplement and term sheet are absent from the governed evidence package.
- P-17 establishes economic support only, not exclusivity, magnitude, legal funding source, one-to-one
  pass-through, segregated proceeds or complete settlement mechanics.

### F. Documents / Sources

1. World Bank, **Amazon Reforestation-Linked Outcome Bond** case study — `thedocs.worldbank.org`;
   exact public URL not recorded; source date not recorded; opened 26 August 2026.
2. World Bank press release, title not recorded, 20 August 2024 — governed partial reference:
   `worldbank.org/en/news/press-release/2024/08/20/...`.
3. World Bank feature, title not recorded, 12 August 2024 — governed partial reference:
   `worldbank.org/en/news/feature/2024/08/12/...`; retained in the source-access manifest, but not used
   as a canonical relationship pointer.
4. Clifford Chance, **Clifford Chance advises HSBC on US$225m Amazon reforestation-linked bond** —
   `cliffordchance.com`; exact URL and source date not recorded; opened 26 August 2026.

Show partial/domain references exactly as governed. Do not invent or web-search missing URLs.

## 5. Public Economic Relationships

| Leg | Source | Relationship | Target | Canonical type | Lifecycle / realisation | Nature Relationship | Evidence State | Evidence refs | Home | Detail | Exact wording constraint |
|---|---|---|---|---|---|---|---|---|---|---|---|
| F-10-L1 | Institutional investors subscribing to the bond | provide bond capital | IBRD / F-10 bond | `capital_in` | realised at issuance | `terms` | ESTABLISHED | World Bank press release, 20 Aug 2024 | Yes | Yes | “Institutional investors subscribed to the USD 225m bond.” Payer is not applicable on this capital relationship; overall return expectation remains unresolved. |
| F-10-L2 | IBRD | owes fixed coupon | Bondholders | `capital_return` / `coupon` | contracted; annual to maturity | `none` | ESTABLISHED | World Bank case study | Yes | Yes | “Fixed coupon: 1.745% per annum.” Do not call it paid or carbon-funded; no realised coupon payment is evidenced in the governed sources. |
| F-10-L3 | IBRD | owes performance-dependent CRU-linked coupon | Bondholders | `capital_return` / `outcome_linked_payment` | prospective; performance conditional | `terms` | ESTABLISHED, with unresolved amount | World Bank case study | Yes | Yes | “Prospective CRU-linked variable coupon; lower CRU production produces a lower or zero coupon.” Keep separate from F-10-L2 and F-10-L5. |
| F-10-L4 | IBRD | expected milestone-contingent disbursement / procurement payment in substance | Mombak | `capital_deployment` / `procurement_payment_in_substance` | contracted; 11 instalments | `existence` | ESTABLISHED, not realised | World Bank case study; World Bank press release, 20 Aug 2024 | Yes | Yes | “USD 36m expected to be disbursed in 11 milestone-contingent instalments for Mombak reforestation.” Investors are the class-identified issuance-phase Payer through foregone-coupon economics; IBRD is the conduit. |
| F-10-L5 | HSBC | prospective CRU revenue under forward-flow arrangement | IBRD | `revenue_in` / `earned_revenue_or_payment` / `carbon_payment` | prospective; performance conditional; first expected Jul 2028 | `existence` | ESTABLISHED relationship; UNRESOLVED Payer and amount | World Bank case study; Clifford Chance client briefing | Yes | Yes | “Prospective CRU revenue reaches IBRD through HSBC and supports the variable coupon.” HSBC is the immediate counterparty, not necessarily the ultimate Payer; Microsoft is not encoded as this Leg's Payer. |

## 6. Economic Source / Nature-linked Payment / Payer / Investor Return

**Economic Source — public claim:** A prospective carbon-payment engine is established on F-10-L5:
CRU revenue reaches IBRD through HSBC under a forward-flow arrangement and economically supports the
variable coupon. The amount is unresolved and receipts are not evidenced as realised.

**Nature-linked Payment — public claim:** F-10-L4 is a contracted Nature-payment relationship in which
USD 36 million of foregone-coupon economics is expected to be disbursed to Mombak in 11 instalments,
conditional on reforestation milestones. It is not an ordinary portfolio investment and is not evidenced
as realised.

**Payer — public claim:** At issuance, the class-identified bond investors are the Nature Payers on
F-10-L4 because they accept a guaranteed fixed return below ordinary comparable IBRD return. In the later
CRU-revenue phase, the Payer on F-10-L5 remains unresolved. HSBC is identified as immediate counterparty;
Microsoft must not be promoted to the F-10-L5 Payer.

**Investor Return — public claim:** The fixed 1.745% coupon and prospective CRU-linked variable coupon
are two separate Investor Return relationships. The fixed coupon is supported by general IBRD economics.
The variable coupon is attributable to the carbon-payment engine under P-17.

**Nature-linked Payment → Investor Return attribution — public claim:** The governed evidence establishes
that the F-10-L5 carbon-payment engine economically supports the F-10-L3 variable coupon and that CRU
underperformance lowers or eliminates that coupon. It does not establish exclusivity, magnitude,
one-to-one cash pass-through, legal funding source, a segregated account, complete settlement mechanics
or realised payment. F-10-L4, F-10-L5 and F-10-L3 remain separate claims.

## 7. Evidence/source package

| Relationship | Source title | Publisher | Source date | Governed public URL/reference | Exact supported claim | Evidence State | Material limitation |
|---|---|---|---|---|---|---|---|
| F-10-L1 | Title not recorded — World Bank press release | World Bank | 20 Aug 2024 | `worldbank.org/en/news/press-release/2024/08/20/...` | USD 225m bond issuance and named lead investor participation | explicit fact / high confidence | No per-investor allocation; endpoint remains a class. |
| F-10-L2 | Amazon Reforestation-Linked Outcome Bond case study | World Bank | not recorded | `thedocs.worldbank.org`; exact URL not recorded | Fixed coupon of 1.745% | explicit fact / high confidence | Contracted obligation; realised coupon payment not evidenced in governed sources. |
| F-10-L3 | Amazon Reforestation-Linked Outcome Bond case study | World Bank | not recorded | `thedocs.worldbank.org`; exact URL not recorded | CRU underperformance produces a lower or zero CRU-linked coupon; first payments expected Jul 2028 | explicit fact / high confidence | Variable amount, formula, period and realised payment unresolved. |
| F-10-L4 | Amazon Reforestation-Linked Outcome Bond case study | World Bank | not recorded | `thedocs.worldbank.org`; exact URL not recorded | Foregone-coupon differential converts to USD 36m expected in 11 milestone-contingent Mombak instalments | explicit fact / high confidence | No completed instalment is evidenced. |
| F-10-L4 | Title not recorded — World Bank press release | World Bank | 20 Aug 2024 | `worldbank.org/en/news/press-release/2024/08/20/...` | Approximately USD 36m additional capital mobilised from investors for Mombak reforestation | explicit fact / high confidence | “Mobilised” must not be rendered as realised disbursement. |
| F-10-L5 | Amazon Reforestation-Linked Outcome Bond case study | World Bank | not recorded | `thedocs.worldbank.org`; exact URL not recorded | IBRD executed a forward-flow agreement with HSBC; CRU revenue reaches IBRD through HSBC and supports the variable coupon | explicit fact / high confidence | Payer, amount, HSBC principal/conduit status and realised receipts unresolved. |
| F-10-L5 | Clifford Chance advises HSBC on US$225m Amazon reforestation-linked bond | Clifford Chance | not recorded | `cliffordchance.com`; exact URL not recorded | Bond interest is linked to CRUs from Mombak-managed projects sold to Microsoft | explicit fact / medium confidence | Supports the CRU linkage, not Microsoft as the F-10-L5 Payer or a direct Microsoft→IBRD Leg. |

## 8. Epistemic states suitable for UI

- **ESTABLISHED:** the bond Object; USD 225m issuance; five canonical relationships; fixed 1.745%
  coupon; contractual USD 36m mobilisation; prospective CRU-revenue relationship; P-17 economic support
  of the variable coupon.
- **UNRESOLVED:** F-10-L5 Nature Payer; HSBC principal-versus-conduit role; CRU-revenue amount;
  variable-coupon amount and complete formula; overall investor return expectation; transaction-document
  availability.
- **NOT ESTABLISHED:** no genuine affirmative F-10 `NOT ESTABLISHED` finding is suitable for a public UI
  badge. Statements such as “one-to-one pass-through is not established” are bounded limits on evidence,
  not affirmative findings that no pass-through exists. Do not manufacture this state for visual variety.
- **NOT APPLICABLE:** Nature Payer on F-10-L1 capital subscription; Nature Payer on F-10-L3 investor
  return. These are capital/return relationships rather than payments for Nature. F-10-L2 has
  `nature_relationship: none`; do not infer a Payer question from it.

## 9. Mandatory presentation constraints

1. Every visible line is one canonical claim and carries its Leg ID or stable relationship identity.
2. Do not render one continuous money-flow chain. F-10-L1, L4, L5, L2 and L3 are distinct
   relationships with different boundaries, counterparties and states.
3. Show `REALISED`, `CONTRACTED` and `PROSPECTIVE` directly on every claim; never rely on colour alone.
4. Keep USD 225m bond size and USD 36m mobilisation separate; never add them.
5. Describe USD 36m as expected/mobilised/contracted, not paid or deployed in full.
6. Keep fixed 1.745% coupon and variable CRU-linked coupon in separate cards/rows.
7. Do not attribute the fixed coupon to carbon revenue.
8. Describe P-17 as economic support of the variable coupon, with the full bounded limitation visible
   at claim detail.
9. Keep the issuance-phase investor Payer and later-phase unresolved Payer separate.
10. Identify HSBC as immediate counterparty on F-10-L5; do not label it the established ultimate Payer.
11. Microsoft may appear only as a project-level observation, visually detached from the five F-10 Legs.
12. Do not display the variable-coupon amount, CRU-revenue amount, overall return expectation or
    secondary-market access as known.
13. Do not equate FTM qualification with certification, impact success, realised carbon removal or
    investment recommendation.
14. Evidence drawers must attach to individual relationships, not only to the record as a whole.
15. Partial URLs and domain-only references must be labelled as such; do not fabricate deep links.

## 10. Team 09 must not imply visually

- a continuous investor → IBRD → Mombak → HSBC → IBRD → investor cash-flow loop;
- a direct Microsoft → IBRD payment or Microsoft as the established F-10-L5 Payer;
- that HSBC is proven to be principal rather than conduit;
- that CRU revenue has already been received;
- that the variable coupon has already been paid;
- that any or all USD 36m instalments have been disbursed;
- that USD 225m finances Mombak or reforestation directly;
- that USD 225m and USD 36m are additive;
- that the fixed coupon is Nature-linked or carbon-funded;
- that carbon revenue is the exclusive or legal funding source of the variable coupon;
- one-to-one or same-dollar pass-through from CRU sale proceeds to investor return;
- a segregated proceeds account or complete settlement formula;
- a known variable-coupon magnitude or known overall market/concessional return expectation;
- that the project-level Microsoft–Mombak offtake is a canonical Leg of the bond;
- that “qualifies” means certified, verified impact, realised outcome or recommended investment.
