# Enabler-Markets Register — Import Record and Mechanical Profile

```
STATUS: IMPORT RECORD — mechanical profile only
```

**Authority:** Product Decision **P-08** (2026-08-26) — import as a second immutable legacy input for migration
**File:** `database/legacy/enabler_markets_register.yaml.md` (499 lines, 49,365 bytes)
**Source:** the maintainer's working register, v0.7, `updated: 2026-08-21`
**Imported:** 2026-08-26, unmodified, byte-for-byte
**Records:** 23, `E-01` … `E-23`, no gaps

**This document is mechanical.** It counts what is in the file. It makes no qualification assessment, asserts no canonical Mechanism status, and does not interpret any record. Under P-08 and CM-03b these records are **candidates only**.

---

## 1. What was imported, and on what terms

The register is Role 0 of the maintainer's own market classification: the *regimes* — rules, compliance markets, certification and liability frameworks — that manufacture an obligation, a payer or a recognised unit. Its own front matter states they are not investable.

It is imported on exactly the terms that govern `nature_funds_register.yaml.md`:

- **Immutable.** Never modified in place. Corrections are made in the maintainer's source and re-imported.
- **Non-governing.** Its fields — `regime_type`, `anchor`, `manufactures`, `maturity`, `status`, `confidence`, `quadrant_role`, `hypotheses_ref` — carry no canonical weight. They are lineage.
- **Candidacy, not qualification.** Entry into the Object population requires canonical B1/B2 on evidence. B1's rule-system requirement (repeatability, rule set, governance) is not weakened to produce a positive test (CM-02a).

**Coverage boundary:** this is a documented register, not a census of Nature market regimes. It reflects what the maintainer has recorded, weighted toward jurisdictions and instruments in view. It carries no completeness claim, and none may be made on its behalf.

---

## 2. Field inventory

All 16 fields are present on all 23 records — 100% structural completeness.

| Field | Present | Kind |
|---|---|---|
| `id`, `name` | 23/23 | identifier |
| `regime_type`, `market`, `anchor`, `manufactures`, `maturity`, `status` | 23/23 | classification |
| `jurisdiction`, `confidence`, `updated` | 23/23 | descriptive |
| `quadrant_role`, `hypotheses_ref`, `used_by`, `note` | 23/23 | analytical / free text |
| `sources` | 23/23 | evidence |

Structural completeness is not evidential completeness. As with the funds register, the fields that would carry the analysis are the free-text ones.

---

## 3. Value distributions

**`regime_type`** — compliance 7 · PES 5 · certification 3 · mandate 3 · standard 3 · liability 1 · sovereign 1

**`market`** — biodiversity 10 · carbon 5 · multi 5 · water 1 · wetlands 1 · forest 1

**`anchor`** — mandate 10 · standard 9 · sovereign 3 · liability 1

**`manufactures`** (multi-valued) — payer 13 · obligation 10 · tradable_unit 10 · eligibility_classification 3 · authorization 2 · market_infrastructure 1

**`status`** — live 11 · established 9 · emerging 3

**`maturity`** — established 8 · nascent 8 · consolidating 3 · mature 2 · fragmenting 2

**`confidence`** — high 14 · medium 9 · low 0

**`jurisdiction`** spans the EU, UK, Germany, France, Switzerland, US, Australia, Costa Rica, Ecuador and multilateral regimes.

---

## 4. Schema drift in the source — three fields declared narrower than they are used

The register's own schema table declares vocabularies that the data exceeds. This is not an error to correct in the immutable file; it is a fact the migration must handle.

| Field | Declared in the schema table | Also present in the data |
|---|---|---|
| `maturity` | consolidating / fragmenting / nascent | **`established` (8), `mature` (2)** — 10 of 23 records |
| `manufactures` | obligation / tradable_unit / payer / authorization | **`eligibility_classification` (3), `market_infrastructure` (1)** |
| `market` | carbon / biodiversity / wetlands / multi | **`water` (1), `forest` (1)** |

`maturity` is the significant one: 43% of records carry a value the schema does not define, and `established` also appears as a `status` value, so the two dimensions are not cleanly separated in the source. **No enum from this register may be mapped mechanically.**

---

## 5. The cross-reference finding — `enabler_ref` does not link the registers

The funds register's `enabler_ref` field was expected to be the join. It is not.

| | Count |
|---|---|
| Funds records citing an `E-nn` register ID | **2** (both `E-02`) |
| Funds records with `enabler_ref: none` (or a `none (…)` variant) | 48 |
| Funds records with free-text market or instrument names | 84 |
| Enabler IDs cited by at least one funds record | **1 of 23** |
| Enabler IDs never cited | **22 of 23** |
| Cited IDs missing from the register | 0 |

The free-text values are market names, standard names, contract descriptions and mixed strings — `VCM` (29), `sovereign` (11), `US Wetland/Conservation Banking (CWA §404 / ESA)` (4), `VCM (RSCF-Seed-Capital)` (5), and a long tail of one-offs including compound values such as `contract (beneficiary agreements) + USFS cost-share`.

**Consequences for migration:**

1. There is **no machine join** between the two registers. Any Nature Market relationship linking a structure to a regime is a human evidence judgement, made per record.
2. This confirms the v1 field disposition, which classified `enabler_ref` as a field requiring new evidence rather than migration.
3. The absence of a citation is not evidence that no regime applies, and the presence of `E-02` on two records is not evidence that those two are the only BNG-related structures. `used_by` on the enabler side is prose, not a resolvable reference either.
4. The 22 uncited regimes are not thereby out of scope. They are candidates whose relationship to the corpus has never been tested — which is the point of the import.

---

## 6. What this import does not establish

- **No qualified Mechanism.** Zero, before and after the import. Nothing here has been assessed against B1/B2.
- **No count may be published.** Not 23 Mechanisms, not 23 candidates-that-will-qualify, not a proportion. The population that will qualify is unknown and will remain unknown until the records are assessed on evidence.
- **No canonical status change** for any existing record. `F-128`'s `E-02` reference stays `unresolved` (CM-03c).
- **No coverage claim.** See §1.

---

## 7. Record index

| ID | Name | `regime_type` | `market` |
|---|---|---|---|
| E-01 | EU Emissions Trading System (EU ETS) | compliance | carbon |
| E-02 | UK Biodiversity Net Gain (BNG) | mandate | biodiversity |
| E-03 | DE Eingriffsregelung / Ökokonto / Ökopunkte | mandate | biodiversity |
| E-04 | US Wetland Mitigation Banking (CWA §404) | mandate | wetlands |
| E-05 | Paris Agreement Article 6 (6.2 ITMOs / 6.4 PACM) | sovereign | carbon |
| E-06 | EU Carbon Removal & Carbon Farming Certification Framework | certification | carbon |
| E-07 | US Oil Pollution Act / NRDA | liability | multi |
| E-08 | Costa Rica National PES Program | PES | biodiversity |
| E-09 | Ecuador Socio Bosque Program | PES | biodiversity |
| E-10 | France Crédits Biodiversité (ex-SNCRR) | compliance | biodiversity |
| E-11 | EU Carbon Farming Performance Certificates | certification | multi |
| E-12 | MoorFutures | standard | carbon |
| E-13 | Waldaktie | PES | multi |
| E-14 | Streuobstgenussschein | PES | biodiversity |
| E-15 | HeckenScheck | PES | biodiversity |
| E-16 | Barclays Sustainable & Transition Finance Framework for Nature | standard | multi |
| E-17 | EU ESG Rating Providers Regulation (Reg. (EU) 2024/3005) | compliance | carbon |
| E-18 | MDB Common Principles for Tracking Nature Finance | standard | multi |
| E-19 | Cali Fund / multilateral DSI mechanism (CBD Dec. 16/2) | compliance | biodiversity |
| E-20 | Agences de l'eau (France) | compliance | water |
| E-21 | Swiss Federal Forest Act | compliance | forest |
| E-22 | Australia Nature Repair Market | certification | biodiversity |
| E-23 | NSW Biodiversity Offsets Scheme | compliance | biodiversity |

`E-03` is where legacy funds record `F-64` was moved in June 2026 (recorded in `v1_legacy_profile.md`). The move is why `F-64` is absent from the 134.
