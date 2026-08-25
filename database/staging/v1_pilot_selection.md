# V1 Minimum Model — Adversarial Pilot Selection

**Artefact type:** pilot record selection
**Status:** STAGING — NON-CANONICAL. Not a migration. Not a qualification decision.
**Selected from:** `database/legacy/nature_funds_register.yaml.md`, 134 records
**Selected:** 12 records
**Produced:** 2026-08-25, branch `data/v1-minimum-model`

## Selection principle

The pilot is **not representative and is not intended to be**. Under Constitution F1 the legacy corpus is an open research corpus; a representative sample of it would only reproduce its discovery bias. The selection criterion is **model stress**: each record was chosen because it is expected to break, bend or expose an ambiguity in a candidate minimum representation.

Selection was made from legacy evidence only. **No qualification decision has been taken in order to justify a selection.** Where the notes below anticipate that a record may fail B2 or B1, that is a statement about which test the record will exercise, not a finding. Findings are Part L.

Records were preferred where legacy evidence is rich enough to attempt economic decomposition — named counterparties, dated contracts, several amounts, explicit negative statements. Records whose entire evidence base is a single unverifiable mention were deliberately avoided, because they would produce "insufficient evidence" on every field and test nothing.

## Coverage of the twelve required stress dimensions

| # | Required dimension | Record | Name |
|---|---|---|---|
| 1 | Straightforward private investment fund | `F-134` | Sienna IM — Sienna Biodiversity Private Credit Fund |
| 2 | Blended-finance fund | `F-04` | Mirova Sustainable Land Management Fund (MSLF1 + MSLF2) |
| 3 | Bond | `F-10` | World Bank Amazon Reforestation-Linked Outcome Bond |
| 4 | Facility / project-finance structure | `F-116` | FRB Catalyst Facility — Blue Forest |
| 5 | Mixed Timber/Agriculture + Nature revenue | `F-37` | BTG Pactual TIG Reforestation Strategy |
| 6 | Carbon-dependent structure | `F-97` | Chestnut Carbon |
| 7 | Biodiversity/habitat-market-dependent structure | `F-128` | Columbia Threadneedle Real Estate — Carlshead Farm |
| 8 | Public capital / public payment | `F-114` | ProFloresta+ Amazon Restoration Auction (Petrobras/BNDES) |
| 9 | Philanthropy / non-return capital | `F-121` | WWF France — Nature Impact |
| 10 | Prospective / raising | `F-108` | Rebalance Earth (RE Darwin Fund) |
| 11 | Historical / closed / failed / never realised | `F-118` | RE.bound Resilience Bond (Program) |
| 12 | Ambiguous likely non-Vehicle / B2-failing | `F-122` | The Landbanking Group — Nature Equity |

Secondary coverage achieved by the same twelve, without adding records:

- **`existence` vs `terms` vs `none` Nature Relationships** — F-121/F-128/F-114 (existence candidates), F-134/F-10 (terms candidates), F-37/F-04 (none candidates inside a possibly qualifying Object).
- **Payer states** — identified (F-97 Microsoft, F-128 obligated developers), class identified (F-116 beneficiaries, F-121 contributeurs), unknown (F-108), none (F-118), not applicable by C4 (F-134), self (F-10 issuer-borne outcome payment).
- **Conditionality C7** — `performance` (F-10 CRU-linked coupon, F-134 interest step), `risk_event` (F-134 EIF guarantee), `none` (F-121 mécénat contributions).
- **Object boundary D2/D3** — F-10 ↔ F-12 (bond vs developer, not in the pilot), F-116 ↔ F-115 (facility vs instrument), F-128 (habitat bank inside a generalist unit trust), F-04 (two fund generations in one record).
- **Legacy field pathologies** — F-04 carries the YAML boolean `mismatch: false`; F-121 carries the singleton `quadrant: protection`; F-122 carries the free-text `market_role`; F-128/F-130 are the only two records using the `E-nn` enabler key.
- **Evidence extremes** — F-134 has 5 sources, F-114 has 1; F-121 and F-122 are `needs_review`; F-114 is `confidence: high` on a single aggregator link.

Deliberately **not** in the pilot, and why: no debt-for-nature swap (F-73…F-78 are structurally near-identical to each other and would consume a slot without adding a distinct stress); no pure VCM developer beyond F-97 (F-12 and F-94 duplicate its shape); no stub record (F-62, F-96 would test nothing but emptiness).

---

## Record dossiers

### 1. `F-134` — Sienna IM — Sienna Biodiversity Private Credit Fund

**Why selected.** The nearest thing in the corpus to a conventional private fund with an unambiguous Nature mandate — and precisely for that reason the sharpest test of B2. Europe's first dedicated biodiversity private-debt mandate, `scope: core`, `confidence: high`, five independent sources including an EIF press release. Yet the record's own `payer_obligation` states there is no Nature-bound payment obligation of any third party at all.

**Stress-test dimension.** B2.2/B2.3 — a strong Nature *mandate* with an evidenced *allocation* but no evidenced payment whose object is Nature. C3/C4 — biodiversity enters through the interest rate, which is a `terms` relationship and therefore has **no Nature Payer by construction**; the model must be able to record "no payer" here as `not_applicable`, not as `unknown` and not as `none`. E6 — an EIF guarantee is a risk-bearing relationship, neither capital nor payment. C7 — two different conditionalities coexist (`performance` on the interest step, `risk_event` on the guarantee). Part F — the investor return source is interest and principal from borrower operating economics, i.e. conventional revenue inside a possibly qualifying Object (B5).

**Relevant legacy fields.** `type` (dedicated biodiversity private-debt mandate); `size` (€200M target / €100M Malakoff Humanis commitment / €60M EIF guarantee — three different economic types in one string); `instrument` (sustainability-linked loan terms, MSA.km² proxy, guarantee purpose); `flow` (`Zins und Tilgung der Kreditnehmer; Zinsanpassung nach Biodiversitäts-Zielerreichung`); `payer_obligation` (explicit negative); `anchor: contract`; `capital: blended`; `nature_thesis: bio_onground`; `enabler_ref: none`; `note` (HÄRTEGRAD hart, explicit cross-reference to F-40 as the sovereign analogue, four named open items).

**Evidence limitations already visible.** Final close volume unknown. Borrower composition unknown. MSA.km² proxy design unspecified. Size of the interest adjustment unspecified. Whether any loan has actually been made is not stated. The €100M commitment is a commitment, not raised capital.

---

### 2. `F-04` — Mirova Sustainable Land Management Fund (MSLF1 + MSLF2)

**Why selected.** The record explicitly covers **two fund generations in one row** (`MSLF1 frühere Generation`). It is the cleanest available test of whether the minimum model can preserve object identity at all under D2, and of what happens to a legacy record that is not one Object.

**Stress-test dimension.** D2 — Object boundary: MSLF1 and MSLF2 transact with different external counterparties at different times; one legacy record cannot be one canonical Object without either dropping a generation or merging two capital stacks. B2 — the stated `flow` is `nachhaltige Agrar-/Forst-Erträge`, i.e. conventional land-use revenue; B4 says that does not qualify on its own, so the qualifying relationship must be found elsewhere or the record does not qualify. Part E — `capital: blended` collapses a stack that the `size` field actually itemises (SIFI junior tranche, Allianz France, BNP Paribas Cardif, Proparco, FMO, GCF FP263): concessional, commercial and DFI capital with different return expectations behind one enum value. Part H — `enabler_ref: VCM` with no carbon revenue anywhere in the record: a market label attached to an Object whose evidenced economics do not mention that market.

**Relevant legacy fields.** `size` (first close, target, named tranche investors, GCF project number, and a second fund generation); `capital: blended`; `flow`; `payer_obligation: Commodity-Abnehmer` (four words naming a counterparty class for a conventional revenue relation); `enabler_ref: VCM`; `mismatch` = YAML boolean `false` (serialisation defect from unquoted `no`); `sources` includes an internal claims-register ID and a vault validation wikilink.

**Evidence limitations already visible.** MSLF1 has no size, date, close or investor evidence in the record at all. MSLF2 final close is stated as outstanding as of `updated: 2026-07-02`. Junior/senior tranche sizes are not separated. No named commodity offtaker. No evidence linking the VCM reference to any revenue.

---

### 3. `F-10` — World Bank Amazon Reforestation-Linked Outcome Bond

**Why selected.** The most economically decomposable single record in the corpus and the hardest Payer problem in the pilot. An IBRD bond whose variable coupon is linked to Carbon Removal Units generated by a *different* Object (`F-12` Mombak), with ~$36M of capital routed through HSBC to that developer.

**Stress-test dimension.** D3/D4 — no automatic look-through: the bond does not inherit Mombak's Legs, but the CRU relationship must be representable because it establishes the qualifying economics; this is exactly the contractual-terms exception and the pilot should show whether D4 is sufficient. E2/E4 — the record itself says the outcome payer is *structurally IBRD*, which is a `self` payer mode, not an external buyer. C3 — is the investor's variable coupon `existence` (paid for a carbon outcome) or `terms` (a financing term modulated by a Nature outcome)? The answer decides whether this record has a Nature Payer at all. C7 — `performance` conditionality, with an explicit milestone structure. F8 — `$225M` issuance and `~$36M` mobilised capital are different economic types and the record says so.

**Relevant legacy fields.** `size` ($225M, 9-year, issue date, maturity date); `instrument` (variable coupon portion tied to CRUs); `flow` (fixed portion guaranteed, variable portion CRU-performance, $36M mobilised via HSBC); `payer_obligation` (IBRD as issuer, outcome payer structurally IBRD, ecological risk via Mombak milestones); `market_role: instrument`; `enabler_ref: contract (World Bank)`; `note` (direct link to F-12).

**Evidence limitations already visible.** CRU volumes, strike levels and the split between fixed and variable coupon are not stated. Whether any variable coupon has been paid is not stated. The Mombak milestone schedule is referenced but not described. `updated: 2026-06-10` is the oldest date in the pilot; realisation status is stale by construction.

---

### 4. `F-116` — FRB Catalyst Facility — Blue Forest

**Why selected.** A pooled facility sitting one level above an instrument (`F-115` Forest Resilience Bond) that is itself a separate legacy record. It is the pilot's test of nesting, and its revenue source — beneficiary payments for avoided wildfire and watershed damage — is the one candidate revenue category that does not map onto carbon, biodiversity credits or commodity output.

**Stress-test dimension.** D2/D3 — Facility → FRB → project: which levels are Objects, and does the facility inherit the FRB's beneficiary Legs? D5 — the facility's counterparties are described portfolio-wide (`Beneficiaries … portfolioweit`), so granularity must stop at the evidenced level rather than manufacture per-project payer Legs. Part F — tests whether "ecosystem-service payment" and "public payment/cost-share" are genuinely distinct categories, since USFS cost-share and utility beneficiary agreements sit in the same revenue stack. B2.3 — the object of payment is water security and avoided wildfire loss; whether that is a "Nature-related asset, activity, outcome or obligation as such" is a real constitutional question, not a coding convenience.

**Relevant legacy fields.** `size` (≥$50M expected financing; ~$12M raised in 2023 — two different economic types, and the $12M is attributed to Blue Forest the sponsor, not clearly to the facility); `instrument`; `flow` (beneficiary repayments across a portfolio; investor return; biodiversity as co-benefit); `payer_obligation` (beneficiary classes + USFS cost-share); `enabler_ref: contract (beneficiary agreements) + USFS cost-share`; `note` (named projects: Upper Mokelumne I, Rogue Valley I completed, Upper Wenatchee I).

**Evidence limitations already visible.** No close, no fund size, no investor names, no return level. Whether the facility itself has capital, as opposed to being an announced structure, is not clearly evidenced. The $12M raise predates the facility description by two years and may belong to a different entity level. `Rogue Valley I (completed)` is the only realisation datum and it belongs to F-115, not to this record.

---

### 5. `F-37` — BTG Pactual TIG Reforestation Strategy

**Why selected.** The corpus's reference case for mixed economics, and the record where B4/B5 has to do real work. Timber revenue as the floor, carbon removal offtakes as the upside, with two named buyers and two dated horizons.

**Stress-test dimension.** B4/B5 — timber revenue must remain `none` on its Nature Relationship even though it sits inside an Object that qualifies through the carbon offtakes; the pilot must show whether the model can hold that line without either contaminating the timber Leg or amputating it. Part F — the sharpest available test of whether **investor return source** can be distinguished from **vehicle revenue source**: investors receive fund returns; the fund receives timber sales and CRU sales; those are different questions with different answers. F7.7 — there is no Nature-attributable share of the $1.24B and the record does not offer one. E3 — Payer `identified` twice over (Microsoft, Meta) with contract end-dates but no contracted volumes-to-date or realised delivery.

**Relevant legacy fields.** `size` ($1.24B final close, April 2026 — a single clean amount, rare in this corpus); `instrument` (land + commercial tree farms + restoration + removal offtakes); `flow` (`Timber (Floor) + Removal Credits (Microsoft 8M bis 2043, Meta 1,3M bis 2038); Verra VM0047 Erstausgabe`); `payer_obligation` (named offtakers, dated contracts); `nature_thesis: timber_agri_yield` on a record whose qualifying economics are carbon; `enabler_ref: VCM (offtake)`; `note` (ENRICHMENT — independent second-source confirmation of the close, explicitly flagged as no new datapoint).

**Evidence limitations already visible.** No split between timber and carbon revenue, in value or in expected share. Contract prices unknown. `Verra VM0047 Erstausgabe` implies a first issuance but no issued volume is given. Whether any offtake payment has been received is unstated. Land ownership vs lease is unstated, which matters for whether asset appreciation is a third return source.

---

### 6. `F-97` — Chestnut Carbon

**Why selected.** The single best test of **B8** in the corpus. Biodiversity is verified (FSC Verified Impact for Biodiversity Conservation) and priced as a premium — but on the carbon tonne. The record's own language is unusually precise about this: biodiversity is `Passagier auf der Carbon-Tonne … 'Tip, nicht Bill'`.

**Stress-test dimension.** B8 — a certification/sustainability attribute that affects price does **not** by itself create a `terms` relationship on the commodity Leg, and does not create a separate `existence` Leg unless evidence separates an identifiable payment component. The pilot must produce `none` on the biodiversity dimension of the carbon Leg and record the premium as an attribute, not a payment. A model that yields "biodiversity revenue: yes" here is wrong. Part F — tests whether "carbon-related payment/revenue" and "biodiversity-related payment/revenue" are cleanly separable at Leg level. I — the ~30 % premium figure comes from a Sylvera market claim that the record itself flags as **not Chestnut-specific**: an explicit test of whether evidence linkage can be recorded honestly at observation level.

**Relevant legacy fields.** `size` (>46.7M trees, >70,000 acres, Microsoft offtake >7 Mt over 25 years, Kimmeridge-backed — an asset measure, a contract measure and a sponsor in one string); `instrument` (Verra ARR + IFM; FSC Verified Impact); `flow` (removal credits, named/dated; verified biodiversity as quality/premium layer on the tonne); `payer_obligation` (Microsoft, named/dated, voluntary net-zero self-commitment); `anchor: contract`; `enabler_ref: VCM (offtake) + FSC Verified Impact (Biodiversity)`; `sources[2]` carries its own scope caveat.

**Evidence limitations already visible.** No fund/vehicle capital figure at all — Kimmeridge backing is named but unquantified, so the capital side is nearly empty while the revenue side is rich. Offtake price unknown. Delivered volume to date unknown. The premium is a market-level claim, not an observed Chestnut price. Whether Chestnut is a Vehicle (own capital) or only an operating company is not settled by the record.

---

### 7. `F-128` — Columbia Threadneedle Real Estate — Carlshead Farm (Threadneedle Property Unit Trust)

**Why selected.** A regulated-market-dependent biodiversity revenue stream **inside a generalist open-ended property unit trust**. The habitat bank is not the vehicle; it is a position in a vehicle. This is the pilot's hardest Object-boundary case and its cleanest mandate-created-Payer case.

**Stress-test dimension.** D2 — is the Object the Threadneedle Property Unit Trust, the Carlshead Farm asset, or the habitat bank? External counterparties transact at the asset level (unit sales to developers) and at the trust level (unit-holder subscriptions), which under D2 implies more than one Object from one legacy record. Part H — the strongest `revenue source depends on mechanism` case: the Environment Act 2021 BNG duty creates the buyer, and the record dates both the duty (Feb 2024) and its extension (Nov 2026). Part G — Payer `class identified` (BNG-obligated developers in England) with Payment Driver `obligation`, Payer Benefit `permission`, Binding Instrument split between statute (the duty) and the Conservation Covenant (30 years on the land). B5 — farmland/tenancy revenue coexists with BNG revenue; carbon, ecotourism and power generation are announced future layers that must **not** be recorded as revenue relationships.

**Relevant legacy fields.** `size` (198 ha total, 365 acres under covenant, 984 off-site units, ~£17M expected revenue over 10 years, purchase price not published, manager AUM $662bn explicitly flagged as not fund volume); `instrument`; `flow` (unit sales + tenancy/agricultural revenue); `payer_obligation` (statutory duty, dates, covenant term); `anchor: mandate`; `market_role: instrument` on something the `type` calls a habitat bank inside a unit trust; `enabler_ref: E-02` (one of only two records using the enabler register key); `note` (HÄRTEGRAD hart, oversupply cross-reference A9.24, explicit open items).

**Evidence limitations already visible.** Purchase price, the trust's share of the asset and the covenant term are unpublished. The ~£17M is a projection, not contracted or realised revenue, and the note itself withholds promotion of that figure until a first unit sale. No unit has been evidenced as sold. Farmland revenue is unquantified.

---

### 8. `F-114` — ProFloresta+ Amazon Restoration Auction (Petrobras/BNDES)

**Why selected.** The pilot's B1 test. A state oil company providing long-term guaranteed offtake, a development bank providing ~1 % concessional debt, and a transparent auction producing three cleared prices with three named winners. It is unmistakably economic machinery — and it may not be a Vehicle or a Mechanism.

**Stress-test dimension.** B1 — an auction plus an offtake programme has no capital of its own (not a Vehicle) and is not obviously a system of rules under which money passes between third parties (Mechanism), though it may be one. A4 — Petrobras is on the *paying* side; the directionality rule says the universe of obligated payers does not enter the database, so the qualifying Object here may be each winning developer rather than the auction. Part E/F — public payment and concessional capital arrive together from two different state actors with different functions; `capital: public` cannot hold both. E8/E10 — Payment Driver for a state oil company purchasing restoration credits is neither plainly `obligation` nor plainly `discretionary`; Binding Instrument is a long-term offtake contract whose terms are unpublished. F8 — the record's only amounts are unit prices and a credit volume; there is no capital amount at all.

**Relevant legacy fields.** `size` (5M credits; three clearing prices $55.33 / $55.76 / $73.82 with three named winners); `instrument` (guaranteed long-term offtake; BNDES ~1 % p.a., up to 25 years, 5-year grace); `flow` (public offtake de-risks revenue, concessional debt de-risks capital); `payer_obligation` (`hergestellter Payer` — manufactured payer); `anchor: sovereign`; `capital: public`; `market_role: instrument`; `confidence: high`.

**Evidence limitations already visible.** **One source**, itself an aggregator link reached via a secondary newsletter. No contract volumes per winner, no tenor, no delivery schedule, no loan sizes. `confidence: high` on that evidence base is itself a finding for Part L. Whether the auction is a repeatable programme or a one-off is not stated.

---

### 9. `F-121` — WWF France — Nature Impact

**Why selected.** The pilot's non-return-capital case, and its cleanest candidate for a qualifying `existence` payment where the payer is also the capital provider (E5). Corporate *mécénat* contributions fund conservation, restoration and management; Obligation Réelle Environnementale contracts bind the land.

**Stress-test dimension.** E5 — capital provider and Payer coincide; the model must express that without collapsing the two concepts. E10 — ORE is a rare private-law durable Nature covenant and is the clearest Binding Instrument in the pilot, distinct from both statute and ordinary contract. Part E — return expectation is `no financial return expected`, which must be recorded as an evidenced state, not inferred from "it is an NGO". B1 — a `fund` operated by an NGO with no investor return: is it a Vehicle (own capital through which money passes — yes) or a grant programme? Part F — tests whether "philanthropic/non-return funding" belongs in the *revenue-source* vocabulary at all, or whether it is purely a capital-side fact. Legacy pathology: this record carries the corpus's only `quadrant: protection`.

**Relevant legacy fields.** `size` (€40M target over 10 years; ≥70 % to project holders; ~15,000 ha; ~400,000 t CO2 over 30 years — a capital target, an allocation rule and two impact projections in one string); `instrument` (mécénat first corporate, later local authorities and donors; ORE contracts); `flow` (`Ökosystemleistungen (Biodiversität + Carbon); kein handelbares Produkt`); `payer_obligation` (contributeurs selected by WWF; ORE as durable legal contract); `capital: philanthropic`; `anchor: contract`; `status: needs_review`; `enabler_ref: ORE (…Loi Biodiversité 2016)`.

**Evidence limitations already visible.** No contributor is named. No amount raised to date. Two sources, one of them the sponsor's own website. Whether any ORE has been signed is not stated. The CO2 projection sits alongside a stated absence of any tradable product, so its economic status is unclear.

---

### 10. `F-108` — Rebalance Earth (RE Darwin Fund)

**Why selected.** A raising vehicle that has nevertheless already deployed. The record states a £150M target, seed capital, a first investment in March 2026, and — explicitly — that no first close is evidenced. That combination is exactly what a single lifecycle enum cannot represent.

**Stress-test dimension.** Part C lifecycle — fundraising state (`raising`, no first close), operating/deployment state (one investment made), Vehicle existence (evidenced), and investor accessibility (open to target LPs) are four independent facts in one record and the model must keep them independent. B2.2 — nature-as-a-service contracts with beneficiaries are asserted but the record itself says the per-catchment payer contracts are thinly evidenced (`Payer-Verträge pro Catchment noch dünn belegt`): the qualification test must be able to return `unresolved` rather than being forced to true or false. Part F — the paid-for thing is a water/resilience outcome with biodiversity as co-benefit, which is the same categorisation problem as F-116 arriving from a different direction (fund rather than facility, UK rather than US, utility contracts rather than cost-share).

**Relevant legacy fields.** `size` (£150M target; seed capital; first investment Great Yellow March 2026; `kein First Close belegt`); `instrument`; `flow` (service fees for water/resilience outcomes; biodiversity as co-benefit); `payer_obligation` (beneficiaries via contracts; pension funds as target LPs — a payer class and an investor class in one field); `market_role: fund`; `nature_thesis: mixed`; `enabler_ref: none`; `status: verified` with `confidence: medium`.

**Evidence limitations already visible.** No first close. No named beneficiary counterparty and no contract. Great Yellow investment size unstated. Seed capital size unstated. The £1bn UK catchment ambition in source 3 belongs to a market narrative, not to this vehicle. `updated: 2026-07-08`, so the raising state is 7 weeks stale at profiling date.

---

### 11. `F-118` — RE.bound Resilience Bond (Program)

**Why selected.** The pilot's negative case, and the only way to test F12 (`Silence is not failure`) against a record where failure is actually documented rather than inferred. Never issued, ten years after the blueprint, with a stated structural reason: catastrophe models could not attribute expected-loss reduction to natural capital robustly enough.

**Stress-test dimension.** Part C lifecycle — a Vehicle that does not exist. `existence` itself must be a representable dimension, distinct from "closed" and from "unknown". B1/B6 — B6 permits prospective structures where the Vehicle and the qualifying relationship are sufficiently identifiable; a framework with only illustrative examples and no transaction is the boundary case for that permission. E3 — Payer `none` is the correct state here and the evidence supports it (`Kein Payer fand sich → nie emittiert`), which makes this the pilot's only record where `none` is defensible rather than a silence. F12 — the failure claim is evidenced (a named trade publication confirming non-issuance) and dated, so the model must be able to attach a verification basis to a negative statement.

**Relevant legacy fields.** `type` (`Konzeptionelles Framework … NIE EMITTIERT.` — the lifecycle state is inside the type field); `size` (`keine Emission — Framework/Blueprint; … nur illustrative Beispiele, keine realen Transaktionen`); `instrument` (resilience rebate mechanism, described in full); `flow` (sponsor pays cat-bond premium → project reduces expected loss → rebate finances project); `payer_obligation` (insurance sponsor via premium — voluntary, contractual; no payer was found); `mismatch: yes` with the structural diagnosis; `scope: adjacent`; `confidence: high`; four sources including one that explicitly confirms non-issuance.

**Evidence limitations already visible.** Everything economic is counterfactual: there are no amounts, no counterparties, no dates other than programme publications (2015–2017). The `confidence: high` applies to the *non-existence*, not to any economic content. Whether the programme is formally discontinued or merely dormant is not stated.

---

### 12. `F-122` — The Landbanking Group — Nature Equity (landler.io)

**Why selected.** The record most likely to fail B1 and A4 simultaneously, and the only record in the corpus whose `market_role` broke the vocabulary (`enabler/operator (Plattform/Infrastruktur + proposed asset class)`). A natural-capital accounting platform issuing "Nature Equity" units referenced to a Natural Capital Account, sold to insetting buyers who book them as IAS 38 intangibles.

**Stress-test dimension.** B1 — a platform is neither a Vehicle (its own capital is venture funding for the *company*, not capital passing through to Nature) nor obviously a Mechanism (its rulebook is proprietary and emergent, `eigener Standard-in-Entstehung`). A4 — the qualifying side is the receiving/organising/intermediation side; a platform that issues units on behalf of landholders may be an intermediation structure, which would qualify, or a software vendor, which would not. B3 — `an announced ambition` and `a proposed asset class` are explicitly insufficient. Part E — the capital evidenced ($11M seed + €4.75M) is **corporate venture capital into the company**, not capital into any Nature structure; the model must not let a company financing round appear as Vehicle capital. Part H — `enabler_ref` names a standard that does not yet exist plus an accounting standard (IAS 38), testing whether "mechanism" and "accounting treatment" are distinguishable.

**Relevant legacy fields.** `size` (company financing rounds + >2M ha + >30 customers — three incommensurable measures); `instrument` (Nature Equity uplift/conservation units, NCA reference, NAPA forward contracts, IAS 38 booking); `flow` (sale of uplift/conservation units to insetting buyers); `payer_obligation` (insetting buyers via NAPA contract + supply-chain self-interest; company itself VC-financed — payer and capital provider in one string, deliberately); `quadrant: unclear`; `mismatch: yes` (`value-without-payer-Archetyp`); `status: needs_review`; `scope: adjacent`; `note` records a documented reversal of an earlier exclusion decision.

**Evidence limitations already visible.** No named buyer. No transacted volume or value. No unit price. `>2M ha / >30 Kunden` is platform coverage, not evidence of payment. The NAPA contract form is not described. The note records that inclusion followed an instruction after an earlier exclusion, i.e. the record's presence is a discovery-process fact and should be visible as one.

---

## What the selection is not

- It is not a shortlist of the twelve most important structures in the corpus.
- It is not balanced by geography, instrument type, size or vintage, and no proportion computed over these twelve may be extended to the other 122 records (F7.1, F7.2).
- It contains four records where the expected outcome is qualification failure or non-resolution (`F-114`, `F-122`, `F-134`, `F-118`). That over-weighting is deliberate: a pilot composed of clean cases would validate a model that cannot carry the corpus.
