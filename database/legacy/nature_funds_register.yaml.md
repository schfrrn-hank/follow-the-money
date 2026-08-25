---
title: Nature Funds & Instruments Register
version: "1.21"
created: 2026-06-10
updated: 2026-08-14
type: register
scope: nature-markets
source_basis: "v0.1 Initial-Import (Notion-Export 2026-06-10) + v0.2 Durchgang 1–3: Stub-Klärung, needs_review-Härtung, Lücken-Schließung (Websearch 2026-06-10)"
---

# Nature Funds & Instruments Register

Laufende Übersicht realer Nature-Finance-Vehikel: sortierbar, vergleichbar, matrix-fähig. Schwester des Claims-Registers, gleiche Disziplin: Quelle und Datum an jedem Datenpunkt, Confidence explizit, Lifecycle statt Einmal-Snapshot.

## Zweck

1. **Übersicht** — wer ist im Markt, mit welchem Instrument, welcher Größe, welchem Payer.
2. **Monitoring** — der Nature-Markets-Intake (conversation-intake v1.1, PDF-Intake v4) erwähnt laufend Instrumente. Hook: wenn ein Report/Post ein Vehikel nennt → Eintrag updaten oder anlegen, `sources` + `updated` anhängen. Analog Claims-Intake.
3. **Matrix-Test** — jeder Eintrag trägt die Anchor-Matrix-Felder (quadrant, anchor, capital, mismatch). Damit lässt sich jeder Fund durch die NI-42-Logik laufen lassen: passen Ecke, Instrument und Kapital zusammen?

## Schema

| Feld | Werte |
|---|---|
| `quadrant` | underwritable / revenue_case / charge / protect / unclear |
| `anchor` | contract (privatrechtl. Offtake/ERPA) / mandate (Regulierung) / standard (privater Standard, z.B. RSPO/FSC) / sovereign (Schutzstatus, Konzession) / voluntary (freiwillige Claims) / none |
| `capital` | institutional / blended / philanthropic / corporate / public / retail |
| `mismatch` | no / watch / yes — Kurzbegründung. Kernfrage: stimmen Ecke, Instrument und Kapital überein? |
| `confidence` | high (Register-Claim oder verifizierte Primärquelle) / medium / low (Einzelquelle oder Import-Zeile ohne Beleg) |
| `status` | verified / needs_review / stub (Import-Zeile ohne belastbare Fakten) |
| `scope` | core / adjacent / out (kein Nature-Vehikel, nur zur Abgrenzung gelistet) |

**Hygiene-Regel:** Einträge mit `status: stub` werden nicht zitiert und nicht gemappt, bis verifiziert. Der Notion-Import enthielt ~1/3 Füll-Zeilen ohne Fakten; die stehen hier als Stubs, nicht als Wissen.

---

## Einträge

```yaml
funds:
  - id: F-01
    name: Goldman Sachs Biodiversity Bond Fund
    type: bond fund (Art. 9 SFDR)
    size: "$300–500M Ziel (Launch Feb 2025; AUM nicht offengelegt)"
    geo: global
    instrument: labeled bonds (use-of-proceeds, ~20%) + unlabeled Corp Bonds mit Biodiversitätsumsatz (~80%)
    flow: Bond-Coupons; Biodiversität nur via Label/Umsatz der Emittenten
    payer_obligation: Bond-Emittenten; keine naturgebundene Obligation im Produkt
    quadrant: unclear
    anchor: voluntary
    capital: institutional
    mismatch: "watch — Biodiversitäts-Claim über Use-of-Proceeds-Label und Umsatz-Screen, kein direkter Payer für Naturoutcome"
    confidence: medium
    status: verified
    scope: core
    market_role: fund
    nature_thesis: label_screen
    enabler_ref: "none"
    sources:
      - "Goldman Sachs AM Pressemitteilung 27.02.2025 (am.gs.com/en-be/advisors/news/press-release/2025/biodiversity-bond)"
      - "ESGDive 03.03.2025 (esgdive.com)"
    updated: 2026-06-10
    note: "Kein direktes Payer-Instrument für Naturoutcome. Gelistet als Beispiel für Label-basiertes institutionelles Produkt."

  - id: F-02
    name: Eurazeo Planetary Boundaries Fund
    type: impact buyout
    size: "€360M raised (Stand März 2026); €750M Ziel"
    geo: Europa
    instrument: equity (buyout); investiert in Unternehmen mit Umweltlösungen (Planetarische Grenzen)
    flow: Umsätze der Portfolio-Firmen (Umweltlösungen)
    payer_obligation: Kunden der Portfolio-Firmen
    quadrant: revenue_case
    anchor: contract
    capital: institutional
    mismatch: "no — verkauft Lösungen, nicht Natur; sauber kommerzielle Ecke"
    confidence: high
    status: verified
    scope: adjacent
    market_role: fund
    nature_thesis: mixed
    enabler_ref: "none"
    sources:
      - "Eurazeo Newsroom: First Close €300M (März 2025) — newsroom.eurazeo.com"
      - "New Private Markets: €360M März 2026 — newprivatemarkets.com"
    updated: 2026-07-17
    note: "ENRICHMENT 2026-07-17 (2026-07-17-Scan, Item A): International Banker/Eurazeo-Artikel (2026-06-30) nennt erste zwei Portfolio-Investments — Bioline AgroSciences/Biocontrol und SMP Energies/Geothermie — sowie ein 20%-IRR-Ziel für den Buyout-Anteil des Fonds. Methodik-Detail: Fund investiert in Unternehmen, die max. 2-5 Planetary Boundaries adressieren (PIK Planetary-Health-Check-Rahmen: 7/9 Boundaries als überschritten gerated)."

  - id: F-03
    name: Rewilding Europe Capital
    type: impact debt (konzes­sionäre Darlehen)
    size: "Kumulatives Portfolio ~€2,4M (>20 SMEs); EIB-Facility €6M; Max €100k/Empfänger"
    geo: Europa
    instrument: Kleinstdarlehen an nature-based SMEs (Ökotourismus, Naturprodukte)
    flow: SME-Umsätze (Tourismus, Naturprodukte)
    payer_obligation: Kunden der SMEs; EIB-Backing auf Facility-Ebene
    quadrant: revenue_case
    anchor: contract
    capital: blended
    mismatch: "no — ehrliches Kleinst-Impact-Debt-Instrument; kein Kostüm"
    confidence: high
    status: verified
    scope: core
    market_role: fund
    nature_thesis: bio_onground
    enabler_ref: "none"
    sources:
      - "EIB Projektdatenbank FP20150607 (eib.org)"
      - "Rewilding Europe Capital Seite (rewildingeurope.com/rewilding-europe-capital/)"
    updated: 2026-06-10
    note: "Sehr kleines Volumen. Kein vergleichbarer Skalierungs-Kandidat zu größeren Funds."

  - id: F-04
    name: Mirova Sustainable Land Management Fund (MSLF1 + MSLF2)
    type: impact fund (equity + debt, blended)
    size: "MSLF2: €100M First Close (2024; SIFI junior, Allianz France, BNP Paribas Cardif, Proparco, FMO); Ziel €350M Ende 2025; GCF FP263. MSLF1 frühere Generation"
    geo: global (Schwerpunkt Emerging Markets)
    instrument: direkte Land-Use-Investments; blended finance Tranchen
    flow: nachhaltige Agrar-/Forst-Erträge
    payer_obligation: Commodity-Abnehmer
    quadrant: revenue_case
    anchor: contract
    capital: blended
    mismatch: no
    confidence: medium
    status: verified
    scope: core
    market_role: fund
    nature_thesis: timber_agri_yield
    enabler_ref: "VCM"
    sources:
      - "Mirova Pressemitteilung Dez 2023 (mirova.com/en/news)"
      - "GCF FP263 (greenclimate.fund/project/fp263)"
      - "FMO Projektseite (fmo.nl/project-detail/64312)"
      - "A8.21 (FfB-Audit)"
      - "Websearch-Validierung 2026-07-02 → [[2026-07-02_Validation_Register-36-Open-Entries]]"
    updated: 2026-07-02
    note: "Mirova ist zugleich Manager des LDN Fund (F-33). MSLF2-Final-Close und Gesamtgröße ausstehend."

  - id: F-05
    name: Greensphere Capital / GAIA Sciences Innovation Fund
    type: nature & biodiversity VC (Early Stage)
    size: "£66,3M First Close (inkl. ~£50M UKIB/National Wealth Fund); £150M Ziel"
    geo: UK (Sitz London; Partnerschaft mit Kew, Norwich Research Park u.a.)
    instrument: VC-Eigenkapital in frühe Unternehmen (Biodiversität, Botanik, Forstwirtschaft, Agrar, Habitat-Restoration)
    flow: VC-Renditen aus Portfolio-Exits; kein direkter Naturoutcome-Cashflow
    payer_obligation: keine naturgebundene; Rendite über Portfolio-Exits
    quadrant: unclear
    anchor: voluntary
    capital: institutional
    mismatch: "watch — Nature-Innovation-VC, kein direkter Naturoutcome-Payer; Ecke hängt von Kommerzialisierung der Portfoliocompanies ab"
    confidence: high
    status: verified
    scope: adjacent
    market_role: fund
    nature_thesis: mixed
    enabler_ref: "none"
    sources:
      - "National Wealth Fund Pressemitteilung: 'UK Infrastructure Bank backs Greensphere Capital' (nationalwealthfund.org.uk)"
      - "New Private Markets: 'Greensphere raises £66m for nature VC fund' (newprivatemarkets.com)"
      - "greenspherecapital.com / Kew.org Exclusivity Agreement"
    updated: 2026-06-10
    note: "Import-Zeile nannte fälschlich 'Reforestation'. Korrekt: Nature-Science-VC. Scope angepasst auf adjacent (kein direktes Naturoutcome-Instrument)."

  - id: F-06
    name: Climate Asset Management
    type: natural capital asset manager (JV HSBC AM × Pollination)
    size: ">$1B Commitments"
    geo: global
    instrument: Natural Capital Funds (regenerative Landwirtschaft, NbS-Carbon)
    flow: Agrar-Erträge, Carbon Credits
    payer_obligation: Commodity-Abnehmer + Carbon-Käufer
    quadrant: revenue_case
    anchor: contract
    capital: institutional
    mismatch: no
    confidence: high
    status: verified
    scope: core
    market_role: fund
    nature_thesis: timber_agri_yield
    enabler_ref: "VCM"
    sources:
      - "A8.21 (HSBC AM $1B via CAM)"
      - "Korrektur: Import-Zeile beschrieb fälschlich Climate-Tech-VC"
    updated: 2026-06-10
    note: "Verwaltet auch Apple Restore Fund (F-09)."

  - id: F-07
    name: Lestari Capital
    type: conservation finance (Supply-Chain-Mechanismen)
    size: n/a
    geo: Südostasien
    instrument: Sustainable Commodities Conservation Mechanism (u.a. RSPO Remediation)
    flow: Conservation-Zahlungen aus Compliance-Verpflichtungen der Lieferketten
    payer_obligation: Unternehmen mit Standard-Verpflichtung (RSPO)
    quadrant: revenue_case
    anchor: standard
    capital: corporate
    mismatch: "no — interessanter Fall: privater Standard erzeugt den Payer (charge-Achse im Kleinen)"
    confidence: medium
    status: verified
    scope: core
    market_role: operator
    nature_thesis: bio_onground
    enabler_ref: "standard (RSPO/Supply-Chain)"
    sources:
      - "Notion-Import 2026-06-10"
      - "Websearch-Validierung 2026-07-02 → [[2026-07-02_Validation_Register-36-Open-Entries]]"
    updated: 2026-07-02

  - id: F-08
    name: Lombard Odier Natural Capital Strategie
    type: listed equity Strategie
    size: "Listed Natural Capital Strategy (via holistiQ, Lombard Odier × Systemiq) + holistiQ Real-Asset-Landrestauration; Größe nicht offengelegt"
    geo: global
    instrument: Aktienportfolio (Bioökonomie/Kreislauf)
    flow: Aktienrenditen
    payer_obligation: keine naturgebundene
    quadrant: unclear
    anchor: voluntary
    capital: retail
    mismatch: "watch — Natural-Capital-Label auf Public-Equity-Vehikel"
    confidence: low
    status: verified
    scope: adjacent
    market_role: fund
    nature_thesis: label_screen
    enabler_ref: "none"
    sources:
      - "Notion-Import 2026-06-10"
      - "Websearch-Validierung 2026-07-02 → [[2026-07-02_Validation_Register-36-Open-Entries]]"
    updated: 2026-07-02
    note: "Stub bleibt — Websearch ergab keine klare Primärquelle für ein spezifisches Lombard Odier Natural Capital Fund-Produkt."

  - id: F-09
    name: Apple Restore Fund
    type: corporate restoration fund
    size: "$400M total ($200M Launch 2021 + $200M Erweiterung April 2023)"
    geo: Brasilien, Paraguay
    instrument: Carbon-Removal-Investments (nachhaltig zertifizierte Working Forests + Restoration)
    flow: Removal Credits an Apple; Ziel 1M tCO2/Jahr auf Spitzenniveau
    payer_obligation: Apple, freiwillig, bilanzgetrieben (Net-Zero-Selbstbindung)
    quadrant: revenue_case
    anchor: voluntary
    capital: corporate
    mismatch: "watch — Payer existiert (Apple), aber Obligation ist freiwillige Selbstbindung, kein Regulierungs- oder Vertragszwang"
    confidence: high
    status: verified
    scope: core
    market_role: fund
    nature_thesis: carbon_removal
    enabler_ref: "VCM"
    sources:
      - "Apple Newsroom April 2023 (apple.com/newsroom/2023/04/apple-expands-innovative-restore-fund-for-carbon-removal/)"
      - "Climate Asset Management Pressemitteilung (climateassetmanagement.com)"
    updated: 2026-06-10
    note: "Manager: Climate Asset Management (F-06). 150.000 acres Working Forests + 100.000 acres native Forests/Grasslands/Wetlands."

  - id: F-10
    name: World Bank Amazon Reforestation-Linked Outcome Bond
    type: outcome bond (IBRD)
    size: "$225M (9-jährig, IBRD-Emission 13.08.2024, fällig 31.07.2033)"
    geo: Brasilien (Amazon)
    instrument: "IBRD-Bond mit variablem Coupon-Anteil, gekoppelt an Carbon Removal Units (CRUs) aus Mombak-Reforestation"
    flow: "Fixer Coupon-Anteil (garantiert) + variabler Anteil (CRU-Performance). ~$36M Kapital mobilisiert via HSBC an Mombak."
    payer_obligation: "IBRD (Bond-Emission); Outcome-Payer ist strukturell IBRD, Naturoutcome-Risiko via Mombak-Milestones"
    quadrant: revenue_case
    anchor: contract
    capital: institutional
    mismatch: "watch — Ecke wird durch Carbon gehalten; ohne CRU-Infrastruktur kein Produkt (Parallele Spekboom F-39)"
    confidence: high
    status: verified
    scope: core
    market_role: instrument
    nature_thesis: carbon_removal
    enabler_ref: "contract (World Bank)"
    sources:
      - "World Bank Pressemitteilung 20.08.2024 (worldbank.org/en/news/press-release/2024/08/20)"
      - "World Bank Feature 12.08.2024 (worldbank.org/en/news/feature/2024/08/12)"
      - "Clifford Chance Advisory Note (cliffordchance.com)"
    updated: 2026-06-10
    note: "Erster Bond weltweit, der Investorenrendite an Carbon Removal (nicht Avoidance) koppelt. Direktverbindung zu Mombak (F-12)."

  - id: F-11
    name: Wildlife Conservation Bond (Rhino Bond)
    type: outcome bond
    size: "$150M (5-Jahres-WB-Bond); ~153.000 ha; GEF-Erfolgszahlung Cap $13,76M ≈ 9,17% des Principals"
    geo: Südafrika
    instrument: Coupon-Verzicht finanziert Conservation; Erfolgszahlung an Rhino-Population gekoppelt (Baseline −3,7%/Jahr → Ziel +4% CAGR über Bond-Laufzeit)
    flow: keiner im Marktsinn; GEF trägt ökologisches Performance-Risiko
    payer_obligation: GEF (öffentlich); Investoren tragen kein Biodiversitätsrisiko
    quadrant: protect
    anchor: none
    capital: public
    mismatch: "yes — protect-it-Patch im underwritable-Kostüm; Coupon-Verzicht ≈ $10-15M Conservation Grant"
    confidence: high
    status: verified
    scope: core
    market_role: instrument
    nature_thesis: bio_onground
    enabler_ref: "none (GEF)"
    sources:
      - "A4.20 (Conway)"
      - "Toth 'Nature Finance in Action' 2026-05-25 (zit. World Bank Implementation Report Mai 2025: 8% Wachstumsrate, übertrifft 4%-CAGR-Ziel) — Source Note TOTH-NATURE-FINANCE-ACTION-2026-05 [media, korroborierend]"
    updated: 2026-06-15
    note: "Performance-Update via Toth (sekundär, media): WB-Report Mai 2025 meldet 8% Rhino-Populationswachstum gegen +4%-CAGR-Ziel. Korroborierend, nicht autoritativ — bei Bedarf gegen WB-Primärquelle prüfen."

  - id: F-12
    name: Mombak
    type: ARR-Developer (Amazonas-Reforestation)
    size: "$200M total raised (Series A $30M: Union Square Ventures lead; Kaszek, Bain Capital, AXA IM Alts, Lowercarbon, Copa Investimentos)"
    geo: Brasilien (Amazon)
    instrument: Native Reforestation + Carbon Removal Units (Verra VM0047)
    flow: "Removal Credits: Microsoft Offtake bis 1,5M CRU (benannt, datiert); $150M in unterzeichneten Offtake-Verträgen (Stand 2024)"
    payer_obligation: Corporate-Offtaker (Microsoft Primärvertrag verifiziert; Google, Meta, McLaren weitere Käufer)
    quadrant: revenue_case
    anchor: contract
    capital: institutional
    mismatch: "no — benannte Offtaker, datierte Verträge; Contract-Stack trägt"
    confidence: high
    status: verified
    scope: core
    market_role: operator
    nature_thesis: carbon_removal
    enabler_ref: "VCM"
    sources:
      - "ESG Today: 'Microsoft Signs One of the Largest-Ever Nature-Based Deals' (esgtoday.com)"
      - "ESG News: 'Brazil's Mombak Raises $30 Million' (esgnews.com)"
      - "World Bank Feature 12.08.2024 (F-10 Verbindung)"
    updated: 2026-06-10
    note: "Projektpartner des World Bank Amazon Outcome Bond (F-10). Korrektur v0.1: capital war 'corporate' → 'institutional' (VC-Investorenbasis)."

  - id: F-13
    name: Terra Natural Capital
    type: environmental commodities investment company
    size: "n/a (nicht offengelegt; hält langfristige Credit-Supply-Vereinbarungen)"
    geo: "global (Schwerpunkt NbS Carbon Removal: Mangroven, Aufforstung)"
    instrument: "Flexible Projektfinanzierung (Darlehen + Equity) für Carbon-Removal- und Emissions-Reduktions-Projekte; hält langfristige Credit-Supply-Vereinbarungen"
    flow: Carbon Credits (Nature-based Removal + Reduktion)
    payer_obligation: Corporate-Credit-Käufer
    quadrant: revenue_case
    anchor: contract
    capital: institutional
    mismatch: "watch — Obligation über langfristige Supply-Agreements, aber VCM-Abhängigkeit; CORSIA-Shift würde Anker härten"
    confidence: medium
    status: verified
    scope: core
    market_role: fund
    nature_thesis: carbon_removal
    enabler_ref: "VCM"
    sources:
      - "BusinessWire 17.01.2024: 'Terra Natural Capital Launches to Invest in Scaling Carbon Projects' (businesswire.com/news/home/20240117302493)"
      - "Bain Capital Partnership Strategies Pressemitteilung (baincapital.com/news/terra-natural-capital-launches)"
      - "terranaturalcapital.com"
    updated: 2026-06-10
    note: "Backed by Pala Investments + Bain Capital Partnership Strategies. Gründer: Stephen Gill + Erica Vertefeuille. Import-Zeile war komplett leer → verifiziert und ausgefüllt."

  - id: F-14
    name: Milkywire
    type: Spenden-/Impact-Plattform
    size: n/a
    geo: global
    instrument: Spenden, Impact-Funding
    flow: n/a
    payer_obligation: freiwillige Geber
    quadrant: protect
    anchor: voluntary
    capital: philanthropic
    mismatch: "no — ehrlich philanthropisch, kein Kostüm"
    confidence: low
    status: verified
    scope: out
    market_role: operator
    nature_thesis: mixed
    enabler_ref: "none"
    sources:
      - "Notion-Import 2026-06-10"
      - "Websearch-Validierung 2026-07-02 → [[2026-07-02_Validation_Register-36-Open-Entries]]"
    updated: 2026-07-02

  - id: F-15
    name: Walden (walden.earth)
    type: nature-based project co-developer und Investitionsplattform
    size: "n/a (kein offengelegter Fondsgröße; kein traditioneller Fonds)"
    geo: global
    instrument: "Projektentwicklung + -finanzierung (Carbon, Biodiversität); verbindet Capital Partners, Operating Partners und Corporate Partners für NbS-Investments"
    flow: Carbon Credits, Biodiversity Credits; Rendite via Projektbeteiligung
    payer_obligation: Corporate Partners (Offtakes), Capital Partners (Investitionsrendite)
    quadrant: revenue_case
    anchor: voluntary
    capital: blended
    mismatch: "watch — kein Fonds im klassischen Sinn; Obligation über Offtake-Verträge und Credit-Käufe, aber VCM-abhängig"
    confidence: medium
    status: verified
    scope: core
    market_role: operator
    nature_thesis: mixed
    enabler_ref: "VCM"
    sources:
      - "walden.earth (direkt abgerufen 2026-06-10)"
    updated: 2026-06-10
    note: "Import-Zeile war komplett leer. Verifiziert via Website-Direktabruf. Kein traditioneller Fonds, sondern Plattform mit aktiver Projektentwicklung."

  # F-19 GELÖSCHT (v0.2): Global Carbon Credit Corp — kein belegbares Vehikel mit Nature-Bezug auffindbar.
  # Websearch ergab keine glaubwürdige Entität dieses Namens in Nature Finance / VCM.
  # Changelog: gelöscht 2026-06-10.

  - id: F-16
    name: Carbon Growth Partners
    type: carbon investment fund
    size: ">$230M investiert (AUD 344M; 37 Mt CO2e); Fund II $32M First Close (Nov 2022) / $200M Ziel; Fund I (Carbon Growth Opportunities Fund) seit Juli 2021"
    geo: global (Sitz Australien)
    instrument: Carbon-Credit-Portfolio
    flow: VCM-Credits
    payer_obligation: freiwillige Käufer
    quadrant: revenue_case
    anchor: voluntary
    capital: institutional
    mismatch: "watch — VCM-Exposure: revenue-case-Instrument ohne obligierten Käufer"
    confidence: low
    status: verified
    scope: core
    market_role: fund
    nature_thesis: carbon_removal
    enabler_ref: "VCM"
    sources:
      - "Notion-Import 2026-06-10 (dünne Zeile, Existenz real)"
      - "Websearch-Validierung 2026-07-02 → [[2026-07-02_Validation_Register-36-Open-Entries]]"
    updated: 2026-07-02

  - id: F-17
    name: Oxygen Conservation
    type: conservation business (Estate-Erwerb, UK)
    size: ">50.000 acres unter Management / 12 Estates (Ziel 250.000 acres in 4 J.); verbindet ~500.000 acres; Triodos-Debt-Partner"
    geo: UK
    instrument: Landkauf + diversifizierte Natural-Capital-Erlöse
    flow: Estate-Erträge, Credits (BNG-Nähe prüfen)
    payer_obligation: gemischt; BNG-Anteil wäre mandatsgetrieben
    quadrant: revenue_case
    anchor: contract
    capital: institutional
    mismatch: watch
    confidence: low
    status: verified
    scope: core
    market_role: operator
    nature_thesis: bio_onground
    enabler_ref: "UK BNG (nah)"
    sources:
      - "Notion-Import 2026-06-10 (dünne Zeile)"
      - "Websearch-Validierung 2026-07-02 → [[2026-07-02_Validation_Register-36-Open-Entries]]"
    updated: 2026-07-02

  - id: F-18
    name: Cultivo
    type: regenerative ag Plattform/Fund
    size: "$14M Series A (Jan 2024; MassMutual Ventures + Octopus Energy Generation) / >$20M gesamt; Octopus-Deployment auf $100M erhöht (März 2026); Kateri-Akquisition (Dez 2025)"
    geo: Lateinamerika
    instrument: Agrar-Finanzierung + Soil Carbon
    flow: Agrar-Erträge, Soil-Carbon-Credits
    payer_obligation: Abnehmer + freiwillige Carbon-Käufer
    quadrant: revenue_case
    anchor: contract
    capital: blended
    mismatch: watch
    confidence: low
    status: verified
    scope: core
    market_role: fund
    nature_thesis: carbon_removal
    enabler_ref: "VCM"
    sources:
      - "Notion-Import 2026-06-10"
      - "Websearch-Validierung 2026-07-02 → [[2026-07-02_Validation_Register-36-Open-Entries]]"
    updated: 2026-07-02

  - id: F-20
    name: Earthshot Labs
    type: "Projektentwicklungs-Plattform (Software/Tech, Forest Carbon) — KEIN Fonds, kein Investor"
    size: "$5,5M Series A (Juli 2024; Acorn Pacific Ventures lead; Earth Foundry, Future Ventures u.a.)"
    geo: global (60+ Projekte entwickelt)
    instrument: "LandOS-Technologieplattform für Carbon-Projektentwicklung; automatisierte Feasibility- und Underwriting-Tools"
    flow: "SaaS/Plattformgebühren; $55M Finanzierung in Projekte gelenkt (nicht AUM)"
    payer_obligation: "Plattform-Nutzer (Landstewards, Developer); keine eigene Naturoutcome-Obligation"
    quadrant: unclear
    anchor: none
    capital: institutional
    mismatch: "n/a — kein Investitionsvehikel; Enabler-Infrastruktur für Carbon-Projektentwicklung"
    confidence: high
    status: verified
    scope: adjacent
    market_role: operator
    nature_thesis: carbon_removal
    enabler_ref: "none"
    sources:
      - "BusinessWire 17.07.2024: 'Earthshot Carbon Development Platform Raises $5.5M Series A'"
      - "ESG Today: 'Earthshot Labs Raises $5.5 Million for Nature-Based Carbon Project Financing Platform' (esgtoday.com)"
      - "earthshot.eco"
    updated: 2026-06-10
    note: "Import-Zeile beschrieb Geschäftsmodell falsch als 'Climate-Tech-VC'. Korrekt: Software-Plattform für Projektentwicklung. Scope: adjacent (Enabler, kein Kapitalvehikel). Kein quadrant/mismatch sinnvoll anwendbar."

  - id: F-21
    name: Fair Carbon (faircarbon.org)
    type: "Nonprofit / Capacity-Builder (Blue Carbon) — KEIN Fonds, kein kommerzieller Developer"
    size: n/a
    geo: global (Fokus Küstenökosysteme)
    instrument: "Blue Carbon Academy (Capacity Building), Projekt-Onboarding unter Verra/Plan Vivo; keine eigene Kapitalvehikel"
    flow: "n/a (Mission: Demokratisierung des Blue Carbon Markts)"
    payer_obligation: n/a
    quadrant: unclear
    anchor: none
    capital: philanthropic
    mismatch: "n/a — kein Investitionsvehikel"
    confidence: high
    status: verified
    scope: out
    market_role: operator
    nature_thesis: mixed
    enabler_ref: "none"
    sources:
      - "faircarbon.org (direkt abgerufen 2026-06-10)"
    updated: 2026-06-10
    note: "Import-Zeile nannte 'Fair-Trade-Carbon-Projekte', was auf eine kommerzielle Entität hindeutete. Korrekt: Mission-Nonprofit für Blue Carbon Capacity Building. Scope: out. Kein Nature-Finance-Vehikel."

  - id: F-22
    name: Ponterra
    type: restoration developer
    size: "Panama-Projekt: 10.000 ha degradiertes Land, >3 Mio. t Removals über 30 J. (Projekt-Ziel, kein Fonds-AUM)"
    geo: LATAM (Panama, Mexiko) / global
    instrument: "gelayerte/blended Projektfinanzierung über Lifecycle — TopCo-Equity (Early-Stage Feasibility/Teams/Nurseries) → Carbon-Streaming + Offtake (Rubicon Carbon & Microsoft, Panama, upfront milestone-based gegen Share of Future Credits) → Biodiversity-Credit-backed Project-Finance-Loan (Fondo Nimbus, La Esperanza Mexiko) → catalytic Early-Stage-Project-Finance-Facility (Arbor Day Impact Fund, pre-offtake Operations)"
    flow: Credits (Carbon + Biodiversity), Restoration-Services, Streaming-Vorauszahlung
    payer_obligation: "Carbon-Käufer (Microsoft Offtake/Streaming); Biodiversity-Credit-Käufer (Fondo-Nimbus-Loan-Bedienung)"
    quadrant: revenue_case
    anchor: contract
    capital: blended
    mismatch: no
    confidence: medium
    status: verified
    scope: core
    market_role: operator
    nature_thesis: mixed
    enabler_ref: "VCM (Carbon) + Biodiversity-Credit-Schema (La Esperanza)"
    sources:
      - "Notion-Import 2026-06-10"
      - "Bridging the Disconnect / Art of Forests & Hamerkop (Ponterra Case Study) 2026-06-29"
    updated: 2026-06-29
    note: "Angereichert 2026-06-29 (AOF-HAMERKOP-BRIDGING-DISCONNECT-2026-06): Paradebeispiel für Capital-Layering über den Projekt-Lifecycle (Pre-Offtake → Streaming → Bio-Credit-Loan → catalytic Facility) — illustriert A8.51 (Catch-22-Navigation) und den Blended-Shift im NbS-Markt. anchor needs_review→contract (Microsoft-Offtake = privatrechtlicher Anker), confidence low→medium, status verified. Cross-ref F-32 (Rubicon Carbon, Streaming-Counterpart), F-95 (Arbor Day Impact Fund), F-96 (Fondo Nimbus). STOCK-TYP-DISZIPLIN: 10.000 ha / >3 Mt = Panama-PROJEKT-Ziel über 30 J., KEIN Fonds-Volumen; einzelne Deal-Größen im Report nicht beziffert."

  - id: F-23
    name: BioCarbon Partners (BCP)
    type: REDD+ Developer
    size: n/a
    geo: Sambia / südliches Afrika
    instrument: REDD+ Projekte
    flow: Avoidance Credits
    payer_obligation: freiwillige Käufer, teils Langfrist-Offtakes
    quadrant: revenue_case
    anchor: voluntary
    capital: corporate
    mismatch: "watch — Avoidance + VCM: doppelt weiche Obligation"
    confidence: medium
    status: verified
    scope: core
    market_role: operator
    nature_thesis: carbon_removal
    enabler_ref: "VCM"
    sources:
      - "Notion-Import 2026-06-10"
      - "Websearch-Validierung 2026-07-02 → [[2026-07-02_Validation_Register-36-Open-Entries]]"
    updated: 2026-07-02

  - id: F-24
    name: Nature Re
    type: restoration developer (ANR)
    size: "NatureRe Capital AG; Antioquia-Projekt 60.000 ha Ziel / ~18 Mt CO2e (Catona-Climate-catalytic-backed, Betrag undisclosed); Pilot Chocó 2014; Plots Managua+Bengala erworben 2022"
    geo: Kolumbien (Antioquia)
    instrument: Landerwerb + Assisted Natural Regeneration + Credits
    flow: VCS/CCBS-Credits über Broker
    payer_obligation: freiwillige Käufer via Broker
    quadrant: revenue_case
    anchor: voluntary
    capital: corporate
    mismatch: watch
    confidence: medium
    status: verified
    scope: core
    market_role: operator
    nature_thesis: carbon_removal
    enabler_ref: "VCM"
    sources:
      - "Notion-Import 2026-06-10 (detaillierte Zeile, Eigenangaben)"
      - "Websearch-Validierung 2026-07-02 → [[2026-07-02_Validation_Register-36-Open-Entries]]"
    updated: 2026-07-02

  - id: F-25
    name: Carbon Equity
    type: climate tech fund-of-funds (Retail-Zugang)
    size: "€300M AUM"
    geo: NA/Europa
    instrument: LP-Anteile in Climate-Tech-Funds
    flow: PE-Renditen
    payer_obligation: keine naturgebundene
    quadrant: unclear
    anchor: none
    capital: retail
    mismatch: n/a
    confidence: medium
    status: verified
    scope: out
    market_role: fund
    nature_thesis: mixed
    enabler_ref: "none"
    sources:
      - "Notion-Import 2026-06-10"
    updated: 2026-06-10
    note: "Kein Nature-Vehikel. Gelistet nur zur Abgrenzung."

  - id: F-26
    name: Nideport
    type: restoration platform
    size: n/a
    geo: Uruguay/Argentinien
    instrument: Restoration + VCS/CCB-Credits + eigener Token (GBM Coin)
    flow: Credits, Plattform-Lizenzen
    payer_obligation: freiwillige Käufer
    quadrant: revenue_case
    anchor: voluntary
    capital: corporate
    mismatch: "watch — Krypto-Token im Stack ist eigene Red Flag"
    confidence: low
    status: verified
    scope: core
    market_role: operator
    nature_thesis: carbon_removal
    enabler_ref: "VCM"
    sources:
      - "Notion-Import 2026-06-10"
      - "Websearch-Validierung 2026-07-02 → [[2026-07-02_Validation_Register-36-Open-Entries]]"
    updated: 2026-07-02

  - id: F-27
    name: Nuveen Natural Capital
    type: land asset manager (TIAA)
    size: "$13,7B"
    geo: global, 10+ Länder
    instrument: Direktbesitz Farmland/Timberland
    flow: Pacht, Agrar-/Holzerträge, Wertsteigerung, Carbon optional
    payer_obligation: Commodity-Märkte; Obligationen privatrechtlich
    quadrant: revenue_case
    anchor: contract
    capital: institutional
    mismatch: "no — die klassische, ehrliche revenue-case-Maschine"
    confidence: high
    status: verified
    scope: core
    market_role: fund
    nature_thesis: timber_agri_yield
    enabler_ref: "VCM"
    sources:
      - "Notion-Import 2026-06-10"
      - "nuveen.com"
    updated: 2026-06-10

  - id: F-28
    name: VP Capital
    type: family office (Multi-Asset Impact)
    size: n/a
    geo: NL/Europa
    instrument: Direktbeteiligungen, Funds, Real Estate
    flow: gemischt
    payer_obligation: keine naturgebundene
    quadrant: unclear
    anchor: none
    capital: n/a
    mismatch: n/a
    confidence: medium
    status: verified
    scope: out
    market_role: fund
    nature_thesis: mixed
    enabler_ref: "none"
    sources:
      - "Notion-Import 2026-06-10"
    updated: 2026-06-10

  - id: F-29
    name: Livelihoods Carbon Fund 3 (LCF3)
    type: blended carbon fund (3 Share-Klassen)
    size: "€150M First Close (Juni 2021); 14 Corporate/Financial-Investoren (Bel, Chanel, Danone, Eurofins, GEF, Hermès, L'OCCITANE, Mars, MCB, McCain, Orange, SAP, Schneider Electric, Voyageurs du Monde); bis 30 Mt Offsets"
    geo: Afrika/Asien/Lateinamerika
    instrument: "Klasse A/C: Carbon-Offtake (ERPAs); Klasse B: Cash-Rendite >5% IRR"
    flow: zertifizierte Credits über 10-20 Jahre
    payer_obligation: "Corporate-Offtaker (Bel, Chanel, Danone, Hermès, Mars, SAP) via ERPA"
    quadrant: revenue_case
    anchor: contract
    capital: blended
    mismatch: "no — freiwillige Käufer, aber vertraglich gebunden: Obligation kontrahiert statt behauptet"
    confidence: medium
    status: verified
    scope: core
    market_role: fund
    nature_thesis: carbon_removal
    enabler_ref: "VCM"
    sources:
      - "Notion-Import 2026-06-10"
      - "livelihoods.eu"
      - "Websearch-Validierung 2026-07-02 → [[2026-07-02_Validation_Register-36-Open-Entries]]"
    updated: 2026-07-02

  - id: F-30
    name: "&Green Fund"
    type: private debt / blended
    size: "$400M committed (inkl. $180M GCF)"
    geo: 11 Länder (Brasilien, Indonesien, DRC, Ecuador, …)
    instrument: nachrangige Langfrist-Darlehen ($5-30M, 5-15 Jahre)
    flow: Zinsen aus deforestation-free Commodity-Produktion
    payer_obligation: Kreditnehmer mit NDPE-Covenants + Landscape-Protection-Auflagen
    quadrant: revenue_case
    anchor: standard
    capital: blended
    mismatch: "no — Obligation in Kreditauflagen gegossen; Konsequenz: Default"
    confidence: medium
    status: needs_review
    scope: core
    market_role: fund
    nature_thesis: bio_onground
    enabler_ref: "standard (zero-deforestation)"
    board_a: false   # 2026-06-15 Grenzfall geloggt, NICHT auf Produkt-Board (Renés Entscheidung)
    sources:
      - "Notion-Import 2026-06-10"
      - "andgreen.fund"
      - "Websearch-Validierung 2026-07-02 → [[2026-07-02_Validation_Register-36-Open-Entries]]"
    updated: 2026-07-02

  - id: F-31
    name: eco.business Fund
    type: blended debt via Finanzintermediäre
    size: "$928,4M AUM (Q1 2025); Finance in Motion; 2 Sub-Fonds (LAC + Subsahara-Afrika seit 2020)"
    geo: LAC + Subsahara-Afrika
    instrument: Senior-/Sub-Debt + TA, Standards als Kreditbedingung (FSC, MSC, Rainforest Alliance)
    flow: Zinsen aus zertifizierter Agrar-/Forst-/Fischerei-Produktion
    payer_obligation: Kreditnehmer; Standard-Compliance als Auflage
    quadrant: revenue_case
    anchor: standard
    capital: blended
    mismatch: no
    confidence: medium
    status: verified
    scope: core
    market_role: fund
    nature_thesis: bio_onground
    enabler_ref: "standard"
    sources:
      - "Notion-Import 2026-06-10"
      - "ecobusiness.fund"
      - "Websearch-Validierung 2026-07-02 → [[2026-07-02_Validation_Register-36-Open-Entries]]"
    updated: 2026-07-02
    note: "Advisor: Finance in Motion — gleiche Architektin wie Arbaro (F-38)."

  - id: F-32
    name: Rubicon Carbon
    type: carbon portfolio manager
    size: "$300M initial (TPG Rise Climate + The Rise Fund); $1B Ziel (noch nicht bestätigt)"
    geo: global
    instrument: diversifiziertes Credit-Portfolio (Rubicon Carbon Tonne), Streaming, Forwards
    flow: VCM-Credits
    payer_obligation: Corporate-Käufer, überwiegend freiwillig
    quadrant: revenue_case
    anchor: voluntary
    capital: institutional
    mismatch: "watch — institutionelles Kapital auf freiwilliger Nachfrage; CORSIA-Shift (A5.20) würde Anker härten"
    confidence: medium
    status: verified
    scope: core
    market_role: fund
    nature_thesis: carbon_removal
    enabler_ref: "VCM"
    sources:
      - "TPG Pressemitteilung (tpg.com/news-and-insights/rubicon-carbon-launches)"
      - "ESG Today (esgtoday.com)"
      - "Cross-ref A5.20"
      - "Websearch-Validierung 2026-07-02 → [[2026-07-02_Validation_Register-36-Open-Entries]]"
    updated: 2026-07-02
    note: "$1B-Ziel angekündigt 2022; finaler Close-Stand nicht öffentlich verifiziert."

  - id: F-33
    name: Land Degradation Neutrality Fund (LDN Fund)
    type: blended finance fund
    size: "$208M Final Close 2021"
    geo: global Süd (80% Entwicklungsländer)
    instrument: Junior-/Senior-Tranchen, Langfrist-Finanzierung Land-Restoration
    flow: Agrar-/Forst-Erträge, Carbon
    payer_obligation: Abnehmer; Konzessionskapital de-riskt
    quadrant: revenue_case
    anchor: contract
    capital: blended
    mismatch: no
    confidence: medium
    status: verified
    scope: core
    market_role: fund
    nature_thesis: timber_agri_yield
    enabler_ref: "standard (UNCCD/LDN)"
    sources:
      - "Notion-Import 2026-06-10"
      - "UNCCD/Mirova"
      - "Websearch-Validierung 2026-07-02 → [[2026-07-02_Validation_Register-36-Open-Entries]]"
    updated: 2026-07-02

  - id: F-34
    name: CI Ventures
    type: venture philanthropy (Debt an Conservation-SMEs)
    size: "$15M investiert über 43 Unternehmen; $29M AUM; $195M mobilisiert (2024); 9 Investments zurückgezahlt; DFC/USAID $10M Portfolio-Garantie"
    geo: Peru, Kolumbien, Ecuador, Kenia, Südafrika, Indonesien, Philippinen
    instrument: Darlehen $200-500k, impact-first
    flow: SME-Umsätze (Agrar, Fischerei, Ökotourismus)
    payer_obligation: Kunden der SMEs
    quadrant: revenue_case
    anchor: contract
    capital: philanthropic
    mismatch: "no — impact-first ehrlich deklariert, recycelt statt rendite-maximiert"
    confidence: medium
    status: verified
    scope: core
    market_role: fund
    nature_thesis: bio_onground
    enabler_ref: "none"
    sources:
      - "Notion-Import 2026-06-10"
      - "conservation.org"
      - "Websearch-Validierung 2026-07-02 → [[2026-07-02_Validation_Register-36-Open-Entries]]"
    updated: 2026-07-02

  - id: F-35
    name: ACCT Fund (Africa Conservation & Communities Tourism)
    type: blended debt
    size: "$70M Final Close 2023"
    geo: Subsahara-Afrika (6 Länder)
    instrument: Darlehen an Conservation-Tourism-Operators, Impact-Covenants
    flow: Tourismus-Erlöse, Conservation Fees
    payer_obligation: Gäste/Operators; Covenants binden Conservation-Leistung
    quadrant: revenue_case
    anchor: contract
    capital: blended
    mismatch: no
    confidence: medium
    status: verified
    scope: core
    market_role: fund
    nature_thesis: bio_onground
    enabler_ref: "none"
    sources:
      - "Notion-Import 2026-06-10"
      - "FMO"
      - "Websearch-Validierung 2026-07-02 → [[2026-07-02_Validation_Register-36-Open-Entries]]"
    updated: 2026-07-02

  - id: F-36
    name: Ames Habitat Fund
    type: conservation finance (Biodiversity Credits + Ökotourismus)
    size: "Ziel 1M ha Subsahara-Afrika"
    geo: Subsahara-Afrika (Pilot Südafrika)
    instrument: Reservate + Biodiversity Credits + Tech-Lizenzen
    flow: Ökotourismus, Biodiversity Credits (Käufer?)
    payer_obligation: Biodiversity Credits ohne obligierten Käufer
    quadrant: protect
    anchor: voluntary
    capital: philanthropic
    mismatch: "yes — protect-it-Ambition mit revenue-case-Story; Biodiv-Credit-Nachfrage unbelegt"
    confidence: low
    status: verified
    scope: core
    market_role: fund
    nature_thesis: bio_onground
    enabler_ref: "none (voluntary)"
    board_a: false   # 2026-06-15 Grenzfall geloggt, NICHT auf Produkt-Board (Renés Entscheidung)
    sources:
      - "Notion-Import 2026-06-10"
      - "Websearch-Validierung 2026-07-02 → [[2026-07-02_Validation_Register-36-Open-Entries]]"
    updated: 2026-07-02

  - id: F-37
    name: BTG Pactual TIG Reforestation Strategy
    type: timberland / reforestation fund
    size: "$1,24B Final Close April 2026"
    geo: Lateinamerika (Brasilien-Schwerpunkt)
    instrument: Land + commercial tree farms + Restoration; Removal-Offtakes
    flow: Timber (Floor) + Removal Credits (Microsoft 8M bis 2043, Meta 1,3M bis 2038); Verra VM0047 Erstausgabe
    payer_obligation: benannte Corporate-Offtaker, datierte Verträge
    quadrant: revenue_case
    anchor: contract
    capital: institutional
    mismatch: "no — Contract-Stack trägt; NI-42-Referenzfall"
    confidence: high
    status: verified
    scope: core
    market_role: fund
    nature_thesis: timber_agri_yield
    enabler_ref: "VCM (offtake)"
    sources:
      - "Web-Verifikation 2026-06-10 (Businesswire, timberlandinvestmentgroup.com)"
      - "Forest Trends / TNC 'Gaining Ground — State of Private Investment in Nature 2026' (Juni 2026): BTG Pactual Timberland als 'the central operator' im LatAm-Timberland-Markt benannt"
    updated: 2026-07-17
    note: "ENRICHMENT 2026-07-17 (2026-07-17-Scan, Item A — Esben Brandi 'Stop Counting the Nature Finance Gap', Substack 2026-07-10): $1,24-Mrd.-Close unabhängig re-bestätigt (Brandi zitiert BTG-Reforestation-Fund als Gegenbeweis zur Investability-Gap-These — Struktur-fähige Deals finden Kapital). Kein neuer Datenpunkt, aber Zweitquellen-Bestätigung außerhalb der bisherigen Quellenbasis."

  - id: F-38
    name: Arbaro Fund
    type: sustainable forestry PE
    size: "~$200M Ziel ($60M First Close 2018)"
    geo: Lateinamerika + Subsahara-Afrika
    instrument: FSC-Plantagen, Mehrheitsbeteiligungen $10-25M
    flow: Timber
    payer_obligation: Holzabnehmer
    quadrant: revenue_case
    anchor: contract
    capital: blended
    mismatch: no
    confidence: high
    status: verified
    scope: core
    market_role: fund
    nature_thesis: timber_agri_yield
    enabler_ref: "none"
    sources:
      - "Web-Verifikation 2026-06-10 (arbaro-advisors.com, GCF FP128, EIB, Finnfund)"
    updated: 2026-06-10

  - id: F-39
    name: World Bank Spekboom Restoration Outcome Bond
    type: outcome bond
    size: "$66M Carbon-Streaming-Facility / $25M Boden-Restoration"
    geo: Südafrika
    instrument: Carbon-Streaming (Mirova/GenZero/Rubicon/Bregal Priority Access)
    flow: Carbon Credits; ohne die Tonne kein Produkt
    payer_obligation: Streaming-Partner; trägt nur dank 20 Jahren Carbon-Infrastruktur (defined payer, mechanism, cashflow, verification)
    quadrant: revenue_case
    anchor: contract
    capital: institutional
    mismatch: "watch — Ecke wird allein vom Carbon gehalten; Finance adaptiert Ökosystem an sich, nicht umgekehrt (A4.18)"
    confidence: high
    status: verified
    scope: core
    market_role: instrument
    nature_thesis: carbon_removal
    enabler_ref: "contract"
    sources:
      - "A4.18"
      - "A4.21"
      - "Source Note 2026-04_WorldBank_Spekboom-Restoration-Outcome-Bond-SA"
    updated: 2026-06-10

  # ─── NEU v0.2: Sovereign / Debt-for-Nature / SLB ─────────────────────────

  - id: F-40
    name: Uruguay Sovereign Sustainability-Linked Bond (SSLB)
    type: sovereign SLB
    size: "$1,5B (emittiert Okt 2022; Nachfrage $3,96B)"
    geo: Uruguay
    instrument: "Sovereign Bond mit Step-Down-Coupon-Mechanismus (-30bp bei KPI-Erfüllung); KPI 1: GHG/GDP-Reduktion; KPI 2: Native Forest Area (% Erhaltung)"
    flow: "Coupon-Einsparung für Staatskasse bei KPI-Erfüllung; kein direkter Naturoutcome-Cashflow an Dritte"
    payer_obligation: "Souverän Uruguay — NDC-gebundene Obligation; Verifikation via UNDP-Verifikationsbericht"
    quadrant: protect
    anchor: mandate
    capital: institutional
    mismatch: "watch — Payer ist Souverän, KPI ist NDC-gebunden (kein Markt-Intermediär, kein Outcome-Käufer). Anreizstruktur positiv, aber Ecke ist Policy, nicht Markt."
    confidence: high
    status: verified
    scope: core
    market_role: instrument
    nature_thesis: mixed
    enabler_ref: "sovereign"
    sources:
      - "IADB Pressemitteilung: 'Uruguay Issues Global Sustainability-Linked Bond' (iadb.org)"
      - "MEF Uruguay: SSLB Framework (sslburuguay.mef.gub.uy)"
      - "UNDP Annual Report SSLB (undp.org/latin-america)"
      - "Anthropocene FII Market Update (anthropocenefii.org)"
    updated: 2026-06-10
    note: "Referenzfall für A5 (Price Formation) + B7 (Sovereign Mechanismen). Erster Sovereign SLB mit Naturkomponente (Forest Area KPI)."

  - id: F-41
    name: Belize Blue Bond (Debt-for-Nature Conversion)
    type: sovereign debt-for-nature swap
    size: "$364M Debt Conversion (kauft $553M 'Superbond' zu 55 Cents/$; $189M Schuldenerlass; ~$180M Conservation Funding über 20 Jahre)"
    geo: Belize (Mesoamerikanisches Riff, 30% Meeresschutz)
    instrument: "TNC-Tochter strukturiert Blue Loan; Belize leiht Mittel zu günstigeren Konditionen; Zinsersparnisse fließen in Conservation Fund"
    flow: "Jährliche Zahlungen in Conservation Fund (~$9M/Jahr über 20 Jahre + Endowment)"
    payer_obligation: "Government of Belize (vertraglich gebunden: Meeresschutz-Commitments im Blue Loan verankert; Konsequenz bei Verstoß: Default)"
    quadrant: protect
    anchor: sovereign
    capital: blended
    mismatch: "no — Obligation in Schuldenvertrag eingebettet; Conservation Fund strukturell gesichert; NI-42: sauberster Sovereign-protect-Fall"
    confidence: high
    status: verified
    scope: core
    market_role: instrument
    nature_thesis: bio_onground
    enabler_ref: "sovereign"
    sources:
      - "TNC Case Study: 'Belize Blue Bonds for Ocean Conservation' (nature.org)"
      - "IMF: 'Belize: Swapping Debt for Nature' Mai 2022 (imf.org)"
      - "CGD Blog: 'Belize's Big Blue Debt Deal' (cgdev.org)"
      - "B7.42 (Belize als eine der 4 TNC-Nature-Bond-Transaktionen)"
      - "Toth 'Nature Finance in Action' 2026-05-25 (bestätigt $364M / ~$180M Conservation über 20J / 30%-Ozeanschutz bis 2026; verortet als 'murky' — Outcomes forward-looking) — TOTH-NATURE-FINANCE-ACTION-2026-05 [media, korroborierend]"
    updated: 2026-06-15
    note: "Weltweit erste Debt-for-Nature-Transaktion auf Sovereign-Commercial-Debt-Ebene in dieser Größe (Nov 2021). Cross-ref: B7.42 (TNC-Nature-Bonds-Toolkit). Toth (2026) korroboriert Zahlen, betont aber: realer Test = langfristige Implementierung/Enforcement, Outcomes noch offen."

  - id: F-42
    name: Ecuador Galápagos Blue Bond (Debt-for-Nature Conversion 2023)
    type: sovereign debt-for-nature swap
    size: "$656M Blue Bond (löst ~$1,6B Face-Value-Schulden ab; ~$1B Schuldenservice-Einsparung über 17 Jahre)"
    geo: Ecuador (Galápagos Marine Reserve)
    instrument: "SPV emittiert Blue Bond $656M @ 5,645%, fällig 2041; Credit Suisse hilft Regierung bei Rückkauf ~$1,6B zu $644M"
    flow: "Jährliche Conservation-Zahlungen in Galápagos Life Fund"
    payer_obligation: "Government of Ecuador (Schuldenvertrag + Schutzgebietsverpflichtungen)"
    quadrant: protect
    anchor: sovereign
    capital: institutional
    mismatch: "no — strukturell analog Belize; Obligation über Refinanzierungsvertrag eingebettet"
    confidence: high
    status: verified
    scope: core
    market_role: instrument
    nature_thesis: bio_onground
    enabler_ref: "sovereign"
    sources:
      - "Columbia Threadneedle: 'Ecuador's $650 million debt-for-nature swap' (columbiathreadneedle.com)"
      - "WEF Climate Finance (weforum.org)"
      - "The Water Diplomat Mai 2023 (waterdiplomat.org)"
    updated: 2026-06-10
    note: "Weltgrößte Debt-for-Nature-Transaktion bei Emission (2023). Zweite Ecuador-Transaktion 2024 (Amazon) = F-43."

  - id: F-43
    name: Ecuador Amazon Debt Conversion (TNC Nature Bonds 2024)
    type: sovereign debt-for-nature swap (terrestrisch / Süßwasser)
    size: "$1,527B refinanziert; $460M Conservation Funding für Amazon Biocorredor"
    geo: Ecuador (Amazonas / Canandé-Bereich)
    instrument: "TNC Nature Bonds Programme: Refinanzierung Ecuador-Staatsanleihen; $460M in BCA Fund (Conservation Trust Fund)"
    flow: "$460M über Laufzeit in BCA Fund (≥45% an Non-Govt/Indigenous-Empfänger)"
    payer_obligation: "Government of Ecuador (Covenants: Conservation-Zahlungen; EoD-Trigger bei Ausfall)"
    quadrant: protect
    anchor: sovereign
    capital: blended
    mismatch: "watch — Conservation-Zahlungen über BCA Fund-NGO-Grantmaking als Zwischenebene; Ausführungsrisiko höher als Belize/Galápagos"
    confidence: high
    status: verified
    scope: core
    market_role: instrument
    nature_thesis: bio_onground
    enabler_ref: "sovereign"
    sources:
      - "TNC Newsroom: 'Ecuador Announces Debt Conversion for Amazon Conservation' (nature.org)"
      - "B7.46 ($1B bond, $1.527B refinanced, $460M conservation funding, Aa2/AA von Caa3/CCC+)"
      - "B7.47 (BCA Fund: ≥45% non-govt grantees Indigenous focus; FPIC 11 nationalities)"
    updated: 2026-06-10
    note: "Weltgrößte Conservation Funding aus einer Debt Conversion (Stand Mai 2026). Direkt Canandé-relevant: TNC 30yr track record in Ecuador. Cross-ref: B7.46, B7.47."

  # ─── NEU v0.2: UK BNG ───────────────────────────────────────────────────────

  - id: F-44
    name: Environment Bank (UK BNG Habitat Bank)
    type: habitat bank operator (UK Biodiversity Net Gain)
    size: "£210M Pipeline Live Enquiries (Feb 2025); Sektor gesamt: £324M private Investitionen, 21.000+ acres"
    geo: England (UK)
    instrument: "BNG-Habitat-Units (statutorisch vorgeschrieben unter UK NPPF + Environment Act 2021); Minimum 25 acres/Site; 30-Jahres-Verpflichtung"
    flow: "Einnahmen aus Verkauf von BNG-Units an Bauträger (Regulatory Compliance Payment)"
    payer_obligation: "Bauträger (Developers) — gesetzlich verpflichtet: 10% Biodiversity Net Gain als Planungsvoraussetzung seit Feb 2024"
    quadrant: underwritable
    anchor: mandate
    capital: institutional
    mismatch: "no — Musterfall der charge-Ecke: Mandate erzeugt Payer (Bauträger), Revenue-Stream für Habitat-Bank-Betreiber; NI-42-konforme Struktur"
    confidence: high
    status: verified
    scope: core
    market_role: operator
    nature_thesis: bio_onground
    enabler_ref: "UK BNG"
    sources:
      - "BusinessGreen Feb 2025: 'Live enquiries for BNG units valued at £210m after scheme's first year' (businessgreen.com)"
      - "BNG Industry Report Juli 2025 (biodiversityunits.com)"
      - "environmentbank.com"
    updated: 2026-06-10
    note: "Operator-Kern der underwritable-Ecke (sell yes + charge yes); investierbare Wrapper: F-66 Gresham House, F-67 BNIF. England-spezifisch. Marktprojektionen: £3B bis 2035 (Sustainable Times). Cross-ref: A9.x (BCS-Marktarchitektur). Retag charge→underwritable 2026-06-25 (Matrix-Konsistenz)."

  # ─── NEU v0.2: TFFF ────────────────────────────────────────────────────────

  - id: F-45
    name: Tropical Forest Forever Facility (TFFF)
    type: blended finance facility (sovereign endowment model)
    size: "$6,7B angekündigt (COP30 Belém, Nov 2025); Ziel $125B Endowment ($25B public + $100B private Leverage)"
    geo: "global (tropische Waldländer; Pilot: Brasilien, Indonesien)"
    instrument: "Endowment-Fonds: Zinsen finanzieren jährliche Zahlungen (~$4B/Jahr) an Länder die Entwaldungsrate <0,5%/Jahr halten"
    flow: "Jährliche Performance-Zahlungen an Empfängerländer (Conservation Payments)"
    payer_obligation: "Donor-Regierungen (Pledges: Norwegen $3B, Deutschland €1B, Brasilien $1B, Indonesien $1B, Frankreich €500M); World Bank als Treuhänder"
    quadrant: protect
    anchor: sovereign
    capital: public
    mismatch: "watch — $6,7B pledged vs $125B Ziel ist massive Lücke; private Leverage-Mechanismus noch nicht operationalisiert; Governance-Architektur in Aufbau"
    confidence: medium
    status: verified
    scope: core
    market_role: instrument
    nature_thesis: bio_onground
    enabler_ref: "sovereign"
    sources:
      - "cop30.br: 'Over USD 5.5 billion Announced for TFFF' + 'COP30 ends with over US$ 6.7 billion'"
      - "tfff.earth"
      - "NbS Initiative: 'Tropical Forest Forever Facility launched at COP30 Belém' (naturebasedsolutionsinitiative.org)"
      - "World Bank als Trustee bestätigt (cop30.br)"
    updated: 2026-06-10
    note: "Formal lanciert 06.11.2025 COP30. 66 Länder unterzeichnen Launch Declaration. Größte potenzielle Public-Conservation-Facility in Geschichte. Cross-ref: B7 (Sovereign/Blended Finance), A8 (Institutional Capital Pilot→Allocation)."

  # ─── NEU v0.2: Große NbS-Strategien (Timberland / Forestry) ────────────────

  - id: F-46
    name: Campbell Global / J.P. Morgan AM — Forest & Climate Solutions Fund II
    type: timberland fund (J.P. Morgan Asset Management)
    size: "$1,5B Final Close März 2025 (inkl. Separate Accounts: $2,3B Gesamtkapital); Gesamt-AUM: $10,1B (31.12.2024), 1,4M acres global"
    geo: USA (Schwerpunkt), Australien, global
    instrument: "Timberland-Eigenkapital + Carbon-Overlay; Working Forests mit Carbon-Removal-Komponente"
    flow: Timber (Floor) + Carbon Removal Credits
    payer_obligation: Holzabnehmer (Commodity); Carbon-Käufer
    quadrant: revenue_case
    anchor: contract
    capital: institutional
    mismatch: "no — Timber-Floor als stabiler Revenue-Floor; Carbon als Add-on; NI-42-konsistent"
    confidence: high
    status: verified
    scope: core
    market_role: fund
    nature_thesis: timber_agri_yield
    enabler_ref: "VCM"
    sources:
      - "J.P. Morgan AM Pressemitteilung März 2025: 'Forest & Climate Solutions Fund II $1.5 Billion Close' (am.jpmorgan.com)"
      - "ESG Dive: 'J.P. Morgan Asset Management closes $1.5B climate, forests fund' (esgdive.com)"
    updated: 2026-06-10
    note: "J.P. Morgan AM erwarb Campbell Global 2021. Größter Timberland-Fundraise in der Geschichte zum Zeitpunkt des Close. Cross-ref: A8.x (Institutional Capital Allocation)."

  - id: F-47
    name: Manulife Investment Management — Forest Climate Fund
    type: timberland fund / natural capital strategy
    size: "$480M Final Close (Forest Climate Fund); Gesamt-Timberland+Agrar-Plattform: ~€13,8B AUM; 6M+ acres, 40+ Jahre Erfahrung"
    geo: USA, Australien, global
    instrument: "Timberland-Eigenkapital + Carbon-Overlay; 56% deployed in US + australische Timberlands; 3,6M+ Carbon Credits projiziert"
    flow: Timber + Carbon Removal Credits
    payer_obligation: Holzabnehmer + Carbon-Käufer
    quadrant: revenue_case
    anchor: contract
    capital: institutional
    mismatch: "no — analoges Profil zu Campbell Global (F-46); Timber-Floor + Carbon-Add-on"
    confidence: high
    status: verified
    scope: core
    market_role: fund
    nature_thesis: timber_agri_yield
    enabler_ref: "VCM"
    sources:
      - "Manulife IM Pressemitteilung: 'Close of $480 million Forest Climate Fund' (prnewswire.com)"
      - "IPE Real Assets: Top 50 Natural Capital Investment Manager of the Year (prnewswire.com)"
      - "manulifeim.com/timberland-agriculture"
    updated: 2026-06-10
    note: "Weltgrößter Equity-Timberland-Manager. Cross-ref: A8.x (Institutional Capital Allocation)."

  - id: F-48
    name: New Forests — ANZ Landscapes and Forestry Fund
    type: timberland / NbS fund
    size: "A$600M Final Close Jan 2025 (ANZ Landscapes Fund); ANZFF3: $866M Final Close; Gesamt-AUM: AUD ~$11B (ca. USD $7,1B)"
    geo: Australien, Neuseeland, USA, Europa, Afrika, Asien
    instrument: "Timberland + Forstwirtschaft (Carbon, Biodiversität, Erneuerbare Energie als Add-ons); LP-Basis: CEFC, AP2, Kyushu Electric"
    flow: Timber + Carbon Credits + Ökosystem-Leistungen
    payer_obligation: Holzabnehmer + Carbon-Käufer
    quadrant: revenue_case
    anchor: contract
    capital: institutional
    mismatch: "no — Timber-Floor + NbS-Add-ons; sauber revenue-case"
    confidence: high
    status: verified
    scope: core
    market_role: fund
    nature_thesis: timber_agri_yield
    enabler_ref: "VCM"
    sources:
      - "AgriInvestor Jan 2025: 'New Forests holds A$600m final close on ANZ Landscapes and Forestry Fund' (agriinvestor.com)"
      - "newforests.com"
    updated: 2026-06-10
    note: "Führender australischer Timberland-Manager. Cross-ref: A8.x (Institutional Capital Allocation)."

  - id: F-49
    name: Aviva Investors Carbon Removal Fund
    type: carbon removal fund (nature-based + engineered, Evergreen)
    size: "Ziel £1B über 10 Jahre; Launch Sept 2024 (Lux-RAIF, Evergreen)"
    geo: global
    instrument: "Investitionen in NbS-Carbon-Removal (Forstwirtschaft, Torfmoore, Mangroven) + Engineered CDR; Rendite ~50% Carbon-Wertsteigerung + 50% Timber/Other Revenue"
    flow: "Carbon Removal Credits + Timber/andere Erträge"
    payer_obligation: Corporate Carbon-Käufer (freiwillig)
    quadrant: revenue_case
    anchor: voluntary
    capital: institutional
    mismatch: "watch — Timber-Floor gibt Boden; Carbon-Komponente auf freiwilliger Nachfrage; CORSIA/Compliance-Shift würde Anker härten"
    confidence: medium
    status: verified
    scope: core
    market_role: fund
    nature_thesis: carbon_removal
    enabler_ref: "VCM"
    sources:
      - "Aviva Investors Pressemitteilung Okt 2024: 'Aviva Investors launches Carbon Removal Fund' (avivainvestors.com)"
      - "New Private Markets: 'In brief: Aviva launches carbon removal fund' (newprivatemarkets.com)"
    updated: 2026-06-10
    note: "Ähnliches Profil wie Rubicon Carbon (F-32) aber mit stärkerer NbS-Komponente und Timber-Floor. Cross-ref: B3 (CDR) + A8 (Institutional Allocation)."

  # ─── NEU v0.3: IWC Timberland (BNP/IWC Intake 2026-06-10) ──────────────────

  - id: F-50
    name: IWC Investment Partners — Timberland Partners I/II + Evergreen Timberland Partners III
    type: timberland fund / natural capital strategy
    size: "$5.2bn AUA (advisory); $800mn AUM (discretionary); 700,000 ha productive + 235,000 ha protected forests in Northern Europe"
    geo: "Northern Europe (Scandinavia primary)"
    instrument: "Timberland-Eigenkapital + Carbon-Overlay; biological growth + inflation = floor; carbon credits = supplementary revenue (max +3% IRR)"
    flow: "Timber (Floor) + Carbon Removal Credits (Supplementary)"
    payer_obligation: "Holzabnehmer (commodity) + Carbon-Käufer (VCM)"
    quadrant: revenue_case
    anchor: contract
    capital: institutional
    mismatch: "no — analoges Profil zu Campbell Global (F-46) / Manulife (F-47) / New Forests (F-48): Timber-Floor + Carbon-Add-on; sauber revenue_case/contract/institutional"
    confidence: medium
    status: verified
    scope: core
    market_role: fund
    nature_thesis: timber_agri_yield
    enabler_ref: "VCM"
    sources:
      - "BNP Paribas AM / IWC: 'Investing in Sustainable Forestry – Green by Nature' (CFA Netherlands Event, June 2025)"
    updated: 2026-06-10
    note: "IWC = Impact-focused Copenhagen-based timberland manager; BNP Paribas AM als Distribution-Partner. Drei Fondsgenerationen: Timberland Partners I K/S + II K/S (closed) + Evergreen Timberland Partners III K/S (current/open-ended). AUA/AUM-Trennung wichtig: $5.2bn ist advisory-only. Physical-risk: avg 0.19% asset-value/yr. Cross-ref: A8.43, A8.44, B1.2."

  - id: F-51
    name: Bregal Sphere Nature
    type: natural capital / carbon finance strategy (Plattform Bregal Sphere, unter Bregal Investments)
    size: "bis zu $500M Deployment-Ambition via Imperative-Partnerschaft (10.03.2026); AUM/Fund-Size nicht offengelegt"
    geo: global
    instrument: Projektfinanzierung in nature-based Carbon-Removal-Projekte (Biodiverse Reforestation, Agroforestry) + langfristige Developer-Partnerschaften
    flow: Carbon Credits (high-integrity Removals) aus eigenen/partner-entwickelten Projekten; Bregal-eigenes Kapital + Co-Investoren
    payer_obligation: Carbon-Käufer (VCM-Removal-Offtake); kein reguliertes Payer-Mandat
    quadrant: revenue_case
    anchor: contract
    capital: institutional
    mismatch: "watch — Revenue über Carbon-Removal-Offtake; Haltbarkeit hängt an VCM-Removal-Nachfrage, nicht an Mandat. Anker contract nur so stark wie die Offtake-Verträge."
    confidence: medium
    status: verified
    scope: core
    market_role: fund
    nature_thesis: carbon_removal
    enabler_ref: "VCM"
    sources:
      - "bregalsphere.com + bregalsphere.com/bregal-sphere-nature (abgerufen 2026-06-12)"
      - "Bregal Sphere × Imperative Partnerschaft, bis zu $500M, PR 10.03.2026 (bregalsphere.com/news-insights)"
      - "Bregal Sphere Investment in Jubilación Segura (Agroforst/Reforestation), PR 19.06.2025"
      - "Websearch-Validierung 2026-07-02 → [[2026-07-02_Validation_Register-36-Open-Entries]]"
    updated: 2026-07-02
    note: "Plattform Bregal Sphere 2023 gegründet, unter Bregal Investments (>€19Mrd investiert, Brenninkmeijer/COFRA-Hintergrund — capital eher family-backed PE als klassisch institutionell, daher mismatch watch). Bregal Sphere Nature = erste Strategie (2024). PUR (B2B-NCS-Developer) 2022 akquiriert → integrierter Origination-Arm. Conservation International als Impact Advisor. Profil-Nachbarn: Climate Asset Management (F-06), Mombak (F-12). Querverweis A8 (Institutional/Private Capital Allocation). Bisher nur als beiläufige Counterparty 'Bregal Priority Access' im Streaming-Eintrag erwähnt. needs_review: nur Website/PR als Quelle, keine Fund-Size/Struktur-Primärquelle."

  - id: F-52
    name: Ardian Averrhoa Nature-Based Solutions Fund (NBS)
    type: NbS equity impact fund (Art. 9 SFDR)
    size: "1. Close €100M / ~$115,7M (DFI-anchored: EIB Global €50M/$57,8M, Proparco €20M/$23,1M, British International Investment €10M/$11,5M; bis Ende 2025); + €100M Anker-Commitment Société Générale (Juni 2026). Fonds-Zielgröße nicht beziffert; Deployment-Ambition €1,5 Mrd. / $1,7 Mrd. an Projekten+Kapital (v.a. EMDE). Stock-Typen getrennt: First Close ≠ Deployment-Ambition."
    geo: global (tropische + gemäßigte Regionen)
    instrument: "equity partnership; 15 große natürliche Kohlenstoffsenken (Reforestation + Restauration von Feuchtgebieten/Mangroven), je 10.000–50.000 ha; gemanagt vom Ardian-Infrastructure-Team mit Developer aDryada"
    flow: "Carbon-Removal-Credits (Ziel: bis zu 85 Mt CO₂ über 40 Jahre) + Biodiversitäts-/Community-Co-Benefits"
    payer_obligation: Carbon-Käufer (VCM-Removal-Offtake); kein reguliertes Payer-Mandat
    quadrant: revenue_case
    anchor: contract
    capital: blended
    mismatch: "watch — Revenue über Carbon-Removal-Offtake; Haltbarkeit hängt an VCM-Removal-Nachfrage + Permanenz über 40 J, nicht an Mandat. Biodiversität als Co-Benefit, nicht als These."
    confidence: high
    status: verified
    scope: core
    market_role: fund
    nature_thesis: carbon_removal
    enabler_ref: "VCM"
    sources:
      - "Société Générale PR: 'Ardian and Societe Generale combine expertise to scale Nature-Based Solutions investments' (societegenerale.com/en/news/press-release/ardian-and-societe-generale-nature-based-solutions-equity-partnership) — abgerufen 2026-06-16"
      - "Ardian PR: 'Ardian set to mobilize DFIs (EIB, Proparco, BII) for €100m commitment for its NBS strategy' (ardian.com/news-insights/press-releases)"
      - "EIB Projektseite: Ardian Nature Based Solutions Fund (eib.org/en/projects/all/20240330)"
      - "ESG Today / IPE Real Assets / Agri Investor (2026): SocGen €100M (~$115M) Anker, Art. 9, Ziel 85 Mt über 40 J"
      - "Carbon Herald 12.11.2025: 'COP30: Nature-Based CDR Fund By Ardian Secures Millions In Pledges From Leading Development Banks' (carbonherald.com) — DFI-Splits + €1,5 Mrd. Deployment-Ambition, Pipeline LatAm/Afrika/Asien"
    updated: 2026-06-18
    note: "Société Générale zugleich Financial Advisor; SG Investment Solutions unterstützt Strukturierung/Deployment. Zitat Anne-Christine Champion (Co-Head Global Banking & Investor Solutions, SocGen). DFI-Anker (1. Close) zieht institutionelles Bankkapital nach — relevanter Beleg für blended→institutional Crowding-in (B11-Gegenrichtung). Profil-Nachbarn: Bregal Sphere (F-51), Mombak (F-12), Climate Asset Mgmt (F-06). Querverweis A8 (Institutional/Private Capital Allocation), B3 (CDR vor NbS). Beispiel für 'NbS von Philanthropie/Offset zu infrastructure-grade asset class' (René LinkedIn-These 2026-06)."

  # ─── Batch 2026-06-18: EU B&B Platform 'Business Models and Investments for Nature' (2nd Ed., April 2026) ───

  - id: F-53
    name: ASR Dutch Farmland Fund
    type: farmland fund (fonds voor gemene rekening, Dutch law)
    size: "€2,4 Mrd. NAV (per 31.12.2025); min. €50 Mio./Investor; unbegrenzte Laufzeit. Stock-Typ: NAV (AUM), kein Zielvolumen."
    geo: Niederlande (Modell replizierbar EU-weit)
    instrument: "Farmland mit User-Contracts (ground lease/long-term/short-term lease); CPI-indexierte Cashflows; (Regenerative) Agriculture & Food"
    flow: "Direkte Portfolio-Returns aus Property-Proceeds + Asset-Sales; Ziel ≥2% NAV/Jahr ausschüttbar"
    payer_obligation: Pächter/Landwirte (Pacht); kein naturgebundener Payer im Produkt
    quadrant: revenue_case
    anchor: contract
    capital: institutional
    mismatch: "watch — Farmland-Yield mit Regenerative-Agriculture-Framing; kein direkter Payer für Naturoutcome"
    confidence: high
    status: verified
    scope: adjacent
    market_role: fund
    nature_thesis: mixed
    enabler_ref: "none"
    sources:
      - "EU B&B Platform — Business Models and Investments for Nature, Summary 2nd Ed. (April 2026)"
    updated: 2026-06-18
    note: "Reifes Vehikel ('reached maturity'), als replizierbar across Europe beschrieben (ground/hybrid lease). Querverweis A8.46, A7. Profil-Nachbar timberland/farmland-Real-Assets (F-46–F-50)."

  - id: F-54
    name: BNP Paribas Asset Management Environmental Solutions Fund
    type: listed-equity fund (UCITS)
    size: "~€85 Mio. AUM (Ende März 2026); 60–80 Unternehmen; empfohlene Haltedauer 5 J.; YTD +5,93% (EUR, gross of fees, per März 2026), +8,57% vs MSCI ACWI (EUR). Stock-Typ: AUM."
    geo: global
    instrument: "gelistete Equity in Umweltlösungs-Themen (Green Infrastructure, Water Utilities, Regenerative Agriculture, Forestry, Built/Urban Ecosystem); Cap- + Dist-Share-Classes"
    flow: "Capital Appreciation (realisiert bei Exit) + Dividenden; daily liquidity (UCITS)"
    payer_obligation: keine; Equity-Returns der Portfoliofirmen
    quadrant: revenue_case
    anchor: voluntary
    capital: institutional
    mismatch: "watch — thematischer Listed-Equity-Screen, kein direkter Naturoutcome-Payer (nature_thesis label_screen)"
    confidence: high
    status: verified
    scope: adjacent
    market_role: fund
    nature_thesis: label_screen
    enabler_ref: "none"
    sources:
      - "EU B&B Platform — Business Models and Investments for Nature, Summary 2nd Ed. (April 2026)"
    updated: 2026-06-18
    note: "Profil-Nachbar GS Biodiversity Bond Fund (F-01) und Morningstar-Listed-Bio-Universum (A6.47): institutionelles Label-/Screen-Produkt. Querverweis A8.46."

  - id: F-55
    name: SLM Silva Fund (I + II)
    type: sustainable forestry fund (Continuous Cover Forestry)
    size: "Fund I: €30 Mio. (EIB + institutionelle Investoren + Family Offices); Fund II: €150 Mio. (Nachfolger). Stock-Typ: Fund-Size/raised."
    geo: "Fund I: Irland; Fund II: Irland, UK, Spanien, Portugal, Baltikum"
    instrument: "Aggregation kleiner, unterbewirtschafteter Wälder → institutional-scale Portfolio; Umstellung Clearfell-Replant → Continuous Cover Forestry (CCF); Fund II zusätzlich Carbon-/Biodiversitäts-Monetarisierung"
    flow: "Aggregation + Verkauf von Timber; übertrifft Return-Target 7–8%, IRR 10,29% (unrealisiert, Dez 2025)"
    payer_obligation: Timber-Käufer (Commodity); Carbon/Biodiversität als Upside
    quadrant: revenue_case
    anchor: contract
    capital: blended
    mismatch: "no — Forestry-Real-Asset mit Timber-Cashflow; Carbon/Bio als Zusatzertrag"
    confidence: high
    status: verified
    scope: core
    market_role: fund
    nature_thesis: mixed
    enabler_ref: "VCM"
    sources:
      - "EU B&B Platform — Business Models and Investments for Nature, Summary 2nd Ed. (April 2026)"
    updated: 2026-06-18
    note: "EIB-Anker (B11-Muster: public anchor → institutional crowding-in). Fund II (5× Fund I) als konkreter Skalierungs-/Replikationsbeleg. SLM Partners als Manager. Querverweis A8.46, B11.14, A7."

  - id: F-56
    name: Tornator Forestry Green Bond
    type: green bond (use-of-proceeds, forestry)
    size: "Featured Practice: €350 Mio. Green Bond, 1,25% Coupon, 6 J. ZUSÄTZLICH (jüngere Emission): €300 Mio. 7-J-Green-Bond (Okt 2024), 3,750% Coupon, Fälligkeit 2031, >100 Investoren, Nachfrage >€1 Mrd. Zwei distinkte Emissionen — nicht mischen."
    geo: Finnland / Nordeuropa
    instrument: "labeled green bond auf Forestry-Asset-Base; Mirova als Investor"
    flow: "Bond-Coupon (Fixed); Policy: ~70% Operating Net Income als Dividende, Rest reinvestiert"
    payer_obligation: Tornator (Emittent); Forestry-Revenues
    quadrant: revenue_case
    anchor: voluntary
    capital: institutional
    mismatch: "watch — Green-Bond-Label auf Forestry-Emittent; Naturoutcome via Use-of-Proceeds, kein direkter Payer"
    confidence: high
    status: verified
    scope: adjacent
    market_role: instrument
    nature_thesis: mixed
    enabler_ref: "none"
    sources:
      - "EU B&B Platform — Business Models and Investments for Nature, Summary 2nd Ed. (April 2026)"
    updated: 2026-06-18
    note: "Mirova als Investor (Cross-ref Mirova MSLF F-33). Beleg für institutionelle Forestry-Green-Bond-Nachfrage (>€1 Mrd. für €300 Mio.). Stock-Typ-Disziplin: €350M/1,25%/6J (Featured) vs €300M/3,750%/7J (Okt 2024) getrennt gehalten. Querverweis A8.46."

  - id: F-57
    name: Astanor (Agrifood Impact Fund)
    type: agrifood impact venture/PE fund
    size: "€800 Mio. AUM; Ticket €10–50 Mio.; min. 10 J. Investitionsperiode. Stock-Typ: AUM."
    geo: global (Agrifood)
    instrument: "Equity in early- to late-stage Agrifood-Unternehmen (human & planetary health)"
    flow: "Return am Ende der Fonds-Laufzeit (Exit)"
    payer_obligation: Kunden der Portfoliofirmen
    quadrant: revenue_case
    anchor: contract
    capital: institutional
    mismatch: "no — verkauft Agrifood-Lösungen, nicht Natur; saubere kommerzielle Ecke (analog Eurazeo F-02)"
    confidence: high
    status: verified
    scope: adjacent
    market_role: fund
    nature_thesis: mixed
    enabler_ref: "none"
    sources:
      - "EU B&B Platform — Business Models and Investments for Nature, Summary 2nd Ed. (April 2026)"
    updated: 2026-08-18
    note: "Private-Equity-Modell skalierbar via zusätzliche Funding-Runden. Querverweis A8.46. ENRICHMENT 2026-08-18 (Einzelprüfung der Carbon-Cutter-Kandidaten): Das Carbon-Cutter-Mapping von zwölf Nature- und Biodiversitäts-PE-Fonds hebt Astanor mit einem Alleinstellungsmerkmal hervor — **Impact-Monetarisierung, also die explizite Verknüpfung von Biodiversitätswirkung mit finanziellem Wert** im Bewertungsmodell. Das ist im Register bislang nur bei wenigen Vehikeln dokumentiert und unterscheidet Astanor von reinem Screening. HÄRTEGRAD des Zusatzes: mittel (Analystenbeobachtung ohne offengelegte Methodik). Bei der Einzelprüfung bestätigt sich der bestehende Eintrag im Übrigen unverändert: 800 Mio. € Agrifood-VC/Growth, scope adjacent. Cross-ref F-134, F-135, F-136 (die drei übrigen geprüften Kandidaten desselben Mappings), ES-63."

  - id: F-58
    name: La Société Forestière — Seeds Invest (Natural Capital Management)
    type: "forestry natural-capital management (zwei Entitäten — La Forestière = Plantation-Mgmt, Seeds Invest = Asset-Mgmt)"
    size: "La Forestière ~300.000 ha gemanagt; Seeds Invest (AMF-Gesellschaft, ~30 Groupements Forestiers), Umsatz €28,5M / Nettogewinn €0,85M (2024); Caisse des Dépôts; Umbau Jan 2026"
    geo: "Frankreich-basierter Manager; Forst-Assets (Regionen nicht spezifiziert)"
    instrument: "Forstwirtschaft-Real-Assets + high-integrity Carbon Credits + (forthcoming) Nature Credits + Payment for Ecosystem Services (PES); ISO 9001 + FSC-zertifiziertes Management"
    flow: "Long-term Capital Appreciation + periodische Erträge aus Forst-Commodities (Timber + non-timber); Carbon-Credit-Profit-Distribution nach Audit-Bestätigung der Reforestation"
    payer_obligation: Commodity-Käufer + Carbon-/PES-Käufer
    quadrant: revenue_case
    anchor: contract
    capital: blended
    mismatch: "no — Forestry-Real-Asset mit gestapelten Naturoutcome-Streams (Carbon/Nature Credits/PES)"
    confidence: medium
    status: verified
    scope: core
    market_role: fund
    nature_thesis: mixed
    enabler_ref: "VCM"
    sources:
      - "EU B&B Platform — Business Models and Investments for Nature, Summary 2nd Ed. (April 2026)"
      - "Websearch-Validierung 2026-07-02 → [[2026-07-02_Validation_Register-36-Open-Entries]]"
    updated: 2026-07-02
    note: "needs_review: keine AUM/Größe belegt. Klarstes Beispiel im Showcase für Revenue-Stacking (Timber + Carbon + Nature Credits + PES auf einem Forst-Asset). Querverweis A8.46, A3.21 (Revenue-Stacking), B6 (Nature Credits forthcoming)."

  # ─── Nicht als Fund angelegt (EU B&B Platform 2026-04): Triodos Wyre River SLL (£850k Projekt-Loan), EBRD Chisinau River Bic (€20M kommunaler Loan), Caisse des Dépôts Branche-de-Croix (€8M öffentl. Loan). Projekt-Level-Loans/SLLs ohne Fondsstruktur → in B11.14/B7 als public-first/blended notiert, kein Register-Eintrag. ───

  - id: F-60
    name: Livelihoods Carbon Fund 4 (LCF4)
    type: corporate-anchored NbS carbon fund
    size: "Initial Raise €124M; Ziel-Größe €150M (Launch 18.06.2026). Stock-Typ: First Raise / Target — kein Final Close."
    geo: Afrika/Asien/Europa/Lateinamerika
    instrument: "NbS-Projekte (Wald-/Mangroven-Restauration, Agrarböden, Agroforst, ländliche Energie); 25-Jahre-Commitment; Contribution/Insetting jenseits der Wertschöpfungskette"
    flow: "zertifizierte Carbon-Credits (Ziel: 7–10 Mt CO₂ sequestriert/vermieden über 25 J); Impact: 500.000+ Menschen"
    payer_obligation: "8 Corporate-Partner via Langfrist-Commitment: Danone, Hermès, Mars, MCB Group (Mauritius Commercial Bank), McCain, SAP, Schneider Electric, Voyageurs du Monde"
    quadrant: revenue_case
    anchor: contract
    capital: corporate
    mismatch: "no — freiwillige Corporate-Käufer, aber vertraglich über 25 J gebunden; Contribution-Modell (beyond value chain), Obligation kontrahiert statt behauptet"
    confidence: high
    status: verified
    scope: core
    market_role: fund
    nature_thesis: carbon_removal
    enabler_ref: "VCM"
    sources:
      - "Livelihoods PR 18.06.2026: 'Livelihoods and its Partners Launch a €150 Million Fund…' (livelihoods.eu/press-release-livelihoods-launches-lcf4) + PDF LCF4-Announcement_Press-Release_EN"
    updated: 2026-06-18
    note: "Vierter Livelihoods Carbon Fund; Nachfolger von LCF3 (F-29, €100M). ABGRENZUNG zu F-29: separates Vehikel, größer (€150M Ziel), 8 (teils neue) Corporate-Anker — McCain/MCB/Schneider Electric/Voyageurs du Monde neu vs LCF3-Anker (Bel/Chanel/Danone/Hermès/Mars/SAP); Danone/Hermès/Mars/SAP über beide. Manager: Livelihoods Venture (CEO Eric Soubeiran, Präsident/Co-Founder Bernard Giraud). Track-Record gesamt: 47 Projekte, 5,4 Mt CO₂ avoided/removed, 160 Mio. Bäume, 2,4 Mio. Menschen. Querverweis A3 (Multi-Year-Corporate-Offtake), B5 (Buyers'-Club/Anchor-Konzentration), A6/B10 (NbS + Community/Resilience), B3 (NbS vs Engineered CDR). Profil-Nachbar F-29 (LCF3)."

  - id: F-59
    name: New Forests — Global Landscape Opportunities (GLO) Strategy
    type: global natural capital fund (nature-based real assets)
    size: "Ziel A$1 Mrd. (~US$707M) Raise; Launch 15.06.2026. Stock-Typ: Target Raise (offen, kein Close)."
    geo: "global diversifiziert: 60–80% Developed Markets (US/Kanada/Europa/UK/AU/NZ), bis 30% Developed LatAm (Brasilien/Uruguay/Chile), max. 20% SE-Asien/übrige LatAm/Afrika"
    instrument: "Single, global integriertes Portfolio: nachhaltige Forstwirtschaft, Agrarland/Food-Production, Carbon-/Klima-Investments, Biodiversitäts-/Ecosystem-Markets"
    flow: "Long-duration Total Returns (Timber/Agri-Floor + Carbon-/Biodiversitäts-Add-ons); Inflation-Hedge, niedrige Korrelation zu traditionellen Asset-Klassen"
    payer_obligation: "Commodity-/Carbon-/Biodiversitäts-Käufer; kein Mandat"
    quadrant: revenue_case
    anchor: contract
    capital: institutional
    mismatch: "no — diversifiziertes Natural-Capital-Real-Asset (Timber/Agri-Floor + Carbon/Bio-Upside); sauber revenue_case/contract/institutional (Profil analog F-46/F-47/F-48)"
    confidence: high
    status: verified
    scope: core
    market_role: fund
    nature_thesis: mixed
    enabler_ref: "VCM"
    sources:
      - "ESG Today 15.06.2026: 'New Forests Launches A$1 Billion Global Natural Capital Fund' (esgtoday.com) — GLO-Strategie, A$1B/$707M Ziel, Allokation, institutional only"
    updated: 2026-06-18
    note: "ERSTER globaler Natural-Capital-Fund von New Forests (Sydney, gegr. 2005). ABGRENZUNG zu F-48 (New Forests ANZ Landscapes & Forestry Fund, A$600M, regional ANZ): F-59 ist global und größer — separates Vehikel, nicht F-48-Update. Institutional only (Pensions/Insurers/Family Offices/Endowments/Foundations). CEO Mark Rogers; Global Head of Investments David Shelton. Querverweis A8 (Institutional Capital Allocation; Real-Asset-Onramp), A7 (Nature-as-Asset: Duration/Inflation-Hedge/low correlation). Profil-Cluster Timberland-Funds F-37/F-46/F-47/F-48/F-50."

  - id: F-61
    name: MEAG Sustainable Forestry Equity Fund
    type: timberland / sustainable forestry equity fund (closed-end RAIF, Luxemburg)
    size: "$207M First Close (Feb 2024); Ziel $500–700M; Investments PNW 5.250 ha + Alabama 3.100 ha; Manager MEAG €371 Mrd AUM (31.03.2026)"
    geo: "US (60–80%), Australien + Neuseeland (je 10–20%)"
    instrument: "Forstland-Eigenkapital; ≥5% des Kapitals in initiale Afforestation; Timber-Floor + (Carbon-Upside plausibel, nicht belegt)"
    flow: "Timber (commodity); Carbon als möglicher Zusatzertrag (nicht bestätigt)"
    payer_obligation: "Holzabnehmer (commodity); kein naturgebundener Payer"
    quadrant: revenue_case
    anchor: contract
    capital: institutional
    mismatch: "no — klassisches Timberland-Real-Asset (Timber-Floor), Profil analog F-50 IWC / F-46 Campbell / F-47 Manulife / F-48 New Forests / F-59 New Forests GLO"
    confidence: medium
    status: verified
    scope: core
    market_role: fund
    nature_thesis: timber_agri_yield
    enabler_ref: "none"
    sources:
      - "Global AgInvesting: 'Munich Re's Asset Management Arm Makes Debut Forestry Investment in Pacific Northwest' (globalaginvesting.com, abgerufen 2026-06-22)"
      - "meag.com — Who we are / Institutional (Manager-AUM €371 Mrd. / €62 Mrd. extern, Stand 31.03.2026; abgerufen 2026-06-22)"
      - "Websearch-Validierung 2026-07-02 → [[2026-07-02_Validation_Register-36-Open-Entries]]"
    updated: 2026-07-02
    note: "MEAG = In-House-Asset-Manager von Munich Re/ERGO. Einstieg ins Timberland über RAIF (Luxemburg, closed-end), Debüt im Pacific Northwest. Auf Wunsch René in den Hank-Walks-the-Matrix-Revenue-Corner aufgenommen. needs_review: keine Fonds-AUM/Close belegt, Carbon-Overlay nicht bestätigt. Profil-Cluster Timberland F-37/F-46/F-47/F-48/F-50/F-59. Stützt A8 (institutionelle Timberland-Allokation) + A7 (Nature-as-Asset)."

  - id: F-62
    name: Stafford Capital Partners — Sustainable Timberland / Nature
    type: timberland / natural capital manager (Primaries + Secondaries)
    size: "Stafford International Timberland Continuation Fund $1,2 Mrd (Dez 2025; Roll-up der Timberland-Fonds VI/VII/VIII, 74 Core-Assets, perpetual); Manager-AUM $8,4 Mrd (30.09.2025); 6,3M acres US/NZ/AU/LatAm"
    geo: "global, mit Lateinamerika-Timberland-Exposure"
    instrument: "Timberland-Allokation (u.a. Secondaries) für institutionelle Investoren"
    flow: "Timber (Floor) + Carbon-Upside (nicht im Detail belegt)"
    payer_obligation: "Holz-/Carbon-Käufer; kein Mandat"
    quadrant: revenue_case
    anchor: contract
    capital: institutional
    mismatch: "no — institutionelles Timberland-Real-Asset (Profil-Cluster Timberland)"
    confidence: low
    status: verified
    scope: core
    market_role: fund
    nature_thesis: timber_agri_yield
    enabler_ref: "none"
    sources:
      - "Forest Trends Ecosystem Marketplace / TNC NatureVest: 'Gaining Ground — State of Private Investment in Nature 2026' (Juni 2026) — Stafford als einer der LatAm-Timberland-Allokatoren neben BTG, Nuveen, Campbell Global/JPM genannt"
      - "Websearch-Validierung 2026-07-02 → [[2026-07-02_Validation_Register-36-Open-Entries]]"
    updated: 2026-07-02
    note: "STUB — nur Namensnennung im Gaining-Ground-Report als LatAm-institutioneller Timberland-Allokator. Nicht in Matrix-Analysen zitieren, bis Primärquelle (Fonds/Struktur/Größe) verifiziert. Profil-Cluster Timberland F-37/F-46/F-47/F-48/F-50/F-59/F-61."

  - id: F-63
    name: Value Nature Fund I (Triodos IM + Fondaction)
    type: closed-end natural capital fund (Art. 9 SFDR intendiert)
    size: "€300M Ziel (~US$351M); Anker C$25M (~US$18M) von Fondaction; Launch 13.04.2026. Stock-Typ: Target Size / Anchor Commitment — kein First/Final Close belegt."
    geo: "Developed Markets: Europa, Kanada, USA"
    instrument: "Natural Real Assets — Umstellung von Farmland und Forst auf regenerative bzw. closer-to-nature Praktiken (Regenerative Agriculture + closer-to-nature Forestry); Ziel: Full Conversion aller Portfolio-Assets"
    flow: "Werterzeugung aus Umstellung nachhaltiger Food-/Timber-Supply-Chains; Inflations-/Volatilitäts-Hedge; messbare Impact-KPIs über 3 Säulen (Biodiversität/Ökosystemleistungen, Klima Mitigation/Adaptation, soziales Wohlergehen)"
    payer_obligation: "Commodity-/Food-/Timber-Abnehmer; kein Mandat"
    quadrant: revenue_case
    anchor: contract
    capital: institutional
    mismatch: "no — Natural-Capital-Real-Asset (Regen-Ag-/Forestry-Floor), sauber revenue_case/contract/institutional; Profil analog F-04 Mirova SLM / F-59 New Forests GLO"
    confidence: high
    status: verified
    scope: core
    market_role: fund
    nature_thesis: timber_agri_yield
    enabler_ref: "none"
    sources:
      - "ESG Today 13.04.2026: 'Triodos IM, Fondaction Launch New €300 Million Natural Capital Fund' (esgtoday.com) — Value Nature Fund I, €300M Ziel/US$351M, C$25M Fondaction-Anker, Art. 9 SFDR, Europa/Kanada/USA"
      - "RFSI Forum 2026: 'Fondaction Asset Management and Triodos Investment Management Launch €300M Natural Capital Fund Focused on Scaling Regen Ag' (rfsi-forum.com)"
    updated: 2026-06-22
    note: "Developed-Markets-Leg von Triodos IMs Zwei-Fonds-NbS-Vorstoß; komplementär zu F-65 (NBSIP, Emerging Markets). Beide unter Triodos Bank €500M-NbS-bis-2030-Commitment (Integrated Climate & Nature Strategy, ESG Today 04.12.2025). Fondaction Asset Management (Québec) bringt nordamerikanische Natural-Capital-Expertise, Triodos europäische Food-/Agri-Track-Record. Querverweis A8 (Institutional Capital Allocation), A7 (Nature-as-Asset: Inflation-Hedge/low correlation). Profil-Cluster F-04 Mirova SLM / F-53 ASR Farmland / F-59 New Forests GLO."

  - id: F-65
    name: Triodos Nature-Based Solutions Impact Platform (NBSIP)
    type: closed-end blended-finance NbS fund (DFI-anchored)
    size: "Größe/First Close nicht offengelegt (Stand Juni 2026 angekündigt). Teil zweier Triodos-IM-NbS-Privatfonds, kombiniertes Mobilisierungs-Ziel >€250M (frühere Angabe). Stock-Typ: angekündigt, keine belastbare Zahl."
    geo: "Emerging Markets: Afrika, Indien, Lateinamerika"
    instrument: "Blended Finance; nachhaltige Forstwirtschaft, Naturrestauration, Conservation, nachhaltige Landwirtschaft"
    flow: "NbS-Projektrenditen; öffentliche/DFI- + institutionelle Co-Investoren (Crowding-in)"
    payer_obligation: "unclear — Projekt-Cashflows + DFI-Backing auf Fonds-/Tranchen-Ebene"
    quadrant: revenue_case
    anchor: contract
    capital: blended
    mismatch: "watch — angekündigt, Struktur/Größe/Anker noch nicht belegt"
    confidence: medium
    status: needs_review
    scope: core
    market_role: fund
    nature_thesis: mixed
    enabler_ref: "none"
    sources:
      - "Triodos IM — 'Investing in Nature-based Solutions' (triodos-im.com/solutions/institutional-solutions/nature-based-solutions; abgerufen 2026-06-22)"
      - "Investment Officer: 'Triodos IM aims 500 mln euro investment biodiversity' (cms.investmentofficer.com) — zwei Privatfonds 2026, Emerging- vs Developed-Markets-Split"
      - "ESG Today 04.12.2025: 'Triodos Launches New Integrated Climate and Nature Strategy' (esgtoday.com) — €500M NbS bis 2030"
      - "Websearch-Validierung 2026-07-02 → [[2026-07-02_Validation_Register-36-Open-Entries]]"
    updated: 2026-07-02
    note: "Emerging-Markets-/DFI-Leg von Triodos IMs Zwei-Fonds-NbS-Vorstoß; komplementär zu F-63 (Value Nature Fund I, Developed Markets). Adressiert v.a. Development Finance Institutions. needs_review: keine First-Close-/Größenangabe belegt; Name/Struktur als 'Platform' vs 'Fund' noch unscharf. Querverweis A8 (Institutional Allocation), B11 (DFI-Anker → institutionelles Crowding-in, analog F-52 Ardian Averrhoa). Beide Triodos-Funds unter €500M-bis-2030-Commitment."

  # F-64 (Ökopunkte/Eingriffsregelung) am 2026-06-15 ausgegliedert → enabler_markets_register.yaml.md E-03.
  # Begründung: Rolle 0 (Regime), kein Fund. Siehe Concepts/enabler-markets-vs-funds-classification.md

  # ─── NEU 2026-06-25: Investierbare Mandate-Produkte (Hank-Walk Top-right) ───

  - id: F-66
    name: Gresham House BSIF — Habitat Banks (Environment Bank)
    type: nature infrastructure fund (UK BNG habitat banks)
    size: "GHBC-Strategie ~$380M Ziel (Willis Towers Watson als Cornerstone); Environment Bank Ltd = Portfolio-Business im British Sustainable Infrastructure Fund (BSIF); potenzieller Kapitalbedarf >£1 Mrd über 5 J; Ziel ~8.000 ha Habitat Banks bis 2026"
    geo: England (UK)
    instrument: "Eigenkapital in Habitat Banks (betrieben von Environment Bank, F-44), die statutarische BNG-Units erzeugen und an verpflichtete Bauträger verkaufen"
    flow: "Verkauf von BNG-Units (Regulatory Compliance Payment)"
    payer_obligation: "Bauträger — gesetzlich (Environment Act 2021, 10% Biodiversity Net Gain seit Feb 2024)"
    quadrant: underwritable   # wie F-44; im Anchor-Matrix-Text als contractable/underwritable geführt (Unit verkäuflich) — Tagging-Differenz dokumentiert
    anchor: mandate
    capital: institutional
    mismatch: "no — investierbarer Wrapper um den BNG-Operator F-44; das tatsächlich zeichenbare Produkt der charge/contractable-Ecke"
    confidence: high
    status: verified
    scope: core
    market_role: fund
    nature_thesis: bio_onground
    enabler_ref: "UK BNG"
    sources:
      - "Gresham House PR: 'Strategy to accelerate restoration of UK biodiversity' (greshamhouse.com/news-media)"
      - "IPE Real Assets: 'WTW cornerstones Gresham House's $380m biodiversity strategy' (realassets.ipe.com)"
      - "UNPRI: 'Gresham House — Habitat banks as nature-related infrastructure investment' (unpri.org)"
    updated: 2026-06-25
    note: "Investierbarer Fonds-Wrapper zu F-44 Environment Bank. Vorher fehlte das Vehikel im Register. Anchor-Matrix-Hank-Walk Top-right-Beleg (England)."

  - id: F-67
    name: Big Nature Impact Fund (BNIF / UK Nature Impact Fund)
    type: blended nature fund (Finance Earth, DEFRA-anchored)
    size: "£64,6M First Close (Mai 2026; Ziel £90–120M, 12-J-Fonds); DEFRA £30M First-Loss-Cornerstone; Zurich Insurance, Admiral, Esmée Fairbairn, Church of England SIIP"
    geo: England (UK)
    instrument: "Partnerschaft mit Landeignern; Rendite aus High-Integrity Carbon Credits + BNG-Units"
    flow: "Carbon Credits + BNG-Units"
    payer_obligation: "BNG-verpflichtete Bauträger (mandate) + freiwillige Carbon-Käufer"
    quadrant: underwritable   # gemischter Stack; BNG-Anteil mandate-getrieben, Carbon-Overlay
    anchor: mandate
    capital: blended
    mismatch: "watch — gemischt (Carbon + BNG); Nature-Produkt ist der BNG-Anteil, Carbon trägt mit"
    confidence: high
    status: verified
    scope: core
    market_role: fund
    nature_thesis: mixed
    enabler_ref: "UK BNG + VCM"
    sources:
      - "Finance Earth: BNIF First Close £64,6M (finance.earth/fund/uknature; PR Mai 2026)"
      - "GOV.UK: 'Update on the Big Nature Impact Fund'; AgriInvestor: 'England's biodiversity net gain market — how it works'"
    updated: 2026-06-25
    note: "2025 als UK Nature Impact Fund relauncht (uknaturefund.com). Gemanagt von Environmental Finance Ltd / Finance Earth."

  - id: F-68
    name: Conservation Equity Management (US Mitigation Banking Platform)
    type: private equity conservation platform (wetland/stream/species banking)
    size: "AUM n/a; 28 Conservation Assets / 9 Mitigation Banks in 9 Staaten (Roll-up Apr 2026); 5.734 acres Wetland + 58.907 ft Stream"
    geo: USA (South, Midwest, Mid-Atlantic)
    instrument: "Besitz/Betrieb von Wetland- & Stream-Mitigation-Banks (Clean Water Act §404) + Species/Conservation Banks (Endangered Species Act); Verkauf von Credits an verpflichtete Permittees"
    flow: "Verkauf von Mitigation/Conservation Credits (Regulatory Compliance Payment)"
    payer_obligation: "Permittees — gesetzlich (CWA §404 / ESA)"
    quadrant: underwritable   # wie F-44; Unit verkäuflich → im Matrix-Sinn contractable
    anchor: mandate
    capital: institutional
    mismatch: "no — reifster Mandate-Biodiversitätsmarkt (~$3,5B, >2.900 Banks, 25 J); PE-Roll-up macht ihn zeichenbar"
    confidence: medium
    status: verified
    scope: core
    market_role: fund
    nature_thesis: bio_onground
    enabler_ref: "US Wetland/Conservation Banking (CWA §404 / ESA)"
    sources:
      - "PR Newswire / Morningstar 23.04.2026: 'Conservation Equity Management Expands National Mitigation Banking Platform'"
      - "cem-tx.com; EPA 'Mitigation Banks under CWA §404'; Marktgröße ~$3,5B (market_claims_register A-Serie)"
      - "Websearch-Validierung 2026-07-02 → [[2026-07-02_Validation_Register-36-Open-Entries]]"
    updated: 2026-07-02
    note: "Kyle Bass / Terry Anderson (Dallas). Erster US-Mitigation-Banking-Fund-Eintrag; Regime lag bisher nur im enabler_markets_register. Anchor-Matrix-Hank-Walk Top-right (USA-Beleg)."

  - id: F-69
    name: Terrasos (Colombia Habitat Banks)
    type: habitat bank operator (biodiversity credits)
    size: "Terrasos-spezifisch: 13 Habitat Banks, 7.288 ha (5 Ökosysteme, seit 2017, IDB-gestützt); Kolumbien-weit >16 Banks/8.144 ha; Voluntary-Bio-Credit-Ziel $1M; LDN Fund $6,5M Investment"
    geo: Kolumbien
    instrument: "Habitat Banks unter Colombian Compensatory Conservation Framework; Voluntary Biodiversity Credits (El Globo = erste Ausgabe)"
    flow: "Verkauf von Offset-/Biodiversity-Credits (mandate + voluntary Overlay)"
    payer_obligation: "verpflichtete Entwickler (Compensatory Framework) + freiwillige Käufer"
    quadrant: underwritable
    anchor: mandate   # weicher als UK BNG (regulatorischer Rahmen + voluntary Overlay)
    capital: blended
    mismatch: "watch — Mandate weicher als UK; investierbar bisher v.a. über LDN Fund (F-33), kein eigenes Vehikel"
    confidence: medium
    status: verified
    scope: core
    market_role: operator
    nature_thesis: bio_onground
    enabler_ref: "Colombian Compensatory Conservation Framework"
    sources:
      - "Environmental Policy Innovation Center: 'Terrasos and the evolution of habitat banks in Colombia' (policyinnovation.org)"
      - "terrasos.co; Initiative 20x20"
      - "Websearch-Validierung 2026-07-02 → [[2026-07-02_Validation_Register-36-Open-Entries]]"
    updated: 2026-07-02
    note: "Emerging zweiter Mandate-Biodiversitätsfall neben UK BNG. Aus nature_funds_candidates ins Hauptregister gezogen."

  # ─── NEU 2026-06-25 (Recherche-Nachtrag): US-Mitigation-Banking-Scale + AU-Jurisdiktion ───

  - id: F-70
    name: Resource Environmental Solutions (RES)
    type: ecological restoration / mitigation banking platform (PE-backed)
    size: "Größte US-Restaurations-Firma; 39 Standorte; >40.000 acres Wetlands/Streams/Habitats restauriert (seit 2007). KKR Mehrheit seit 2016; Onex Partners (Onex Partners V) Investment 2022"
    geo: USA
    instrument: "Wetland-/Stream-/Habitat-Mitigation-Banks (Clean Water Act §404) + Conservation/Species Banks (ESA); auch Stormwater/Resilience"
    flow: "Verkauf von Mitigation/Conservation Credits (Regulatory Compliance Payment)"
    payer_obligation: "Permittees — gesetzlich (CWA §404 / ESA)"
    quadrant: underwritable
    anchor: mandate
    capital: institutional
    mismatch: "no — größter Player des reifsten Mandate-Markts; KKR/Onex = institutionelles Kapital, nicht Nische"
    confidence: high
    status: verified
    scope: core
    market_role: fund
    nature_thesis: bio_onground
    enabler_ref: "US Wetland/Conservation Banking (CWA §404 / ESA)"
    sources:
      - "Businesswire 07.02.2022: 'RES to Receive New Investment from Onex Partners and Continued Investment from KKR'"
      - "res.us; KKR 2016 Mehrheitsbeteiligung (KKR North America Fund XI)"
    updated: 2026-06-25
    note: "Größer und institutioneller als F-68 CEM. Headline-Beleg, dass der US-underwritable-Corner KKR/Onex-Größe hat. Partner-JV mit F-71 EIP (Georgia)."

  - id: F-71
    name: Ecosystem Investment Partners (EIP)
    type: real assets PE firm (mitigation banking)
    size: ">$1B AUM; ~$1,5B seit Gründung 2006 über fünf Fonds (EIP V Final Close >$400M, 2025); 55+ aktive Mitigation Banks, 90+ Projekte in 19 Staaten; >53.000 acres Wetlands + 260 mi Streams"
    geo: USA
    instrument: "Erwerb/Restauration/dauerhafter Schutz von Conservation Properties; Verkauf von Mitigation Credits (Wetland/Stream/Habitat)"
    flow: "Verkauf von Mitigation Credits (Regulatory Compliance Payment)"
    payer_obligation: "Permittees — gesetzlich (CWA §404 / ESA)"
    quadrant: underwritable
    anchor: mandate
    capital: institutional
    mismatch: "no — reines Real-Assets-Mitigation-Banking; 'turns environmental law into real assets'"
    confidence: high
    status: verified
    scope: core
    market_role: fund
    nature_thesis: bio_onground
    enabler_ref: "US Wetland/Conservation Banking (CWA §404 / ESA)"
    sources:
      - "Businesswire 09.10.2025: 'Ecosystem Investment Partners Nears $1.5B Raised with $400 Million Fifth Fund'"
      - "ecosystempartners.com; ImpactAlpha (Fund IV $455M)"
    updated: 2026-06-25
    note: "Ältester reiner Mitigation-Banking-Fonds-Manager (seit 2006). JV mit F-70 RES."

  - id: F-72
    name: GreenCollar (Australia — Nature Repair Market / NaturePlus)
    type: environmental markets developer & investor (PE-owned)
    size: "Bewertung ~A$800M (2023); KKR 2020 (49%, $100M) → Ontario Teachers' Pension Plan Mehrheit (2023). Größter nature-based ACCU-Anbieter Australiens"
    geo: Australien
    instrument: "Biodiversity Credits über NaturePlus + staatlich gedeckte Biodiversity Certificates des Nature Repair Market (Nature Repair Act 2023, live seit Anfang 2025); auch Carbon/Water/Plastics"
    flow: "Verkauf von Biodiversity/NaturePlus Credits + Nature Repair Certificates"
    payer_obligation: "freiwillige Käufer + (Nature Repair Market) staatlich gedeckte, handelbare Certificates; mandate-Härtung im Aufbau"
    quadrant: underwritable
    anchor: mandate
    capital: institutional
    mismatch: "watch — Markt jung (eine Methode bis 2025), Anker weicher als UK BNG/US Banking; institutionell gehalten (OTPP)"
    confidence: high
    status: verified
    scope: core
    market_role: operator
    nature_thesis: bio_onground
    enabler_ref: "AU Nature Repair Act 2023 / NSW BOS"
    sources:
      - "OTPP 2023 (otpp.com): Ontario Teachers' übernimmt KKR-Anteil an GreenCollar (~A$800M)"
      - "greencollar.com.au — NaturePlus erste 8.500 Credits (Nov 2024); cer.gov.au — Nature Repair Market scheme"
    updated: 2026-06-25
    note: "Dritte Jurisdiktion (AU) neben UK/US im underwritable-Corner. KKR taucht hier wie bei F-70 RES auf — institutionelles Muster."

  # ─── NEU 2026-06-25 (Tiefen-Recherche alle Quadranten) ───
  # Protection: Debt-for-Nature-Welle + Conservation Trust Funds / PFP

  - id: F-73
    name: Gabon Blue Bond (Debt-for-Nature Conversion 2023)
    type: sovereign debt-for-nature swap
    size: "$500M Blue Bond (refinanziert $500M Staatsanleihen zu $436M; ~$163M Conservation Funding); DFC $500M politische Risikoversicherung; BofA Arrangeur"
    geo: Gabun (30% Meeresschutz-Commitment)
    instrument: "Sovereign Blue Bond über SPV; erster auf afrikanischem Festland"
    flow: "Conservation-Zahlungen aus Schuldendienst-Ersparnis"
    payer_obligation: "Government of Gabon (Schuldenvertrag + Meeresschutz-Covenants)"
    quadrant: protect
    anchor: sovereign
    capital: institutional
    mismatch: "no — sauberer Sovereign-Schutz-Case; Risiko via DFC-Versicherung"
    confidence: high
    status: verified
    scope: core
    market_role: instrument
    nature_thesis: bio_onground
    enabler_ref: "sovereign"
    sources:
      - "TNC Newsroom: 'TNC Announces Debt Conversion for Ocean Conservation in Gabon' (nature.org)"
      - "BofA Pressemitteilung 14.08.2023; Bloomberg 15.08.2023"
    updated: 2026-06-25
    note: "4. TNC-Nature-Bond (nach Seychelles/Belize/Barbados). Aus nature_funds_candidates ins Hauptregister."

  - id: F-74
    name: Barbados Blue Bond (Debt-for-Nature Conversion 2022)
    type: sovereign debt-for-nature swap
    size: "$150M IDB-Garantie + $73,2M Blue Loan + TNC-Garantie; ~$50M Conservation Funding"
    geo: Barbados (Ziel 30% Marine Protected Areas)
    instrument: "Blue Loan mit IDB+TNC-Garantiestruktur; CIBC-Tranche"
    flow: "Conservation-Zahlungen aus Schuldendienst-Ersparnis"
    payer_obligation: "Government of Barbados (vertraglich)"
    quadrant: protect
    anchor: sovereign
    capital: blended
    mismatch: "no"
    confidence: high
    status: verified
    scope: core
    market_role: instrument
    nature_thesis: bio_onground
    enabler_ref: "sovereign"
    sources:
      - "TNC Newsroom: 'TNC Announces Its Third Global Debt Conversion in Barbados' (nature.org); IADB; ImpactAlpha Sept 2022"
    updated: 2026-06-25

  - id: F-75
    name: Seychelles Blue Bond (Debt-for-Nature Swap 2016)
    type: sovereign debt-for-nature swap (Pioniertransaktion)
    size: "$21,6M TNC-Darlehen löst $29,6M Staatsschuld ab (5,4% Discount); $5M Grants; SeyCCAT Trust Fund (~$430k/Jahr)"
    geo: Seychellen (410.000 km² Meeresschutz)
    instrument: "TNC-Impact-Capital-Darlehen; Conservation Trust Fund (SeyCCAT)"
    flow: "Conservation-Zahlungen via SeyCCAT"
    payer_obligation: "Government of Seychelles (Rückzahlung via SeyCCAT)"
    quadrant: protect
    anchor: sovereign
    capital: blended
    mismatch: "no — historische erste Nature-Bond-Transaktion weltweit"
    confidence: high
    status: verified
    scope: core
    market_role: instrument
    nature_thesis: bio_onground
    enabler_ref: "sovereign"
    sources:
      - "TNC: 'World's First Nature Bonds Project Reaches Final Step in Seychelles' (nature.org); Commonwealth Case Study"
      - "Toth 'Nature Finance in Action' 2026-05 (korroborierend: EEZ-Schutz 0,04% → 30%)"
    updated: 2026-06-25

  - id: F-76
    name: Bahamas Debt Conversion for Marine Conservation (2024)
    type: sovereign debt-for-nature swap (TNC Nature Bonds)
    size: "~$300M Schulden refinanziert; ~$124M über 15 J für Meeresschutz; IDB-Support"
    geo: Bahamas (Bahamas Protected Areas System)
    instrument: "Debt Conversion; IDB-Garantie/Versicherung; TNC Nature Bonds"
    flow: "Conservation-Zahlungen aus Schuldendienst-Ersparnis"
    payer_obligation: "Government of The Bahamas (vertraglich)"
    quadrant: protect
    anchor: sovereign
    capital: blended
    mismatch: "no — 5. globaler Debt-for-Nature-Swap"
    confidence: high
    status: verified
    scope: core
    market_role: instrument
    nature_thesis: bio_onground
    enabler_ref: "sovereign"
    sources:
      - "TNC Newsroom: 'TNC Announces Innovative Nature Bonds project in The Bahamas' (nature.org); IDB; ImpactAlpha Nov 2024"
    updated: 2026-06-25

  - id: F-77
    name: El Salvador Debt-for-Nature Swap (Río Lempa 2024)
    type: sovereign debt-for-nature swap (größter weltweit)
    size: "$1B größter Debt-for-Nature-Swap weltweit; ~$352M über 20 J für Lempa-Wasserscheide; JPMorgan Arrangeur; DFC $1B politische Risikoversicherung"
    geo: El Salvador (Río Lempa Wasserscheide — erstmals Süßwasser/Watershed im Zentrum)
    instrument: "Debt Conversion; DFC-Versicherung; CABEI-Beteiligung"
    flow: "Conservation/Restoration-Zahlungen aus Schuldendienst-Ersparnis"
    payer_obligation: "Government of El Salvador (vertraglich)"
    quadrant: protect
    anchor: sovereign
    capital: institutional
    mismatch: "no — erster Freshwater/Watershed-Fokus statt Marine; größtes Volumen"
    confidence: high
    status: verified
    scope: core
    market_role: instrument
    nature_thesis: bio_onground
    enabler_ref: "sovereign"
    sources:
      - "LatinFinance 2025 Deals of the Year; DFC/JPMorgan-Strukturierung (2024); $1B/$352M Río Lempa"
    updated: 2026-06-25

  - id: F-78
    name: Cabo Verde Debt-for-Climate Swap (Portugal 2023)
    type: bilateral debt-for-climate swap
    size: "~€12M (Tranche eines €140M-Schuldenpakets) in einen Umwelt-/Klimafonds; Portugal als Gläubiger"
    geo: Cabo Verde
    instrument: "Bilateraler Debt Swap (Portugal); nationaler Umwelt-/Klimafonds"
    flow: "Klima-/Umweltinvestitionen aus Schuldenerlass"
    payer_obligation: "Government of Cabo Verde (Fonds-Zweckbindung)"
    quadrant: protect
    anchor: sovereign
    capital: public
    mismatch: "watch — klein; Governance des Fonds entscheidend"
    confidence: medium
    status: verified
    scope: core
    market_role: instrument
    nature_thesis: mixed
    enabler_ref: "sovereign"
    sources:
      - "Euronews/Grist 2023: Portugal–Cabo Verde Debt-for-Nature/Climate Swap"
      - "Websearch-Validierung 2026-07-02 → [[2026-07-02_Validation_Register-36-Open-Entries]]"
    updated: 2026-07-02
    note: "Erster EU-geführter (Portugal) Debt-for-Climate-Swap; Volumen klein, daher needs_review."

  - id: F-79
    name: Legacy Landscapes Fund (LLF)
    type: conservation trust fund (Sinking + Endowment)
    size: "Ziel $1B Endowment; Grants $1M/Jahr für ≥15 J an bis zu 30 Schutzgebiete; >60.000 km²"
    geo: "Global South (30+ Schutzgebiete)"
    instrument: "Conservation Trust Fund; öffentliche (BMZ/KfW, AFD) + private Donoren; perpetuierliche Basiskosten-Finanzierung"
    flow: "Langfrist-Grants an Protected-Area-Management (kein Markt-Cashflow)"
    payer_obligation: "Donoren (öffentlich + philanthropisch); Endowment-Erträge"
    quadrant: protect
    anchor: none
    capital: blended
    mismatch: "no — ehrlicher Trust-Fund-Mechanismus für Protection ohne Markt"
    confidence: high
    status: verified
    scope: core
    market_role: instrument
    nature_thesis: bio_onground
    enabler_ref: "none (Trust Fund)"
    sources:
      - "legacylandscapes.org; UNESCO World Heritage Centre; gegr. 2020 (post-2020 CBD-Framework)"
    updated: 2026-06-25
    note: "Trust-Fund-Pol der Protection-Ecke (Gegenstück zu Bonds): Donor-Endowment finanziert Basiskosten in perpetuity."

  - id: F-80
    name: Enduring Earth / Project Finance for Permanence (PFP)
    type: durable conservation finance model (Multi-Partner)
    size: "8 PFPs (Brasilien ARPA, Kanada Great Bear, Kolumbien Herencia, Mongolei, Mexiko Herencia Maya, Namibia for Life u.a.); ~231M ha geschützt; 4 weitere PFPs in Arbeit (~127M ha)"
    geo: "global (Amazonas, Kanada, Bhutan, Peru, Mongolei, Namibia, Mexiko)"
    instrument: "Project Finance for Permanence: einmaliges geschlossenes Funding-Closing (öffentlich + philanthropisch + Staat) sichert Schutzgebiets-Management dauerhaft"
    flow: "Transition-Fund-Auszahlungen an Schutzgebiete; Staat übernimmt nach Ramp-down"
    payer_obligation: "Donoren-Koalition + Staat (vertragliche Conservation-Commitments / Single-Close)"
    quadrant: protect
    anchor: sovereign
    capital: blended
    mismatch: "no — strukturstärkster Protection-Mechanismus (bindender Single-Close + Sovereign-Co-Commitment)"
    confidence: high
    status: verified
    scope: core
    market_role: instrument
    nature_thesis: bio_onground
    enabler_ref: "sovereign + philanthropic"
    sources:
      - "enduringearth.org (TNC/WWF/Pew/ZOMALAB); Pew Charitable Trusts; WWF-GEF"
    updated: 2026-06-25
    note: "Repräsentiert den PFP-Cluster (inkl. Brazil ARPA, Bhutan for Life, Great Bear). Härtester Anker der Protection-Ecke: Single-Close + Sovereign-Commitment."

  # Underwritable: US-Mitigation-Banking-Vertiefung + UK Nutrient Neutrality

  - id: F-81
    name: Westervelt Ecological Services (WES)
    type: mitigation / conservation banking (corporate-owned)
    size: ">27.000 acres Wetland/Species-Habitat; ~50 aktive Projekte in 7 Staaten (AL, CA, CO, FL, MS, NE, TN); gegr. 2006"
    geo: USA
    instrument: "Wetland-/Stream-/Species-Mitigation- und Conservation-Banks (CWA §404 / ESA)"
    flow: "Verkauf von Mitigation/Conservation Credits (Regulatory Compliance Payment)"
    payer_obligation: "Permittees — gesetzlich (CWA §404 / ESA)"
    quadrant: underwritable
    anchor: mandate
    capital: corporate
    mismatch: "no — etablierter US-Mitigation-Banker (Westervelt Company, Alabama)"
    confidence: high
    status: verified
    scope: core
    market_role: operator
    nature_thesis: bio_onground
    enabler_ref: "US Wetland/Conservation Banking (CWA §404 / ESA)"
    sources:
      - "wesmitigation.com; westervelt.com/businesses/ecological-services"
    updated: 2026-06-25
    note: "Corporate-owned (kein PE) — Ergänzung zu F-68/F-70/F-71 im US-underwritable-Cluster."

  - id: F-82
    name: Wild Capital (UK Nutrient Neutrality / Habitat Banks)
    type: habitat bank operator (UK nutrient neutrality + BNG)
    size: "Wild Capital Fund I geschlossen (2026); Optionsvereinbarungen ~£27M Pipeline; BNG-Units + Nutrient-Neutrality-Credits (74 LPAs)"
    geo: England (UK)
    instrument: "Nutrient-Neutrality-Credits (Habitats Regulations, seit 2019) + BNG-Units; Lease-Modell mit Landeignern"
    flow: "Verkauf von Nutrient-Credits/BNG-Units an verpflichtete Bauträger"
    payer_obligation: "Bauträger — gesetzlich (Nutrient Neutrality / Habitats Regs; BNG)"
    quadrant: underwritable
    anchor: mandate
    capital: institutional
    mismatch: "watch — kleiner privater Operator; Nutrient-Neutrality-Markt fragmentiert, Staat greift via Environmental Delivery Plans ein (2026)"
    confidence: medium
    status: verified
    scope: core
    market_role: operator
    nature_thesis: bio_onground
    enabler_ref: "UK Nutrient Neutrality (Habitats Regs) + BNG"
    sources:
      - "wild-capital.co.uk; Natural England Nutrient Mitigation Scheme (gov.uk 2026)"
      - "Websearch-Validierung 2026-07-02 → [[2026-07-02_Validation_Register-36-Open-Entries]]"
    updated: 2026-07-02
    note: "Zweiter UK-Compliance-Markt (Nutrient Neutrality) neben BNG. Beleg, dass die underwritable-Ecke mehrere Mandate-Märkte hat."

  # Revenue: voluntary Biodiversity Credits + institutionelle Natural-Capital-Fonds

  - id: F-83
    name: rePLANET (Wallacea Biodiversity Credits)
    type: biodiversity credit developer (voluntary)
    size: "Größte Bio-Credit-Pipeline am Markt: ≥11 Projekte, ~250.000 ha, ~3,04M Credits / 10,6M Biodiversity Units über 20-30 J; Preis-Ziel $5-10/Credit"
    geo: global (UK-Sitz)
    instrument: "Voluntary Biodiversity Credits via Wallacea Trust Methodik (open-source)"
    flow: "Verkauf freiwilliger Biodiversity Credits"
    payer_obligation: "freiwillige Käufer (kein Mandat)"
    quadrant: revenue_case
    anchor: voluntary
    capital: corporate
    mismatch: "watch — bio_onground, aber voluntary: Käufer optional (sell-but-soft). Reinrassiges Biodiversitäts-Produkt ohne Payer-Zwang."
    confidence: medium
    status: verified
    scope: core
    market_role: operator
    nature_thesis: bio_onground
    enabler_ref: "VBM (voluntary)"
    sources:
      - "replanet.org.uk; Wallacea Trust Methodik; Biodiversity Credit Alliance (Operator-Katalog)"
    updated: 2026-06-25
    note: "Seltener Fall: Biodiversität IST das Produkt — aber freiwillig. Kontrast zu mandate-getriebenem BNG/Wetland-Banking. Peers: Savimbo, CreditNature, Wilderlands, Terrasos (F-69)."

  - id: F-84
    name: Foresight Natural Capital (FNC Ltd + FNC II)
    type: natural capital fund (UK/Europa)
    size: "~£0,3 Mrd NAV (UK-Strategie); FNC II Europa-Fokus; institutionell (East Riding + West Yorkshire Pension Funds +£27M Jan 2025)"
    geo: UK + Europa
    instrument: "Afforestation, Forestry, Permanent Tree Crops, Peatland Restoration, BNG, Regenerative Agriculture"
    flow: "Timber/Crop-Erträge + Carbon + BNG-Units (UK)"
    payer_obligation: "Commodity-Abnehmer + Carbon-Käufer + (BNG-Anteil) verpflichtete Bauträger"
    quadrant: revenue_case
    anchor: contract
    capital: institutional
    mismatch: "no — Natural-Capital-Real-Asset; BNG-Anteil hebt Teile Richtung underwritable"
    confidence: high
    status: verified
    scope: core
    market_role: fund
    nature_thesis: timber_agri_yield
    enabler_ref: "VCM + UK BNG (Teil)"
    sources:
      - "foresight.group/strategies-funds/private-markets/natural-capital; Foresight £0,3bn NAV (Jan 2025)"
    updated: 2026-08-14
    note: "Pensionsfonds-getragen; mischt Forestry-Floor mit BNG/Peatland/Regen-Ag. Profil-Cluster F-04/F-53/F-59/F-63. ENRICHMENT 2026-08-14 (Intake 2026-07-31-Scan, Item A — Joe Curley/Foresight Group, LinkedIn 2026-07-21; nachträglich freigegeben): **£500 Mio. Wachstumsziel** für die UK-Strategie; **8.000 ha Afforestation-Pipeline**; bereits **über 13.000 ha** unter Management; **LGPS-Pensionsanker** (Local Government Pension Funds — deckt sich mit den bereits erfassten East Riding / West Yorkshire Pension Funds); Nachfragetreiber: das Vereinigte Königreich importiert **über 80% seines Holzes**. Framing durchgängig 'Nature as Infrastructure'. Kein neuer Fund, kein neuer Claim — reine Anreicherung. HÄRTEGRAD: mittel (Sponsor-Kommunikation über LinkedIn, keine Primärdokumentation der Zahlen). Renés Comment am Clipping: 'arguments for david zurick uk project' → NRF-UK-Material. Cross-ref F-128 (Columbia Threadneedle/Carlshead — dasselbe 'Nature as Infrastructure'-Framing, aber mandate-verankert statt contract), F-130 (Lloyds Multi-Payer)."

  - id: F-85
    name: Just Climate — Natural Climate Solutions Strategy
    type: natural climate solutions fund (Generation IM)
    size: "~$375M von Pensions-/Versicherungsfonds (2025/26); LatAm-Strategie via Akquisition Good Karma Partners (Mai 2026)"
    geo: global (Schwerpunkt LatAm)
    instrument: "Investments in Natural Climate Solutions (Forst/Restauration/Carbon Removal)"
    flow: "Carbon Removal Credits + Real-Asset-Erträge"
    payer_obligation: "Corporate-Offtaker + Carbon-Käufer"
    quadrant: revenue_case
    anchor: contract
    capital: institutional
    mismatch: "watch — NCS/Carbon-anchored; Bio = Co-Benefit"
    confidence: high
    status: verified
    scope: core
    market_role: fund
    nature_thesis: carbon_removal
    enabler_ref: "VCM"
    sources:
      - "Just Climate (Generation IM, Al Gore/David Blood); New Private Markets / ImpactAlpha: '~$375M for natural climate solutions'"
    updated: 2026-06-25

  # Adjacent: Luxus-Patronage (Beleg für Cultural/Reputational Flow)

  - id: F-86
    name: Kering Regenerative Fund for Nature (+ LVMH ACT for Biodiversity)
    type: corporate biodiversity / regenerative-ag fund (CSR / patronage)
    size: "Kering for Nature Fund €5M+ ('One Million Hectares'); 14 Projekte / 10 Länder / ~1,1M ha; mit Conservation International. LVMH ACT for Biodiversity: €5M/5 J, Ziel 5M ha (UNESCO MAB)"
    geo: "global (Luxus-Lieferketten: Baumwolle, Wolle, Kaschmir, Leder)"
    instrument: "Grants für Umstellung auf regenerative Praktiken in Marken-Lieferketten; kein investierbares Vehikel"
    flow: "kein Markt-Cashflow; Reputations-/Marken-Nutzen für das Haus"
    payer_obligation: "Konzern freiwillig (Reputation/Markenwert); kein regulatorischer Zwang"
    quadrant: protect
    anchor: voluntary
    capital: corporate
    mismatch: "watch — kein Investitionsvehikel; aber Payer-Typ 'Luxus-Patronage' ist konzeptionell relevant: Marke zahlt für Zugehörigkeit/Seltenheit/Herkunft, nicht für eine Commodity"
    confidence: high
    status: verified
    scope: adjacent
    market_role: operator
    nature_thesis: bio_onground
    enabler_ref: "none (corporate patronage)"
    sources:
      - "Kering + Conservation International: Regenerative Fund for Nature (2021); WWD/Conservation.org; LVMH ACT for Biodiversity (UNESCO MAB)"
    updated: 2026-06-25
    note: "Beleg für 'Cultural/Reputational Flow' (Hank-Walk Flow-Kapitel): außergewöhnliche Orte erzeugen Geschichte/Zugehörigkeit statt Commodity. Anker-Offene Frage: 150-Jahre-Haus kann Partnerschaft schlecht still beenden → Reputations-Stake potenziell härter als Goodwill."

  # ─── NEU 2026-06-25 (RSCF-Partner-Scan, restorationfacility.org) ───
  # Restoration Seed Capital Facility (UNEP/BMU × Finance in Motion) = Enabler/De-Risking-Pipeline; hier die unterstützten Fonds/Developer

  - id: F-87
    name: Ecotierra / Urapi Sustainable Land Use Fund
    type: agroforestry impact fund (Developer + Investment Adviser)
    size: "Urapi Sustainable Land Use Fund $50M, voll investiert (Peru/Honduras/Kolumbien, 4 Projekte); Kuska-Agroforestry-Investment $10,8M (Juni 2024)"
    geo: Lateinamerika
    instrument: "Agroforestry-JVs mit Kooperativen; Land-Use-Investments (Urapi Fund)"
    flow: "Agroforestry-Erträge + Carbon Credits"
    payer_obligation: "Commodity-Abnehmer + freiwillige Carbon-Käufer"
    quadrant: revenue_case
    anchor: contract
    capital: blended
    mismatch: "watch — Agroforestry/Carbon; Bio = Co-Benefit; RSCF-de-risked Pipeline"
    confidence: medium
    status: verified
    scope: core
    market_role: fund
    nature_thesis: carbon_removal
    enabler_ref: "VCM (RSCF-Seed-Capital)"
    sources:
      - "restorationfacility.org/partners (RSCF Partner seit 2021); ecotierra.co"
      - "Websearch-Validierung 2026-07-02 → [[2026-07-02_Validation_Register-36-Open-Entries]]"
    updated: 2026-07-02

  - id: F-88
    name: Shared Wood Company (SWC)
    type: large-scale NbS investment manager (Frankreich)
    size: "Series A (Betrag undisclosed) backed by AXA IM Alts + ENGIE; gegr. 2021 Paris; NbS Real Assets LatAm/Afrika/Europa"
    geo: Afrika, Lateinamerika, Europa
    instrument: "Large-scale NbS: Forest/Biodiversity Conservation + Restoration + Agroforestry Value Chains"
    flow: "Carbon Credits + Value-Chain-Erträge"
    payer_obligation: "Carbon-Käufer + Value-Chain-Abnehmer"
    quadrant: revenue_case
    anchor: voluntary
    capital: blended
    mismatch: "watch — Conservation-Anteil real, aber Cashflow VCM/Value-Chain-getragen"
    confidence: medium
    status: verified
    scope: core
    market_role: operator
    nature_thesis: bio_onground
    enabler_ref: "VCM (RSCF-Seed-Capital)"
    sources:
      - "restorationfacility.org/partners (RSCF Partner seit 2022); thesharedwood.com"
      - "Websearch-Validierung 2026-07-02 → [[2026-07-02_Validation_Register-36-Open-Entries]]"
    updated: 2026-07-02

  - id: F-89
    name: Campo Capital Impact Fund
    type: impact fund (PE, Native Plantations + Agroforestry)
    size: "Campo Impact Fund: Ziel $70M (10-J-Fonds, 5-J-Investment-Periode, 6 Projekte); RSCF-Erstpartner (2023); >10 Mt CO2, 1,5 Mt Timber"
    geo: Lateinamerika
    instrument: "PE in native species plantations + agroforestry + forest conservation"
    flow: "Timber + Agrar-Erträge + Carbon"
    payer_obligation: "Commodity-Abnehmer + Carbon-Käufer"
    quadrant: revenue_case
    anchor: contract
    capital: blended
    mismatch: "no — Timber/Agri-Floor + Carbon; First-time-Manager (RSCF SL1)"
    confidence: medium
    status: verified
    scope: core
    market_role: fund
    nature_thesis: timber_agri_yield
    enabler_ref: "VCM (RSCF-Seed-Capital)"
    sources:
      - "restorationfacility.org/partners (RSCF Partner seit 2023); campocapital.com"
      - "Websearch-Validierung 2026-07-02 → [[2026-07-02_Validation_Register-36-Open-Entries]]"
    updated: 2026-07-02

  - id: F-90
    name: Impact Earth / Amazon Biodiversity Fund (ABF)
    type: impact fund (Biodiversitäts-positive Geschäfte)
    size: "Amazon Biodiversity Fund (ABF): R$250M Final Close (Anfang 2024; neue Investoren BNDES + Soros EDF); 8 Portfolio-Firmen; designed 2019 (USAID/CIAT), investiert seit 2020"
    geo: Brasilianischer Amazonas
    instrument: "Equity/Venture in biodiversity-positive Businesses (Legal Amazon)"
    flow: "Unternehmens-Erträge + Carbon/Bio-Co-Benefits"
    payer_obligation: "Kunden der Portfolio-Firmen + Carbon-Käufer"
    quadrant: revenue_case
    anchor: contract
    capital: blended
    mismatch: "watch — selten bio_onground-orientiert (Biodiversity-positive), aber früh/klein"
    confidence: medium
    status: verified
    scope: core
    market_role: fund
    nature_thesis: bio_onground
    enabler_ref: "VCM (RSCF-Seed-Capital)"
    sources:
      - "restorationfacility.org/partners (RSCF Partner seit 2023); impactearth.co.uk"
      - "Websearch-Validierung 2026-07-02 → [[2026-07-02_Validation_Register-36-Open-Entries]]"
    updated: 2026-07-02
    note: "Gehört in das dünne bio_onground-Set (Biodiversität als Fokus), neben F-03/F-34/F-35/F-83/F-92."

  - id: F-91
    name: Hummingbirds
    type: NbS project developer (Frankreich)
    size: "€50M/$59M Equity (Feb 2026; Proparco/Swedfund/BII je €15M, EDFI Carbon Sinks Guarantee); Entity Hummingbirds Gondwana SAS; gegr. 2022; 10–15 NbS-Projekte über 2–3 J."
    geo: Afrika, Lateinamerika, Südostasien (tropischer Gürtel)
    instrument: "Greenfield-NbS-Projektentwicklung + Finanzierung für VCM; Capacity Building lokaler Operatoren"
    flow: "Voluntary Carbon Credits (NbS)"
    payer_obligation: "freiwillige Carbon-Käufer (VCM)"
    quadrant: revenue_case
    anchor: voluntary
    capital: blended
    mismatch: "watch — reiner VCM-Developer; Käufer optional"
    confidence: medium
    status: verified
    scope: core
    market_role: operator
    nature_thesis: carbon_removal
    enabler_ref: "VCM (RSCF-Seed-Capital)"
    sources:
      - "restorationfacility.org/partners (RSCF Partner seit 2026); hummingbirds.eu"
      - "Websearch-Validierung 2026-07-02 → [[2026-07-02_Validation_Register-36-Open-Entries]]"
    updated: 2026-07-02

  - id: F-92
    name: Natural Investments (naturalcapital.earth)
    type: conservation finance platform (impact-first)
    size: "Natural-Capital-Gruppe; Pipeline >1M ha (Simbabwe, Sambia, Botswana, Namibia); blended/first-loss catalytic; RSCF-Partner (2023); noch im Aufbau (kein Fonds-AUM)"
    geo: Afrika (südliches Afrika)
    instrument: "Origination/Strukturierung landscape-level Conservation-Investments; commercially viable Vehikel"
    flow: "diversifizierte Income-Modelle (Restoration/Biodiversity/Resilience)"
    payer_obligation: "gemischt; Käufer/Investoren je Vehikel"
    quadrant: revenue_case
    anchor: voluntary
    capital: blended
    mismatch: "watch — impact-first, früh; Bankability noch im Aufbau (RSCF-de-risked)"
    confidence: medium
    status: verified
    scope: core
    market_role: operator
    nature_thesis: bio_onground
    enabler_ref: "RSCF-Seed-Capital"
    sources:
      - "restorationfacility.org/partners (RSCF Partner seit 2026); naturalcapital.earth/about-us/natural-investments"
      - "Websearch-Validierung 2026-07-02 → [[2026-07-02_Validation_Register-36-Open-Entries]]"
    updated: 2026-07-02
    note: "Landscape-level Conservation in südl. Afrika; bio_onground-Set."

  # ─── NEU 2026-06-25: Value-without-payer-Archetyp (NAC) ───

  - id: F-93
    name: Intrinsic Exchange Group (IEG) — Natural Asset Companies (NAC)
    type: corporate structure / proposed asset class (ecosystem-service equity)
    size: "Noch nicht deployed (kein lebender NAC). Illustratives UK-Beispiel: 100.000 ha → ~£239M/Jahr Ecosystem-Service-Value, ~£7,5 Mrd EPR-Asset-Value, ~£17 Mrd potenzieller Market Value bis Jahr 10. Capital Stack Seed→IPO (25-40%→7-12% IRR)"
    geo: global (Pipeline; UK/Working-Lands-Beispiele)
    instrument: "NAC sichert 'Ecological Rights' an Ökosystemleistungen einer Landschaft; jährlicher Ecological Performance Report (EPR) nach NCAP/SEEA-EA; kapitalisiert Total Economic Value INKL. Non-Use-Values; Listing-Ziel via IPO"
    flow: "appraised ecosystem-service value (überwiegend NICHT-cash); 'monetisable revenues from selected services' = kleiner Anteil (PES/Credits, wo vorhanden)"
    payer_obligation: "KEINE für den Großteil — Total Economic Value inkl. Non-Use-Value hat keinen verpflichteten Zahler; Cash nur, wo ein PES/Credit/Offtake existiert"
    quadrant: unclear
    anchor: none
    capital: institutional
    mismatch: "yes — Archetyp value-without-payer: kapitalisiert Wert (inkl. Non-Use), kein obligierter Käufer. Genau die 'make nature an asset class runs the arrow backwards'-These (NI-37)."
    confidence: high
    status: verified
    scope: core
    market_role: instrument
    nature_thesis: label_screen
    enabler_ref: "WEF-10-Priority-Tool (NAC, 'not yet deployed'); NCAP/SEEA-EA Accounting"
    sources:
      - "IEG-Dokumente Juni 2026 (Criteria for High-Potential NAC Opportunities; NAC Capital Stack Seed→IPO; Valuing a NAC — UK Example/LCAW; Working Lands Intake Form)"
      - "WEF × McKinsey 'Finance Solutions for Nature' 2025-09 (NAC = 1 von 10 Priority Solutions, scort low/'not yet deployed') — Source Note 2025-09_WEF-McKinsey_Finance-Solutions-for-Nature.md"
      - "NYSE/SEC NAC-Listing-Regel zurückgezogen Jan 2024 (politischer Backlash, Public-Lands) — Wikipedia 'Natural Asset Company' / Federal Register"
      - "Websearch-Validierung 2026-07-02 → [[2026-07-02_Validation_Register-36-Open-Entries]]"
    updated: 2026-07-02
    note: "Der reinste value-without-payer-Fall im Register und der perfekte Hank-Foil: tut exakt das, was der Sektor verspricht (Wert → Asset-Klasse → Kapital fließt), aber der Payer für den Großteil des £239M/Jahr-Werts fehlt. NYSE-Listing-Route 2024 tot; IEG strukturiert privat weiter. WEF bestätigt: NACs 'not yet deployed'. Intake-Form fragt selbst nach Offtake/Supply-Contracts/Cashflow — d.h. am Ende lehnt sich der NAC an genau die Anker, die Hank sucht."

  - id: F-94
    name: GreenTrees — Mississippi Alluvial Valley ARR (Climate Impact Partners Offtake)
    type: ARR-Reforestation-Developer/Operator (US)
    size: "Einzeldeal 1 Mio. Removal Credits (CIP für ungenannten Fortune-Global-500-Käufer, 2026); kumuliert ~2,5 Mt aus dem Projekt seit 2020"
    geo: USA (Mississippi Alluvial Valley; größtes US-Reforestation-Programm)
    instrument: "Native Hardwood Reforestation; Carbon Removal Credits (ARR). Hält die ersten je unter ICVCM Core Carbon Principles approved Reforestation-Credits"
    flow: "Removal Credits an Corporate-Offtaker. Deal-Struktur: Hälfte bereits ausgegebene Credits + Hälfte noch in Verifizierung — schließt bewusst die Cashflow-Lücke zwischen Verifizierung und Landowner-Auszahlung und gibt dem Käufer mehr Liefer-Sicherheit"
    payer_obligation: "Corporate-Offtaker (ungenannt, Fortune Global 500); freiwillig, aber ICVCM-CCP-Qualitätsanker + vertraglich datierter Offtake"
    quadrant: revenue_case
    anchor: voluntary
    capital: corporate
    mismatch: "watch — freiwilliger Käufer/VCM, aber CCP-Anker + datierter Offtake härten die Obligation; Struktur-Innovation adressiert das Cashflow-Timing (parallel Mombak F-12 / WB Amazon Outcome Bond F-10)"
    confidence: medium
    status: verified
    scope: core
    market_role: operator
    nature_thesis: carbon_removal
    enabler_ref: "VCM (ICVCM CCP)"
    sources:
      - "Climate Impact Partners Pressemitteilung (PR Newswire): 'Climate Impact Partners Secures a Historic One Million Tonne Carbon Removals Purchase from GreenTrees Mississippi Alluvial Valley ARR Project' (https://www.prnewswire.com/news-releases/climate-impact-partners-secures-a-historic-one-million-tonne-carbon-removals-purchase-from-greentrees-mississippi-alluvial-valley-arr-project-302797307.html)"
      - "Elena Doms / Oxygen Conservation — 'The Nature Premium #5' (LinkedIn, 26.06.2026, media, sekundär)"
    updated: 2026-06-26
    note: "Intake aus Inbox 015_Markets (Hank-Quellenscan). Operator-Profil analog F-12 Mombak (Developer + datierter Corporate-Offtake), hier US/ARR statt Amazonas. DISTINKTIV: erste ICVCM-CCP-approved Reforestation-Credits + half-issued/half-verified-Struktur als Cashflow-Timing-Lösung — relevanter Datenpunkt für A3 (Corporate Forward Offtake) und A4 (Integrity-Anker). Käufer CIP = Intermediär/Portfolio-Manager (kein eigener Fund-Eintrag); GreenTrees = das investierbare Operating-Asset. Cross-ref A3.25/A3.26, A4.x."

  - id: F-95
    name: Arbor Day Impact Fund
    type: catalytic early-stage project finance facility
    size: "n/a (Fondsgröße undisclosed); Impact-first catalytic Debt/Equity; Partner Working Trees (Brasilien) + Ponterra La Esperanza (Mexiko)"
    geo: n/a (zu verifizieren)
    instrument: "catalytic Early-Stage-Project-Finance-Facility, designed to support pre-offtake project operations (NbS Carbon)"
    flow: catalytic Kapital in pre-offtake-Phase
    payer_obligation: n/a
    quadrant: revenue_case
    anchor: none
    capital: blended
    mismatch: watch
    confidence: low
    status: verified
    scope: core
    market_role: fund
    nature_thesis: carbon_removal
    enabler_ref: "none"
    sources:
      - "Bridging the Disconnect / Art of Forests & Hamerkop (Ponterra Case Study) 2026-06-29"
      - "Websearch-Validierung 2026-07-02 → [[2026-07-02_Validation_Register-36-Open-Entries]]"
    updated: 2026-07-02
    note: "STUB (Einzelerwähnung, keine Größe/Struktur belegt). Finanzierte eine catalytic Early-Stage-Facility für Ponterras pre-offtake Operations (F-22). Relevanz: adressiert genau den 'Missing Middle' / Pre-Offtake-Catch-22 (A8.50/A8.51, CAND-24) mit catalytic Kapital. Nicht zitieren/mappen bis Größe, Vehikel-Struktur und Geo verifiziert (Websearch Arbor Day Foundation Impact Fund)."

  - id: F-96
    name: Fondo Nimbus
    type: project finance lender (biodiversity-credit-backed)
    size: "$270k Bio-Credit-backed Project-Finance-Loan an Ponterra (La Esperanza, Mexiko; erster bekannter Bio-Credit-besicherter Loan); Fondo Nimbus = mex. Impact-Fonds"
    geo: Mexiko (La Esperanza, Ponterra)
    instrument: "biodiversity-credit-backed Project-Finance-Loan"
    flow: Loan an Restoration-Projekt, bedient über Biodiversity-Credit-Revenue
    payer_obligation: Biodiversity-Credit-Käufer (Projekt-Revenue bedient Loan)
    quadrant: revenue_case
    anchor: standard
    capital: blended
    mismatch: watch
    confidence: low
    status: verified
    scope: core
    market_role: fund
    nature_thesis: bio_onground
    enabler_ref: "Biodiversity-Credit-Schema (zu spezifizieren)"
    sources:
      - "Bridging the Disconnect / Art of Forests & Hamerkop (Ponterra Case Study) 2026-06-29"
      - "Websearch-Validierung 2026-07-02 → [[2026-07-02_Validation_Register-36-Open-Entries]]"
    updated: 2026-07-02
    note: "STUB (Einzelerwähnung, keine Größe belegt). Seltenes Specimen: biodiversity-credit-BACKED Loan (Bio-Credit als Anker für Fremdkapital, nicht nur Spot-Verkauf) für Ponterras La-Esperanza-Projekt Mexiko (F-22). Strukturell relevant für A6/A7 (Biodiversität als finanzierbarer Asset-Layer) — Bio-Credit trägt hier eine Loan-Obligation. Nicht zitieren/mappen bis Loan-Größe, Bio-Credit-Schema und Fondo-Nimbus-Struktur verifiziert."

  - id: F-97
    name: Chestnut Carbon
    type: ARR/afforestation developer (US, native forest)
    size: ">46,7 Mio. Bäume auf >70.000 acres (Stand 2026); Microsoft-Offtake >7 Mt über 25 J. (2025); Kimmeridge-backed"
    geo: USA (Südosten)
    instrument: "Afforestation/Restoration auf marginalem Farm-/Weideland mit nativen Arten (Verra ARR + IFM); FSC Verified Impact for Biodiversity Conservation"
    flow: "Removal Credits (Microsoft 25-J-Offtake, >7 Mt, benannt/datiert); verifizierte Biodiversität als Qualitäts-/Premium-Layer auf der Tonne"
    payer_obligation: "Corporate-Offtaker (Microsoft, benannt/datiert), freiwillig (Net-Zero-Selbstbindung)"
    quadrant: revenue_case
    anchor: contract
    capital: institutional
    mismatch: "no — benannter, datierter Offtake trägt; Biodiversität als verifizierter Aufschlag auf Carbon, nicht eigenständiger Payer"
    confidence: high
    status: verified
    scope: core
    market_role: operator
    nature_thesis: carbon_removal
    enabler_ref: "VCM (offtake) + FSC Verified Impact (Biodiversity)"
    sources:
      - "Web-Verifikation 2026-06-30 (chestnutcarbon.com; ESG Today 'Microsoft Signs Deal to Remove up to 3 Million Tons of Carbon Through U.S. Forest Project'; PRNewswire 02/2025)"
      - "Sylvera 'Biodiversity premiums / ROI of co-benefits' (sylvera.com/blog/biodiversity-premiums-co-benefits) — CCB-Premium ~30% (Markt-Claim, NICHT Chestnut-spezifisch)"
    updated: 2026-06-30
    note: "Erstes US-Projekt seines Typs mit FSC Verified Impact for Biodiversity Conservation (Feb 2026) — Biodiversität wird verifiziert und mit Aufschlag bepreist, bleibt aber Passagier auf der Carbon-Tonne (kein eigenständiger Bio-Payer; 'Tip, nicht Bill'). Backer: Kimmeridge. US-ARR-Cluster mit F-12 Mombak, F-94 GreenTrees. Relevanz Hank-Walk 'Who Pays to Keep Nature Alive' (NI-43, Revenue-Ecke): stärkster Fall für 'Carbon zahlt für biodiversen Wald'. Querverweis market_claims_register: Biodiversitäts-Premium bereits formalisiert in A5.16 (CCB-Co-Benefit +30% Premium, willingness-to-pay, confidence high, Deloitte/TNC) + nuanciert A5.31 (Co-Benefit-Premiums decken Social-Integrity-Kosten nicht, Forest Trends VCM 2025). F-97 = Vehikel-Beleg zu A5.16; KEIN offener Claim-Kandidat."

  - id: F-98
    name: Mitsiry Biodiversity and Climate Fund (MBCF)
    type: blended finance fund (private equity/debt) + TA-Facility
    size: "$50M Ziel; EUR 200k DFCD Origination-Grant zur Fund-Etablierung"
    geo: "Madagaskar (primär), Mosambik, Komoren (südwestlicher Indischer Ozean)"
    instrument: "Fremd-/Eigenkapital in 13–15 lokale KMU (nachhaltige Landwirtschaft, Forstwirtschaft, Aquakultur, erneuerbare Energien, Ökosystem-Restauration)"
    flow: "KMU-Umsätze (Agrar/Forst/Aquakultur/Energie); keine Biodiversitäts- oder Carbon-Credit-Verkäufe als Cashflow-Mechanismus"
    payer_obligation: "DFCD (niederländischer Klimafonds) für Origination/TA; kommerzielles Kapital für Senior-Tranche; keine naturgebundene Zahlungspflicht"
    quadrant: revenue_case
    anchor: voluntary
    capital: blended
    mismatch: "watch — Biodiversität ist Fondsmission und Screening-Kriterium, nicht das gehandelte Produkt; Cashflow kommt aus Portfolio-KMU-Umsätzen"
    confidence: high
    status: verified
    scope: core
    market_role: fund
    nature_thesis: timber_agri_yield
    enabler_ref: "none"
    sources:
      - "DFCD/WWF-NL Ankündigung via acceleratingimpact.org (Grant-Betrag, Fund-Director-Zitat Koloina Ramaromandray)"
      - "Miarakap + Kinomé eigene Seiten (miarakap.com; kinome.fr)"
      - "CEPF Grant-Datenbank (Capacity-Building Mitsiry Pipeline)"
      - "Global Innovation Lab for Climate Finance 2026-Cohort-Selektion (climatefinancelab.org/news/lab-selection-2026, 2026-03-12, aktualisiert 2026-04-29) — unabhängiges Aktualitäts-Signal"
      - "Kinomé Stellenausschreibung 'Chargé.e de déploiement – Amérique Latine' (jobs.makesense.org, datiert 2026-02-05)"
    updated: 2026-07-03
    note: "Über Climate Finance Lab identifiziert (2026-Cohort). Existenz + laufender Betrieb doppelt unabhängig bestätigt: DFI-Pressemitteilung (DFCD/WWF-NL) UND Aktualitäts-Check (Lab-Selektion März/April 2026, aktive Stellenausschreibung Feb 2026). Biodiversität ist Mission/Screen, Zahlungsträger sind KMU-Sektorumsätze — reiht sich neben F-30 &Green als 'standard/voluntary'-Anker-Fall."

  - id: F-99
    name: The Fund for Nature (CrossBoundary)
    type: blended debt fund (HoldCo-Struktur — Senior Debt, konzessionäre Mezzanine, Equity)
    size: "$100M Zielgröße; soll bis zu $900M kommerzielles Kapital über Carbon-Offtakes hebeln"
    geo: "Subsahara-Afrika (Pilot)"
    instrument: "HoldCo mit Projekt-SPVs; Carbon-Credits aus NbS-Removal (Wald-/Mangroven-Restauration) + Avoided-Emissions (Torfmoor-Erhalt); standardisierte 'Simple Agreements for Future Offtake' (SAFO) mit Corporate-Offtakern"
    flow: "Carbon-Credit-Verkäufe an Corporate-Offtaker via SAFO; Rückzahlung von Debt/Mezzanine/Equity aus Carbon-Revenue"
    payer_obligation: "Corporate Carbon-Offtaker (SAFO-Vertragspartner)"
    quadrant: revenue_case
    anchor: contract
    capital: blended
    mismatch: "watch — Biodiversität/Community-Benefit-Sharing sind Folge besserer Carbon-Deal-Konditionen, kein eigenständiger Payer"
    confidence: high
    status: verified
    scope: core
    market_role: fund
    nature_thesis: carbon_removal
    enabler_ref: "VCM"
    sources:
      - "crossboundary.com/the-fund-for-nature/ (Sponsor-eigene Seite, HoldCo/SAFO-Struktur)"
      - "Convergence Blended Finance Grant-Portfolio-Eintrag (unabhängige Drittquelle, $200k Design-Grant, bestätigt Struktur)"
      - "FMO Projektdetail (fmo.nl/project-detail/65533, Repayable Development Contribution, ~Okt 2025)"
      - "CrossBoundary aktive Stellenausschreibungen mehrerer Standorte (crossboundary.applytojob.com, Built In; Stand 2026-07)"
    updated: 2026-07-03
    note: "Über Climate Finance Lab identifiziert. Existenz stark bestätigt (Convergence als unabhängige Drittquelle + aktive Sponsor-Stellenausschreibungen). Wermutstropfen: Q1-2025-Kürzung von Grant-Funding (USAID-Politikwechsel) verzögert First Close — Sponsor CrossBoundary selbst zeigt aber klare laufende Aktivität, kein Existenz-Risiko. Klarer Carbon-primary-Fall: Biodiversität ist Narrativ-Layer auf Offtake-Ökonomie."

  - id: F-100
    name: Responsible Commodities Facility (RCF)
    type: "SPV-Green-Bond (Senior-/Subordinated-Tranchen) + Kreditvergabe an Soja-/Mais-Produzenten"
    size: "$60M (4. Investitionsrunde, Aug 2025); GCF-Commitment $85M (März 2026); Ziel $100–200M kurzfristig, perspektivisch ~$500M mit GCF-Backing"
    geo: "Brasilien (Cerrado)"
    instrument: "Green Bonds an institutionelle Investoren/DFIs; Kredite an Soja-/Mais-Farmen gegen internen No-Deforestation/No-Conversion-Standard (strenger als brasilianisches Forstgesetz), Blockchain-Rückverfolgbarkeit"
    flow: "Farmer-Kreditrückzahlung aus Verkauf von deforestation-free Soja/Mais an Corporate-Abnehmer (McDonald's, Tesco, Sainsbury's, Waitrose); bedient Green-Bond-Tranchen"
    payer_obligation: "institutionelle Bondholder (Senior-Tranche) + DFIs/Corporates (Subordinated-/Anker-Tranche); Endzahler sind Commodity-Abnehmer"
    quadrant: revenue_case
    anchor: contract
    capital: blended
    mismatch: "no — sauberer Commodity-Green-Bond; Biodiversität (Cerrado-Hotspot) ist Eligibility-Screen, kein gehandeltes Produkt"
    confidence: high
    status: verified
    scope: core
    market_role: fund
    nature_thesis: timber_agri_yield
    enabler_ref: "none"
    sources:
      - "IDB Invest Projektseite (idbinvest.org/en/projects/responsible-commodities-facility-rcf)"
      - "Climate Bonds Initiative Marktreport (Brazil Sustainable Debt H1 2025)"
      - "SIM (Sustainable Investment Management) News-Feed: GCF $85M (2026-03-27), McDonald's als Investor (2026-02-12), Team-Ausbau Brasilien (2026-04-16), 4. Investitionsrunde $60M/280 Farmen + S&P brAA(sf)-Rating (2025-08-13)"
      - "Green Finance Institute Case Study; BVRio; Net Zero Investor"
    updated: 2026-07-03
    note: "Über Climate Finance Lab identifiziert. Mit Abstand am stärksten verifiziert der drei neuen Einträge — durchgehender Nachrichtenfluss bis in den Monat der Recherche (April 2026), mehrere unabhängige DFI-/Finanzpresse-Quellen. Bestätigt These 1:1: Biodiversität reitet auf Agri-Commodity-Umsatz, kein eigener Payer."

  - id: F-101
    name: IMPAQTO Capital Amazon Andes Fund
    type: blended finance fund (Fremd-/Eigenkapital)
    size: "$30M Ziel (3. IMPAQTO-Vehikel); Fund I real geschlossen bei $2,1M (Jan 2025, 6 Portfolio-Firmen, Ziel übertroffen)"
    geo: "Andiner Amazonas (Ecuador; geplante Ausweitung Kolumbien/Peru/Bolivien)"
    instrument: "Fremd-/Eigenkapital in Prozessoren, Exporteure und Ingredient-Firmen (Kakao, Spezialitätenkaffee, natürliche Inhaltsstoffe) — weiter oben in der Wertschöpfungskette als Kleinbauern"
    flow: "Rückzahlung aus kommerziellem Umsatz der Prozessoren/Exporteure (Agri-Commodity); 'deforestation-free/regenerativ' als Marktpositionierung"
    payer_obligation: "Blended-Kapital (philanthropisch/konzessionär + private LPs, Fund-I-Muster: Sorenson Impact Foundation, Full Spectrum, CREAS Ecuador u.a.); Endzahler = Käufer der Agrarprodukte"
    quadrant: revenue_case
    anchor: voluntary
    capital: blended
    mismatch: "watch — reitet auf Agri-Wertschöpfungskette (Kakao/Kaffee); Waldschutz ist Positionierung/Ko-Nutzen, kein Payer-Mechanismus"
    confidence: medium
    status: verified
    scope: core
    market_role: fund
    nature_thesis: timber_agri_yield
    enabler_ref: "none"
    sources:
      - "climatefinancelab.org/ideas/impaqto-capital-amazon-andes-fund/ (Lab-Profil, Größe, Sektoren, Stage)"
      - "ImpactAlpha: Fund-I-Close Jan 2025 ($2,1M, Ziel übertroffen) + Amazon-Andes-Fund-Launch (benannter GP/Strategy Lead)"
      - "IMPAQTO Substack Jan 2025 (impaqtocapital.substack.com/p/impaqto-capital-surpasses-target)"
      - "Global Innovation Lab 2026-Cohort-Selektion (climatefinancelab.org/news/lab-selection-2026) — Recency-Signal"
    updated: 2026-07-03
    note: "Manager real und aktiv (Fund I geschlossen, Folgeinvestment Juli 2025 in Muyu Education). Amazon Andes Fund selbst noch in Lab-Inkubation, nicht kapitalisiert — pre-raise, aber kein Vaporware. Agri-Value-Chain-Finance mit Waldschutz-Sprache, kein direkter Bio-/Carbon-Credit-Verkauf."

  - id: F-102
    name: The Natural Investments Platform
    type: blended finance platform (Protected Cell Company + Foundation)
    size: "$100M Ziel; bestehende Projekte $27M mobilisiert, 170.000 ha geschützt (Track Record vor Platform-Struktur)"
    geo: "südliches Afrika (aktive Projekte Simbabwe, Sambia; geplante Ausweitung Botswana, Namibia)"
    instrument: "Projekt-SPVs unter einer Protected Cell Company; 'nature-linked bonds' nach Risikotranche + Equity + Grants"
    flow: "nicht offengelegt — vermutlich Conservation-Area-Revenue (Tourismus/Wildlife-Ökonomie), evtl. Carbon-/Bio-Credits; Mechanismus in keiner Quelle spezifiziert"
    payer_obligation: "institutionelle Impact-Investoren, Family Offices, philanthropisches Kapital (Natural Capital Foundation)"
    quadrant: unclear
    anchor: voluntary
    capital: blended
    mismatch: "watch — bio-forward gerahmt (Hektar geschützt als Haupt-KPI), aber gehandeltes Instrument/Cashflow-Mechanismus nirgends offengelegt"
    confidence: medium
    status: needs_review
    scope: core
    market_role: fund
    nature_thesis: bio_onground
    enabler_ref: "none"
    sources:
      - "climatefinancelab.org/ideas/the-natural-investments-platform/ (Lab-Profil, PCC-Struktur)"
      - "naturalcapital.earth (Sponsor-Seite: Middle Zambezi + Liuwa-Chiawa-Projekte, WEF-UpLink-Preis)"
      - "AWF/stevecunliffe.com (unabhängige Gründer-Bio-Bestätigung, Stephen Cunliffe)"
      - "Foresight Group 2026 (foresight.group/news-insights) — unabhängiges Recency-Signal"
      - "RSCF-Partnerschafts-Ankündigung (Restoration Seed Capital Facility, 1M+ ha Ziel)"
    updated: 2026-07-03
    note: "Sponsor und Einzelprojekte real, aktiv, unabhängig bestätigt (WEF, AWF, Foresight). Bester Bio-Framing-Fall der Lab-Kohorte, aber Cashflow-Mechanismus der 'nature-linked bonds' bleibt in allen Quellen unspezifiziert — needs_review bis Struktur klarer."

  - id: F-103
    name: Amazon Food&Forest Bioeconomy Financing Initiative
    type: blended-finance platform (Debentures + philanthropischer TA-Fonds)
    size: "Pilot: 17 Projekte auf Schutzgebieten/IPLC-Land Brasilien; Marktphase-Ziel $23,12M"
    geo: "brasilianischer Amazonas"
    instrument: "private Debentures (Senior kommerziell/Impact + Subordinated konzessionär) + philanthropischer Fonds für TA/Garantien/Returnable Grants"
    flow: "Rückzahlung aus Umsätzen von KMU/Kooperativen/indigen geführten Bioökonomie-Betrieben (Waldprodukte, Community-Tourismus, Handwerk); kein Credit-Verkauf"
    payer_obligation: "private/kommerzielle Debenture-Investoren (Senior) + konzessionäre/philanthropische Geldgeber (Subordinated/TA)"
    quadrant: revenue_case
    anchor: voluntary
    capital: blended
    mismatch: "watch — Enterprise-/Livelihood-Finance, Biodiversität/vermiedene Landnutzungs-Emissionen sind Impact-KPI, kein Preisträger"
    confidence: medium
    status: verified
    scope: core
    market_role: fund
    nature_thesis: timber_agri_yield
    enabler_ref: "none"
    sources:
      - "climatefinancelab.org/ideas/amazon-foodforest-bioeconomy-financing-initiative/ (Lab-Profil)"
      - "Mongabay (unabhängige Journalismus-Quelle), Dez 2025: 'New financial tools boost traditional bioeconomy projects in the Amazon'"
      - "TNC Brazil IFACC-Programm (nature.org, langjähriger Track Record)"
      - "Impact Bank + Pan-Amazon Bioeconomy Network + NatureFinance Post-COP30-Studie (unabhängiges Recency-Signal)"
    updated: 2026-07-03
    note: "Sponsoren (Impact Bank, TNC Brazil) unabhängig bestätigt aktiv, inkl. Mongabay-Journalismus abseits von Lab/CPI-eigenen Quellen. Reines SME-/Enterprise-Debt, kein Carbon-/Bio-Credit-Vehikel."

  - id: F-104
    name: "Caaporã | The Socio-Climate Benefits Fund"
    type: "Agrosilvopastoral-Unternehmen + Investmentvehikel (Rural Partnership Agreements)"
    size: "Vale Fund ~R$45M über 4 Jahre; verwandtes Kaeté-Vehikel R$80M FIDC (in Strukturierung, 2025) + R$100M FIP mit BNDES — Bezug zum ursprünglichen 2018-Lab-Konzept unklar"
    geo: "brasilianischer Amazonas (Kaeté/Grupo Caaporã)"
    instrument: "Rural Partnership Agreements mit Kleinbauern (20-30% Anteil an Agroforst-/Silvopastoral-Ernte); neueres Modell inkl. Carbon-Credits aus Weide-Restauration"
    flow: "Verkauf von Agroforst-/Silvopastoral-Produkten (Açaí, Kakao, Paranüsse, Low-Carbon-Protein) + ggf. Carbon-Credit-Verkauf"
    payer_obligation: "Vale Fund (Corporate/philanthropisch) + weitere Kaeté-Investoren; Endabnehmer der Agroforst-Produkte"
    quadrant: revenue_case
    anchor: contract
    capital: blended
    mismatch: "watch — reitet auf Agroforst-Commodity + Carbon; Waldrestauration/Biodiversität ist Impact-Erzählung, nicht eigenständiges Produkt"
    confidence: medium
    status: needs_review
    scope: core
    market_role: fund
    nature_thesis: timber_agri_yield
    enabler_ref: "none"
    sources:
      - "climatefinancelab.org/ideas/caapora-the-socio-climate-benefits-fund-2/ (Lab-Profil, 2018-Cohort, Kontakt Luis Laranja/Kaeté)"
      - "grupocaapora.com.br (Seite zuletzt geändert 2026-01-12, Fundo Vale als aktueller Investor gelistet)"
      - "AgFeed: R$80M-FIDC-Plan von Luis Laranja (unabhängige brasilianische Wirtschaftspresse)"
      - "NatureHub-Interview + Terra.com.br-Profil des CEO (unabhängig)"
    updated: 2026-07-03
    note: "Sponsor (Grupo Caaporã/Kaeté) eindeutig aktiv, aktuell gepflegte Website, unabhängige 2025/26-Presse. ABER: unklar, ob 'Socio-Climate Benefits Fund' (Lab-Name 2018) identisch ist mit dem 2025 in Strukturierung befindlichen R$80M FIDC — needs_review bis Namens-/Vehikel-Identität mit Kaeté direkt geklärt."

  - id: F-105
    name: Tunza Fund
    type: "Evergreen-Umbrella-Kreditfazilität (Mikrofinanz + Private Debt + TA-Facility)"
    size: "Phase 1 (Maasai Mara) $10M Ziel; 10-Jahres-Ziel >90.000-100.000 ha; erste Darlehen via $600k Sponsor-Commitments finanziert"
    geo: "Kenia, Maasai-Mara-Ökosystem (geplante Replikation)"
    instrument: "Darlehen an Landowner/Conservancy-Unternehmen, ESG-Covenants für Vorzugskonditionen"
    flow: "Darlehensrückzahlung aus Landowner-Einkommenswachstum, Conservancy-Tourismusgebühren und Carbon-Einkommen"
    payer_obligation: "Landowner/Conservancy-Betriebe (Rückzahler); Kapitalgeber Platcorp Foundation + Impact-Investoren"
    quadrant: revenue_case
    anchor: voluntary
    capital: blended
    mismatch: "watch — Rückzahl-Engine ist Tourismus+Carbon+Agri/Livestock-Einkommen-Mix, Biodiversität ist Mission/Reporting-Metrik"
    confidence: high
    status: verified
    scope: core
    market_role: fund
    nature_thesis: mixed
    enabler_ref: "none"
    sources:
      - "climatefinancelab.org/ideas/tunza-fund/ (Lab-Profil)"
      - "WWF-UK Case-Study-Factsheets (2025-02 und 2025-04, granulare Zahlen, 'Full Launch 2025')"
      - "Platcorp Foundation Q3-2025-Report + Ecofin Agency ($10M Swedfund-Linie, Juli 2025) + FinTech-Breakthrough-Award März 2026"
    updated: 2026-07-03
    note: "Stärkstes needs_review→verified-Upgrade der Runde: sowohl Sponsor (Platcorp, finanziell gesund, mehrfach unabhängig belegt) als auch Vehikel selbst (WWF-Factsheets mit datierten Zahlen, kombinierte Management-Company für 4 Phase-1-Conservancies) zeigen konkreten, aktuellen Fortschritt."

  - id: F-106
    name: Structured Finance for Nature (SFN)
    type: "Special Purpose Vehicle (Equity + Mezzanine-Debt + Green Bond)"
    size: "$50M Ziel Bond-Tranche ('Model Forests and Biodiversity Bond'); $100M SFN insgesamt; Sponsor-Ziel 1 Mio. ha bis 2026"
    geo: "Südostasien (Forest Carbon operiert Indonesien/Kambodscha-Region)"
    instrument: "Carbon-Credits (60% Intact-Ecosystem-Reduktion/Insetting, 40% Restaurations-Removals) verkauft an ESG-Investoren/Corporate-Buyer"
    flow: "Bond-/Equity-/Mezzanine-Rückzahlung primär aus Carbon-Credit-Verkauf; Community-Benefit-Sharing (min. 20% Pre-Tax-Profit) als Nebenbedingung"
    payer_obligation: "ESG-/Impact-Investoren (Bond/Equity/Mezzanine) + freiwillige Carbon-Credit-Käufer"
    quadrant: revenue_case
    anchor: voluntary
    capital: blended
    mismatch: "watch — reitet klar auf Carbon; Biodiversität (200+ Arten-Schutz-Claim) ist Marketing-/Impact-Layer"
    confidence: low
    status: needs_review
    scope: core
    market_role: fund
    nature_thesis: carbon_removal
    enabler_ref: "VCM"
    sources:
      - "climatefinancelab.org/ideas/structured-finance-for-nature/ (Lab-Profil, detailliert)"
      - "Rippleworks-Interview mit CEO Jeffrey Chatellier (forestcarbon.com/about) — Sponsor real, Track Record"
      - "MOU Forest Carbon x PT Pupuk Indonesia (staatliches Unternehmen), 2025-12-09, Carbon Digital Conference — unabhängiges Recency-Signal für Sponsor"
    updated: 2026-07-03
    note: "Sponsor (Forest Carbon) eindeutig aktiv (staatlicher MOU-Partner Dez 2025). Aber SFN als spezifisches Vehikel zeigt keine frische (12-Monats-)Meldung zu Close/Launch — nur die ursprüngliche 2024-Instrument-Analyse. needs_review bis unabhängige Bestätigung eines tatsächlichen Fundraising-Fortschritts."

  - id: F-107
    name: Restoration Insurance Service Company (RISCO)
    type: "Social-Enterprise-SPV (Blended Finance: Grants/Equity/Loans kurzfristig, Results-based Finance/PES langfristig)"
    size: "Pilot: 3.400 ha Conservation + 600 ha Restauration (Philippinen); ~$10M Umsatz-Ziel über 10 Jahre am Pilot; Vollskalierung (5 Länder) ~$200M/16 MtCO2e"
    geo: "Philippinen (Pilot); Replikationskandidaten Mexiko, Malaysia, Indonesien, Brasilien"
    instrument: "Jahresgebühr von Versicherern für modellierten Sturmflut-Risikoreduktions-Wert von Mangroven + Blue-Carbon-Credits (Verra Wetlands Restoration and Conservation Methodology)"
    flow: "Versicherungsgebühr (Risikoreduktion) + Carbon-Credit-Verkauf"
    payer_obligation: "Versicherungsunternehmen/-verbände (Risikogebühr) + Carbon-Credit-Käufer"
    quadrant: revenue_case
    anchor: contract
    capital: blended
    mismatch: "watch — Mangroven-Biodiversität ist die Intervention, bepreist wird aber Versicherungsrisikowert + Carbon, keine Bio-Credit"
    confidence: medium
    status: needs_review
    scope: core
    market_role: fund
    nature_thesis: mixed
    enabler_ref: "VCM"
    sources:
      - "climatefinancelab.org/ideas/restoration-insurance-service-company-risco/ (Lab-Profil)"
      - "Conservation International (Sponsor, 1.600+ Mitarbeitende, CEO-Wechsel Aug 2025→Feb 2026, normale Nachfolge, kein Distress-Signal)"
      - "Swiss Re Foundation, NATURANCE (EU Horizon), ORRAA — unabhängige Projektseiten, durchgängig 'aims to'/'planned pilot'-Sprache seit Jahren"
    updated: 2026-07-03
    note: "Sponsor (CI) zweifelsfrei aktiv. Vehikel selbst zeigt seit >5 Jahren öffentlicher Beschreibung keinen dokumentierten Fortschritt (kein First Close, kein unterschriebener Versicherungsvertrag, keine Credit-Emission) — needs_review, eher stagnierend als tot."

  - id: F-108
    name: Rebalance Earth (RE Darwin Fund)
    type: "Natural-capital fund (nature-as-a-service, UK catchments)"
    size: "£150M Ziel (RE Darwin); Seed-Kapital + erstes Investment Great Yellow (März 2026); kein First Close belegt"
    geo: "United Kingdom (Fluss-Catchments)"
    instrument: "Fondsinvestments in Catchment-Restaurierung; Rückflüsse über Nature-as-a-Service-Verträge mit Beneficiaries (Water Utilities, Corporates)"
    flow: "Service-Fees für Wasser-/Resilienz-Outcomes; Biodiversität als Co-Benefit"
    payer_obligation: "Beneficiaries (Water Utilities, Corporates) via Verträge; Pensionsfonds als Ziel-LPs"
    quadrant: revenue_case
    anchor: contract
    capital: institutional
    mismatch: "watch — bezahlt wird Wasser-/Resilienz-Outcome, Biodiversität fährt als Co-Benefit mit; Payer-Verträge pro Catchment noch dünn belegt"
    confidence: medium
    status: verified
    scope: core
    market_role: fund
    nature_thesis: mixed
    enabler_ref: "none"
    sources:
      - "rebalance.earth (abgerufen 2026-07-08)"
      - "Impact Investor: RE(Darwin), £150M Ziel, Pensionsfonds als Zielinvestoren, Launch-Plan Anfang 2025"
      - "Water Magazine 2026-03-05: Rebalance Earth investiert in Great Yellow (£1 Mrd. UK-Catchment-Ambition/3 J.)"
    updated: 2026-07-08
    note: "Raising, First Close nicht bestätigt. 2026-07-08 in Notion Field Guide als Stage: Raising aufgenommen. Abgrenzung: kein Arranger (eigenes Vehikel im Markt) — anders als Conservation Capital, das als Pipeline-Builder im Field-Guide-Caveat steht, nicht in der Tabelle."

  - id: F-109
    name: Tasmania Natural Asset Trust (TNAT)
    type: "Afforestation & natural-capital platform"
    size: "$142M (Aviva Investors + Clean Energy Finance Corporation + Gresham House)"
    geo: "Tasmania, Australia"
    instrument: "Umwandlung marginalen Agrarlands in Plantation-Forestry + Wetland-Restoration; Rückflüsse über Australian Carbon Credit Units (ACCUs) + Timber"
    flow: "ACCU-Verkäufe + Timber-Yield; Wetland-Restoration + lokale Jobs als Co-Benefit"
    payer_obligation: "Carbon-Käufer (ACCU-Markt); kein naturgebundener Direkt-Payer für Biodiversität"
    quadrant: revenue_case
    anchor: contract
    capital: blended
    mismatch: "watch — CEFC-Beteiligung = concessional/blended (public-backed De-Risking); bezahlt wird Carbon+Timber, Wetland/Biodiversität fährt als Co-Benefit mit"
    confidence: medium
    status: verified
    scope: core
    market_role: fund
    nature_thesis: timber_agri_yield
    enabler_ref: "ACCU (Australian carbon compliance/voluntary)"
    sources:
      - "Mark Versey (CEO Aviva Investors) LinkedIn 2026-07 (Ankündigung TNAT, $142M, Partner CEFC + Gresham House)"
      - "bit.ly/3Tn4YLu (Aviva Investors Pressemitteilung, verlinkt im Post)"
    updated: 2026-07-10
    note: "Intake Inbox 015_Markets/july 2026-07-10. WICHTIG: distinkt vom bestehenden Aviva Investors Carbon Removal Fund (Okt 2024) — separates Vehikel, Australien-Fokus, CEFC-Anker. Profil-Cluster mit F-61 MEAG / Timberland-Plattformen. Blended via CEFC = Beispiel für public-concessional Crowding-in (A8/B11)."

  - id: F-110
    name: Ecobank Nature Bond
    type: "Commercial-bank Nature Bond (ICMA-designated)"
    size: "$450M Emission (überzeichnet)"
    geo: "Afrika (Sub-Sahara)"
    instrument: "Use-of-Proceeds-Bond für nature-positive Aktivitäten: Farmer/Sustainable Agriculture + Wasser-Infrastruktur"
    flow: "Bond-Coupons; Naturoutcome via Use-of-Proceeds-Framework, kein Direkt-Payer im Produkt"
    payer_obligation: "Ecobank (Emittent); Naturbindung über ICMA-Framework/Transparenz"
    quadrant: unclear
    anchor: voluntary
    capital: institutional
    mismatch: "watch — erste ICMA-designated Nature Bond einer Commercial Bank, aber Use-of-Proceeds-Label (analog F-01 GS Biodiversity Bond); kein naturgebundener Payer im Instrument. Signal: mainstreamt Nature-Label in afrikanische Bankbilanz"
    confidence: medium
    status: verified
    scope: core
    market_role: instrument
    nature_thesis: label_screen
    enabler_ref: "standard (ICMA)"
    sources:
      - "Shaurya Gupta, CFA — LinkedIn 2026-07 (Ecobank world-first ICMA-designated commercial-bank Nature Bond, $450M, Afrika <3% globaler Nature-Finance bei ~¼ Biodiversität; Credits: IT News Africa)"
    updated: 2026-08-14
    note: "Intake Inbox 015_Markets/july 2026-07-10. Geo-Signifikanz: adressiert das Afrika-Underfunding (Gaining Ground A8.47 — LatAm >$15B, Afrika/Asien unterfinanziert). Instrument-Typ analog F-01-Cluster (Label-Bonds). Überzeichnung als Demand-Signal für nature-linked Fixed Income. ENRICHMENT 2026-08-14 (Intake 2026-07-31-Scan, Item A — Sarah Conway, 'What Does a Nature Bond Actually Finance?', Risk & Resilience Ledger 2026-07-20; nachträglich freigegeben): **Strukturdetails, die das Demand-Signal relativieren.** 10,25-jährige Tier-2-Note, kündbar nach 5,25 Jahren; Orderbuch über **$1,36 Mrd.** gegen ein Zielvolumen von $350 Mio.; Spread um **50 Basispunkte** eingeengt; Allokation **55% UK/Europa, 38% Afrika** über 24 Länder; **3-Jahres-Lookback** für anrechenbare Kredite; **90%-Pure-Play-Schwelle** für die Qualifikation eines Kreditnehmers. Entscheidend: Investoren halten **nachrangige Ecobank-Schuld**; die Rückzahlung hängt an der Kreditwürdigkeit der Bank, nicht an naturbezogenen Zahlungsströmen. Die Emission diente wesentlich einem **Liability-Management** (Ablösung von 2021er-Tier-2-Notes) plus einer Zusage, einen dem Nettoerlös **äquivalenten Betrag** anrechenbaren Krediten zuzuordnen. Damit ist die Überzeichnung ein Signal für Appetit auf **Bank-Kreditrisiko mit Label**, nicht für Appetit auf Naturrisiko — eine wichtige Korrektur der ursprünglichen Lesart in diesem Eintrag. Cross-ref B7.51 (der daraus abgeleitete Claim), Concepts/conway-method-follow-trace-test.md (Lektion 4 und 5)."

  - id: F-111
    name: IDB Invest Swiss-Franc Blue Bond
    type: "Supranational Blue Bond (CHF)"
    size: "CHF 100M; Coupon 1,0575% p.a.; Fälligkeit Juni 2036"
    geo: "Latin America & Caribbean (Use of Proceeds); Emission Schweiz"
    instrument: "Erster CHF-Bond einer Supranational-Institution in der Schweiz; Erlöse für Water Management + Marine Ecosystem Conservation"
    flow: "Bond-Coupons; Naturoutcome via Blue-Bond-Framework (Wasser/Marine)"
    payer_obligation: "IDB Invest (Emittent, Aa1/AA+/AAA); Naturbindung über Use-of-Proceeds"
    quadrant: unclear
    anchor: voluntary
    capital: institutional
    mismatch: "watch — investment-grade Supranational öffnet neuen Investor-Base (CH: Treasury 43% / AM 38% / Insurer 15%), aber Blue-Bond = Use-of-Proceeds-Label ohne Direkt-Payer für Marine-Outcome"
    confidence: high
    status: verified
    scope: core
    market_role: instrument
    nature_thesis: label_screen
    enabler_ref: "standard (ICMA Blue Bond)"
    sources:
      - "idbinvest.org/en/news-media/idb-invest-launches-inaugural-swiss-franc-bond (via Nature Premium #7, 2026-07-10; lead BNP Paribas)"
    updated: 2026-07-10
    note: "Intake Inbox 015_Markets/july 2026-07-10. Kern-Signal: familiar structures + trusted issuer + investment-grade rating = wie Mainstream-Kapital eine neue Asset-Klasse betritt (stützt A8-Institutional-Access-These). Distinkt vom bestehenden IDB Invest RCF-Eintrag. Öffnet Swiss capital market für nature-linked Fixed Income."

  - id: F-112
    name: Mere Plantations — Sustainable Teak Forestry Fund I
    type: "Reforestation/timber-carbon fund (Article 9 SFDR; LSE Private Markets platform)"
    size: "£85M (GOV.UK/FCDO 2026-06-03; erster Article-9-'dark green'-Fonds auf LSEs neuer Private-Markets-Plattform, Launch-Client); ~$115M in Carbon Pulse berichtet (Währung/Rundung)"
    geo: "Ghana (Reforestation/Teak-Plantagen)"
    instrument: "Reforestation + Timber-Income + Carbon-Credits; Ghana Forestry Commission als Backer; Biochar-Tech; laut Firma erste W&I-Insurance; LSE-Private-Markets-Listing"
    flow: "Timber-Verkauf + Carbon; return-first; high-integrity Reforestation/Carbon in Ghana"
    payer_obligation: "Timber-/Carbon-Käufer; kein Biodiversitäts-Direkt-Payer; staatlicher Backer (Ghana Forestry Commission)"
    quadrant: revenue_case
    anchor: contract
    capital: institutional
    mismatch: "watch — projizierte ~14,7% p.a. sind Firmenangabe und obere Grenze; Simone Awramenko (LinkedIn, Oxford 'Demystifying Biodiversity Finance') flaggt: reale Timber/NatCap-Returns meist single-digit, ~14,7% eher Nature-Tech/MRV-Territorium als stehender Wald"
    confidence: medium
    status: verified
    scope: core
    market_role: fund
    nature_thesis: timber_agri_yield
    enabler_ref: "none"
    sources:
      - "GOV.UK / FCDO 2026-06-03 'UK–Ghana Growth Partnership': Mere £85M Reforestation-Fonds, erster Article-9 'dark green' auf LSE Private Markets (Launch-Client), Backed by Ghana Forestry Commission, Biochar"
      - "MERE PLANTATIONS LIMITED — LinkedIn 2026-07 (Fund-I-Launch, LSEG DMI/Private-Funds-Plattform, Quayside Fund Management, Treble Peak)"
      - "Carbon Pulse 2026-07 (carbon-pulse.com/521571, via Nature Premium #6): ~$115M-Fund, LSE-Listing-Plan, ~14,7% projiziert"
      - "Simone Awramenko LinkedIn 2026-07 (Return-Gap-Caveat)"
    updated: 2026-07-11
    note: "Upgrade 2026-07-11 (René-Research): needs_review→verified. GOV.UK/FCDO (Primärquelle Staat) bestätigt Existenz + Struktur — £85M, erster Article-9 'dark green' auf LSE Private Markets, Ghana-Forestry-Commission-Backer. Größe: £85M (GOV.UK) vs ~$115M (Carbon Pulse) — Währung/Rundung, nicht widersprüchlich. Return ~14,7% bleibt Firmenangabe/contested (daher confidence medium, nicht high). Stage: Raising (Launch/Listing angekündigt, kein Close belegt). Beleg für Simone-Layer-Matching. Cluster F-61/F-109."

  - id: F-113
    name: QBE Buyers Club — Boothby Wildland
    type: "Corporate co-investment / collective rewilding scheme"
    size: "617 ha (Boothby Wildland, Lincolnshire); ~25.000 verifizierte Credits über 100 J. (UK Woodland Carbon Code); 50-Jahre-Commitment"
    geo: "United Kingdom (Lincolnshire)"
    instrument: "Pool aus QBE Insurance + Kanzleien/Claims-Firmen (Clyde & Co, DWF, Keoghs, Sedgwick, FMG), die gemeinsam ein benanntes Stück Land 50 J. finanzieren; Site von Nattergal (erstes Defra-Landscape-Recovery-Projekt, Biber wieder angesiedelt)"
    flow: "Carbon-Credits (WCC) + Reputations-/Supply-Chain-Narrativ; visitable named land"
    payer_obligation: "Corporates via 50-Jahre-Co-Investment-Vertrag (privatrechtlich); Broker Nature Broking / Luke Baldwin"
    quadrant: revenue_case
    anchor: contract
    capital: corporate
    mismatch: "no — Private-Contract-Anker in Reinform: Corporates binden sich vertraglich langfristig an ein benanntes, besuchbares Projekt (nicht anonyme Spot-Credits). Genau der HK-7-Pfad / Corporate-as-Payer der Hank-Arc"
    confidence: high
    status: verified
    scope: core
    market_role: instrument
    nature_thesis: mixed
    enabler_ref: "UK Woodland Carbon Code + Defra Landscape Recovery"
    sources:
      - "insurancebusinessmag.com/uk/news/catastrophe/qbe-claims-supply-chain-launch-uk-insurance-sectors-first-collective-rewilding-scheme-580859 (via Nature Premium #7, 2026-07-10)"
    updated: 2026-07-10
    note: "Intake Inbox 015_Markets/july 2026-07-10. STRATEGISCH: sauberstes reales Exemplar für die 'Build'-Sleeve / Corporate-as-Payer-Rolle der Hank-Investor-Matrix (2026-07-03 Hank-Arc). Corporate-Pooling entlang Supply-Chain um ein benanntes Projekt = fundamental anders als arm's-length Spot-Credits. Modell-Vorlage Canandé-Eigenverantwortung. Zitat Baldwin: 'They can visit it, see it change, and show their stakeholders something real.'"

  - id: F-114
    name: ProFloresta+ Amazon Restoration Auction (Petrobras/BNDES)
    type: "Public offtake + concessional-debt auction (price benchmark)"
    size: "5 Mio. Amazon-Restoration-Credits; Zuschlagspreise $55,33 (Systemica) / $55,76 (brCarbon) / $73,82 (re.green)"
    geo: "Brasilien (Amazonas)"
    instrument: "Petrobras stellt langfristige garantierte Abnahmeverträge; BNDES Finanzierung ~1% p.a., bis 25 J. Laufzeit, 5 J. Grace"
    flow: "Restoration-Carbon-Credits; Public-Offtake de-riskt Revenue, concessional Debt de-riskt Kapital"
    payer_obligation: "Staatsunternehmen Petrobras (Offtake) + Entwicklungsbank BNDES (Finanzierung) — hergestellter Payer"
    quadrant: revenue_case
    anchor: sovereign
    capital: public
    mismatch: "no — Public-Offtake + Konzessionskredit = Souverän stellt Payer und Kapital; transparente Preisbildung als Markt-Benchmark. $55–74/t deutlich über typischem VCM-Niveau (was ein ernsthafter Käufer für Qualität zahlt)"
    confidence: high
    status: verified
    scope: core
    market_role: instrument
    nature_thesis: carbon_removal
    enabler_ref: "sovereign (Petrobras offtake + BNDES finance)"
    sources:
      - "carbonherald.com/petrobras-bndes-pick-three-firms-to-supply-5m-amazon-carbon-credits (via Nature Premium #6, 2026-07-03)"
    updated: 2026-07-10
    note: "Intake Inbox 015_Markets/july 2026-07-10. Preis-Benchmark LatAm-Restoration ($55–74/t) — Datenpunkt für A3/A5 (Preis/Integrity). Struktur = Public-Offtake + concessional Debt + transparente Auktion; sovereign-Anker. Relevant für Canandé (LatAm-Restoration-Preisreferenz + De-Risking-Template via öffentlicher Offtake)."

  - id: F-115
    name: Forest Resilience Bond (FRB) — Blue Forest
    type: "Conservation-finance model / outcomes-based restoration bond (wildfire & watershed)"
    size: "Yuba I FRB (2018, Tahoe NF, ~$4M, erste Emission); Yuba II Pilot (~$25M, 2021); mehrere FRBs seit (Rogue Valley, Upper Mokelumne, Chelan County WA); Portfolio-Skalierung via FRB Catalyst Facility"
    geo: "USA (Kalifornien / Pacific Northwest — Tahoe, Rogue Valley, Eldorado, Chelan County WA)"
    instrument: "Private Upfront-Kapital (Foundations, institutionelle AM) finanziert Wald-/Watershed-Restauration; Nutznießer (Wasser-/Stromversorger, Landwirte) zahlen den ökonomischen Benefit über Mehrjahres-Verträge zurück; Investoren erhalten 'a small return'"
    flow: "Verkauft wird der Resilienz-/Wasser-/Avoided-Wildfire-Benefit an Beneficiaries; Biodiversität/Habitat als Co-Benefit"
    payer_obligation: "Beneficiaries via Verträge (Metropolitan Water District, Versorger, Landwirte) + öffentlicher Cost-Share (USDA Forest Service); Investoren-Rückzahlung aus Beneficiary-Zahlungen"
    quadrant: revenue_case
    anchor: contract
    capital: blended
    mismatch: "no — reines Beneficiary-pays-Modell: bezahlt wird die Ökosystem-Dienstleistung (Wildfire-/Wasser-Resilienz), von denen, die sie brauchen. Contract-Anker über Beneficiary-Agreements. Biodiversität als Co-Benefit, nicht das bezahlte Ding"
    confidence: high
    status: verified
    scope: core
    market_role: instrument
    nature_thesis: mixed
    enabler_ref: "contract (beneficiary agreements) + USFS cost-share"
    sources:
      - "blueforest.org/finance/forest-resilience-bond (abgerufen 2026-07-11; entwickelt mit WRI, USDA Forest Service, National Forest Foundation)"
      - "Blue Forest PR 2024-09-13: Metropolitan Water District investiert in Sierra-Watershed-FRBs"
      - "Green Finance Institute — Ecosystem Restoration Solutions Database (features FRB, Okt 2024)"
      - "Intake 015_Markets/july 'Forest Resilience Bond (FRB).md' (blueforest.org clipping)"
    updated: 2026-07-12
    note: "Nachtrag 2026-07-11 (René-Anfrage, July-Scan hatte FRB nur als Referenz-Instrument vermerkt, nicht angelegt). ARCHETYP des Beneficiary-pays-Anchors — direkt on-thesis für Hank ('who pays' = die Nutznießer der Resilienz). Enges Profil-Analog zu F-108 Rebalance Earth (nature-as-a-service, Catchments, Utility-Beneficiaries). Blue Forest Asset Management (BFAM, F-117) + FRB Catalyst Facility (F-116) als fund-artige Ausbaustufen. Cross-ref A7 (Nature-as-Infrastructure / beneficiary-pays), B11 (public-private-Restoration). CARBON-VERIFIZIERUNG 2026-07-12 (René-Anfrage, Nature Resilience Fund UK / Thompson-Projekt): FRB monetarisiert Carbon BEWUSST NICHT. Investoren bevorzugten fixe Rückzahlungen auf Basis des ökonomischen Nutzens STATT Carbon-Credit-abhängiger Returns (Volatilität schlecht underwritbar für Fixed-Return-Investoren). Carbon-Speicherung = gelisteter Co-Benefit, kein Revenue-Stream. Tatsächliche Revenue: fixe Beneficiary-Zahlungen + Federal/State-Reimbursement-Milestones + verkaufbares Timber (USFS Master Stewardship Agreement mit NFF). 'Stacked monetization' beim FRB = mehrere Beneficiaries derselben avoided-cost-Logik, NICHT Credit-Märkte. Relevanz: schärfste Munition gegen Thompson-Modell, das Carbon+BNG (Schicht 2) an den Fonds sweept — der erprobte Archetyp hat genau diese Schicht verworfen. Quellen: blueforest.org/finance/forest-resilience-bond, GFI Hive Case Study, EPA FRB Structural Design Report 2021, Calvert Impact Success Story. ZUSATZBEFUND (GFI Hive Detail, updated Okt 2024): FRB plante ursprünglich pay-for-performance (Zahlung an Umwelt-Outcomes wie Bodenqualität/Wasser-Runoff gekoppelt), VERWARF es aber 'due to the complexities of tying environmental outcomes to payment agreements' — zugunsten fixer Rückzahlungen auf Basis des ökonomischen Nutzens. 'The FRB is not a financial bond, but a fixed repayment lending structure.' = direkteste empirische Evidenz für die Thompson-Verify/Attribution-Challenge: der Archetyp hat outcome-basierte Verifizierung GETESTET und AUFGEGEBEN. Yuba-I-Investoren: $2M kommerziell (CSAA Insurance, 4%) + $2M konzessionär (Rockefeller/Moore, 1%), pari passu; Beneficiaries: Yuba Water Agency (fee-for-service), Forest Service (in-kind + Timber), CalFire ($2,6M Grant), Sierra Nevada Conservancy (≤$0,25M)."

  - id: F-116
    name: FRB Catalyst Facility — Blue Forest
    type: "Pooled investment vehicle (finanziert ein Portfolio von FRBs)"
    size: "≥ $50M erwartete Forest-Restoration-Finanzierung (OR/CA/WA + Western US); Blue Forest raised ~$12M (2023) für Wildfire-Resilienz-Finanzierung"
    geo: "USA (Oregon, Kalifornien, Washington, Western US)"
    instrument: "Gepooltes Vehikel, das statt eines einzelnen FRB ein Portfolio vieler FRB-Pilotprojekte finanziert; liefert den Investoren eine Rendite"
    flow: "Beneficiary-Rückzahlungen über ein Portfolio von FRBs; Return an Investoren; Biodiversität/Habitat als Co-Benefit"
    payer_obligation: "Beneficiaries (Wasser-/Stromversorger, Landwirte) via FRB-Verträge + öffentlicher Cost-Share (USFS); portfolioweit"
    quadrant: revenue_case
    anchor: contract
    capital: blended
    mismatch: "no — Fund-Ausbaustufe des FRB-Beneficiary-pays-Modells (F-115). Skaliert denselben Contract-Anker über ein Portfolio; behebt das Ein-Projekt-nach-dem-anderen-Tempo"
    confidence: high
    status: verified
    scope: core
    market_role: fund
    nature_thesis: mixed
    enabler_ref: "contract (beneficiary agreements) + USFS cost-share"
    sources:
      - "blueforest.org/finance/forest-resilience-bond/catalyst-facility (abgerufen 2026-07-11): 'pooled investment vehicle … at least $50 million'"
      - "SacramentoInno (Bizjournals) 2023-06-13: Blue Forest raises $12M für Wildfire-Resilienz; E&E News 2023-06-05"
      - "Blue Forest PR 2024-02-15: neuer FRB Upper Mokelumne River Watershed (PRNewswire)"
    updated: 2026-07-11
    note: "Nachtrag 2026-07-11 (René-Anfrage). Fund-Level-Wrapper von F-115 (FRB-Instrument). Projekte: Upper Mokelumne I (Eldorado NF), Rogue Valley I (completed), Upper Wenatchee I (Okanogan-Wenatchee NF). Hank-Fit hoch: skaliert den Beneficiary-pays-Anker. Cross-ref F-115, F-108, A7, B11."

  - id: F-117
    name: Blue Forest Asset Management (BFAM)
    type: "Asset Manager (Forestry-Value-Chain + Wildfire-Risk-Reduction); beherbergt California Wildfire Innovation Fund (CWIF)"
    size: "AM-Subsidiary (Blue Forest Asset Management, LLC); managt CWIF (F-120, $50M capitalized); Gesamt-AUM nicht separat ausgewiesen"
    geo: "USA (Kalifornien / Western US)"
    instrument: "Investiert entlang der gesamten Forstwirtschafts-Wertschöpfungskette (harvesting, hauling, processing, utilization) + Wildfire-Tech (z.B. FYREBX, BurnBot), um System-Kapazität für Restoration + Wildfire-Risk-Reduction aufzubauen"
    flow: "Returns aus Value-Chain-/Wildfire-Tech-Beteiligungen; Wildfire-Risk-Reduction + Workforce-Development"
    payer_obligation: "Commodity-/Timber-Käufer + Value-Chain-Umsatz + Portfolio-Company-Kunden; Investoren erwarten Rendite"
    quadrant: revenue_case
    anchor: contract
    capital: institutional
    mismatch: "watch — Value-Chain-/Wildfire-Tech-Investing (system-capacity-building), Biodiversität = Co-Benefit; nicht direkter Nature-Payer wie das FRB-Instrument. Enabling-AM-Layer hinter dem Beneficiary-pays-Modell"
    confidence: medium
    status: verified
    scope: core
    market_role: fund
    nature_thesis: timber_agri_yield
    enabler_ref: "none"
    sources:
      - "blueforest.org/finance/blue-forest-asset-management (abgerufen 2026-07-11): 'invest in every part of the forestry value chain … beyond FRB projects'; Luke Carpenter, Director of Investments"
      - "blueforest.org … /california-wildfire-innovation-fund (BFAM = Manager von CWIF; Investment FYREBX 2026-05, BurnBot Series A)"
    updated: 2026-07-11
    note: "Upgrade 2026-07-11 (René-Research): needs_review→verified. BFAM = registrierte AM-Subsidiary (Blue Forest Asset Management, LLC) von Blue Forest, managt CWIF (F-120, $50M closed). confidence medium: Entity + erster Fund belegt, Gesamt-AUM nicht separat offengelegt. Hank-Fit schwächer als F-115/F-116 (Supply-/Value-Chain-Layer), aber die enabling AM-Schicht. Cross-ref F-115, F-116, F-120."

  - id: F-118
    name: RE.bound Resilience Bond (Program)
    type: "Konzeptionelles Framework — Resilience Bond (Cat-Bond-Variante + Project-Finance-Hybrid). NIE EMITTIERT."
    size: "keine Emission — Framework/Blueprint; RE.bound-Reports (2015–2017) enthalten nur illustrative Beispiele, keine realen Transaktionen"
    geo: "USA (konzeptionell; global anwendbar auf Resilienz-Infrastruktur)"
    instrument: "Resilience Bond: koppelt bestehende Catastrophe Bonds an Project Finance für Resilienz-Infrastruktur (Flutbarrieren, Green Infrastructure). Reduziertes Expected Loss durch das Projekt erzeugt einen 'resilience rebate' aus gesenkten Coupon-Zahlungen, der das Resilienz-Projekt (mit-)finanziert"
    flow: "Sponsor/Versicherer zahlt Cat-Bond-Prämie; Resilienz-Projekt senkt Expected Loss → Rebate → finanziert Projekt. Monetarisiert vermiedene Katastrophenschäden"
    payer_obligation: "Insurance Sponsor (öffentlicher Sektor / Versicherer) via Prämie — freiwillig, vertraglich. Kein Payer fand sich → nie emittiert"
    quadrant: protect
    anchor: contract
    capital: institutional
    mismatch: "yes — Kernlektion: der Nexus zwischen Naturprojekt/Green-Infra und robuster Expected-Loss-Reduktion ließ sich in Cat-Modellen nicht sauber genug abbilden; plus definitorische Ambiguität → seit ~10 J. kein einziger emittierter Resilience Bond. Avoided-loss-Attribution als struktureller Blocker"
    confidence: high
    status: verified
    scope: adjacent
    market_role: instrument
    nature_thesis: mixed
    enabler_ref: "none"
    sources:
      - "RefocusPartners RE.bound Program Report 'A Guide for Public-Sector Resilience Bond Sponsorship' (Sept 2017)"
      - "RMS Newsroom 2015-12-09: 'The RE.bound Program Develops New Resilience Bond'"
      - "Artemis.bm: 'Resilience (catastrophe) bond framework developed by RE:bound'"
      - "Insurance Insider ILS / Trading Risk: 'Resilience bonds: A concept too ambitious or ahead of its time?' (bestätigt: nie emittiert, Modellierungsschwierigkeit)"
    updated: 2026-07-12
    note: "Nachtrag 2026-07-12 (René-Anfrage, Kontext Projekt Nature Resilience Fund UK / Thompson). Strukturell NÄCHSTER Verwandter zu Thompsons Insurance-Logik: avoided catastrophe loss → Versicherer/Sponsor zahlt. Unterschied: RE.bound versucht es über den Markt (Cat-Bond/ILS), Thompson über staatlichen Zwang. Entwickelt 2015 von re:focus mit Goldman Sachs, RMS, Swiss Re, Rockefeller-Support. CAUTIONARY PRECEDENT: seit ~10 J. Blueprint-Stadium, nie emittiert — weil die Cat-Modelle den Expected-Loss-Reduktions-Nexus zu Natural Capital nicht robust abbilden. = empirischer Beleg für Renés Attribution/Verify-Challenge (nicht das Modell blockiert, die Messschicht blockiert). Hank-Fit hoch (avoided-loss/'who pays' = beneficiary-pays-Kern), aber als Negativ-Fall. scope: adjacent, weil resilient-infrastructure-breit (Nature nur eine Anwendung) UND nie realisiert. Cross-ref F-115 (FRB), F-108 (Rebalance Earth), A7 (Nature-as-Infrastructure), Projekt Nature Resilience Fund UK."

  - id: F-119
    name: DC Water Environmental Impact Bond (EIB)
    type: "Environmental Impact Bond — Pay-for-Success / outcome-based municipal bond; Green Stormwater Infrastructure"
    size: "$25M (September 2016; erster EIB weltweit)"
    geo: "USA (Washington DC)"
    instrument: "Tax-exempt Municipal Bond, Private Placement; 3,43% Coupon aus DC-Water-Betriebsumsatz bis Mandatory Tender; gestaffelte Outcome-Payment abhängig von gemessener Stormwater-Runoff-Reduktion (Rock Creek Project A, ~20 acres Green Infrastructure — permeable pavement, green roofs, retention)"
    flow: "DC Water zahlt Coupon aus Ratepayer-Umsatz; contingent Outcome-Payment ($3,3M) je nach gemessener Runoff-Reduktion — Shared-Risk/Reward-Struktur (bei sehr hoher Performance zahlt DC Water an Investoren, bei sehr niedriger zahlen Investoren an DC Water)"
    payer_obligation: "DC Water (Ratepayers, regulierter Versorger); Investoren Goldman Sachs Urban Investment Group + Calvert Impact Capital"
    quadrant: revenue_case
    anchor: contract
    capital: institutional
    mismatch: "watch — Payer sind Utility-Ratepayers (bestehender Umsatz), das Outcome-Payment ist eine symbolische Risk-Share-Schicht ($3,3M auf $25M), nicht die Kernfinanzierung. Green Infrastructure = NbS-adjacent, nicht Nature-Produkt im engeren Sinn. Präzedenzwert: erste verifizierungs-gekoppelte Zahlung (Pay-for-Success) im Environmental-Bond-Kontext"
    confidence: high
    status: verified
    scope: adjacent
    market_role: instrument
    nature_thesis: mixed
    enabler_ref: "none"
    sources:
      - "EPA Water Finance Center: 'DC Water's Environmental Impact Bond: A First of its Kind' (2017)"
      - "DC Water EIB Fact Sheet (Ergebnis: erfolgreich)"
      - "Green Finance Institute Hive — DC Water Environmental Impact Bond Case Study"
      - "Conservation Finance Network: 'A Pioneering Environmental Impact Bond for DC Water' (2021, Update)"
    updated: 2026-07-12
    note: "Nachtrag 2026-07-12 (René-Anfrage, Kontext Projekt Nature Resilience Fund UK / Thompson). Archetyp des Environmental Impact Bond / Pay-for-Success — der FRB (F-115) ist als 'erster EIB seiner Art' im Forst-Kontext gelabelt, DC Water ist der Ur-EIB (2016). Hank-Fit: mittel-hoch (outcome-basierte Zahlung, avoided-cost-Logik: Green Infra reduziert Stormwater-Overflow). Lehrreich für Thompson-Verify-Frage: die Outcome-Payment-Schicht funktionierte NUR, weil sie klein/symbolisch war ($3,3M Risk-Share) — die eigentliche Finanzierung ruhte auf Ratepayer-Umsatz, nicht auf verifiziertem Avoided Cost. Bestätigt Muster: je größer die verifizierungs-abhängige Zahlung, desto schwerer haltbar. scope: adjacent (Green Stormwater Infra, NbS-adjacent). Cross-ref F-115, RE.bound F-118, Projekt Nature Resilience Fund UK."

  - id: F-120
    name: California Wildfire Innovation Fund (CWIF) — Blue Forest / BFAM
    type: "Closed-end fund (Delaware LP, 10J extendible); erster Fund unter BFAM"
    size: "$50M capitalized (Ziel $50–60M); Anker: CSAA Insurance Group $25M (Feb 2023) + California IBank $25M (Sep 2024, erster Climate Catalyst Revolving Loan Fund Commitment)"
    geo: "USA (Kalifornien)"
    instrument: "Flexible Finanzierung für Firmen/Entrepreneurs in Forest-Restoration + Wildfire-Mitigation; deployt über FRBs + Wildfire-Tech-Beteiligungen (FYREBX, BurnBot). Deployment $17,8M (Apr 2025) → $25,4M über 10 FRBs + CWIF (Apr 2026)"
    flow: "Returns aus Portfolio (Wildfire-Tech-Firmen + FRB-Beneficiary-Rückzahlungen); Wildfire-Risk-Reduction"
    payer_obligation: "Mixed — FRB-Beneficiaries (Versorger/Landwirte) + Kunden der Wildfire-Tech-Portfolio-Firmen; LPs (CSAA, California IBank) erwarten competitive returns"
    quadrant: revenue_case
    anchor: contract
    capital: blended
    mismatch: "watch — blended (Corporate-Insurer CSAA + Public California IBank als Anker-LPs); investiert in Restoration-/Wildfire-Ökonomie, Biodiversität = Co-Benefit. Return-generierend mit public/corporate De-Risking"
    confidence: high
    status: verified
    scope: core
    market_role: fund
    nature_thesis: mixed
    enabler_ref: "contract (FRB beneficiary agreements) + California IBank Climate Catalyst"
    sources:
      - "blueforest.org/finance/blue-forest-asset-management/california-wildfire-innovation-fund (abgerufen 2026-07-11): 'first investment fund under BFAM'; CSAA-Zitat Jeff Huebner; FYREBX/BurnBot"
      - "California IBank Staff Report + GO-Biz PR 2024-09-03: California IBank $25M (erster Climate Catalyst Revolving Loan Fund Commitment)"
      - "Businesswire 2023-02-22: CSAA Insurance Group $25M in CWIF; Blue Forest Strategic-Plan-Updates (Deployment $17,8M Apr'25 → $25,4M Apr'26)"
    updated: 2026-07-11
    note: "Nachtrag 2026-07-11 (René-Research). Der eigentliche investierbare Fund unter BFAM (F-117) — im FRB-Nachtrag als promotebar vermerkt, jetzt mit harten Fakten angelegt. 10J extendible closed-end Delaware LP, $50M capitalized. Blended-Anker: CSAA (Insurer/Corporate) + California IBank (Public/Climate-Catalyst). Hank-Fit: gut (blended, public/corporate De-Risking der Restoration-Economy). Cross-ref F-115/F-116 (FRB-Deployment-Kanal), F-117 (Manager)."

  - id: F-121
    name: WWF France — Nature Impact
    type: "NGO-backed PES fund (corporate mécénat; Obligation Réelle Environnementale-Verträge)"
    size: "€40M Ziel über 10 Jahre (min. 70% an Projektträger); Ziel ~15.000 ha, ~400.000 t CO2 über 30 J."
    geo: "Frankreich (Festland, Wälder mit hohem Biodiversitätswert)"
    instrument: "Mécénat-Beiträge (zuerst Unternehmen, später Collectivités/Spender) finanzieren Erhalt/Restauration/nachhaltige Bewirtschaftung; ORE-Landverträge sichern Dauerhaftigkeit"
    flow: "Ökosystemleistungen (Biodiversität + Carbon); kein handelbares Produkt, mécénat-finanziert"
    payer_obligation: "Contributeurs (Unternehmen via mécénat, dann Collectivités/Spender), von WWF ausgewählt; ORE als durabler Rechtsvertrag auf der Fläche"
    quadrant: protection
    anchor: contract
    capital: philanthropic
    mismatch: "no — Biodiversität selbst ist das Produkt; Payer ist manufactured (mécénat + ORE), kein Return"
    confidence: medium
    status: needs_review
    scope: core
    market_role: fund
    nature_thesis: bio_onground
    enabler_ref: "ORE (Obligation Réelle Environnementale, Loi Biodiversité 2016)"
    sources:
      - "wwf.fr/nature-impact ; wwf.fr/natureimpact (abgerufen 2026-07-16)"
      - "Option Finance: 'WWF lance le fonds Nature Impact'"
    updated: 2026-07-16
    note: "Intake 2026-07-16 (Scope-Kommentar-Bearbeitung; NGO-Fonds-Beispiel des Kommentators). In Notion Field Guide angelegt (F-121, needs_review). PES-Logik-Fonds; ORE als seltener durabler privatrechtlicher Naturvertrag = Anker. Antwort auf Scope-Kritik: NGO-backed vehicle = echtes Produkt (Funds-Tabelle), nicht Enabler. Cross-ref Concepts/field-guide-scope-and-placement, 2026-07-16_Analysis_Scope-Intake."

  - id: F-122
    name: The Landbanking Group — Nature Equity (landler.io)
    type: "Natural-capital accounting & asset-issuance platform (Nature Equity); proposed asset class"
    size: "Firma: $11M Seed (Okt 2023, BonVenture + André Hoffmann) + €4,75M (2025, ClimaNow/Kara Impact); >2M ha / >30 Kunden auf landler.io"
    geo: "München (HQ); global"
    instrument: "'Nature Equity' Uplift/Conservation Units referenziert auf einen Natural Capital Account (NCA); NAPA-Forward-Verträge; Buyer bucht als IAS-38-Intangible"
    flow: "Verkauf von Uplift/Conservation Units an Insetting-Käufer (Wertschöpfungsketten-Resilienz, Scope-3)"
    payer_obligation: "Insetting-Käufer (Agri-Food) via NAPA-Kontrakt + Wertschöpfungsketten-Eigeninteresse; Firma selbst VC-finanziert"
    quadrant: unclear
    anchor: contract
    capital: corporate
    mismatch: "yes — value-without-payer-Archetyp (wie F-93 IEG), aber aktiv: baut den Payer aus der Wertschöpfungskette (Insetting + IAS 38); 'Nature Equity'-Asset-Klasse noch nicht at scale deployed"
    confidence: medium
    status: needs_review
    scope: adjacent
    market_role: "enabler/operator (Plattform/Infrastruktur + proposed asset class)"
    nature_thesis: bio_onground
    enabler_ref: "eigener Standard-in-Entstehung (NCA/NAPA rulebook); IAS 38"
    sources:
      - "thelandbankinggroup.com/nature-equity ; landler.io (abgerufen 2026-07-16)"
      - "Fraser Finance ($11M Seed); Munich Startup (€10,4M); Carbon Herald (landler Launch)"
      - "Nature Equity Consultation Paper (Jan 2024, Martin & Sonja Stuchtey)"
    updated: 2026-07-16
    note: "KORREKTUR zu 2026-07-03 (war als 'faktisch keine aktive Belegschaft' ausgeschlossen): Web-Recherche 2026-07-16 zeigt aktiv/finanziert. Auf Renés Anweisung als aktiver Teilnehmer aufgenommen (F-122, needs_review). Aktives Gegenstück zu F-93 IEG (NAC) im value-without-payer-Archetyp — versucht den Payer via Insetting + Bilanzierung (IAS 38) von innen zu bauen (HK-5/HK-7). Hank-Foil. Cross-ref 2026-07-16_Analysis_Scope-Intake, Concepts/field-guide-scope-and-placement."

  - id: F-123
    name: Mekong Earth Regeneration Fund (MERF)
    type: "Blended-Finance Private-Equity-Klimafonds für Regenerative Agriculture (GCF-approbiert)"
    size: "USD 50M GCF-Equity-Anker + USD 150M Ziel-Co-Investment = USD 200M Gesamtvolumen (3:1-Leverage)"
    geo: "Lower Mekong (Vietnam, Laos)"
    instrument: "Private-Equity-Investments in 10-12 Climate-Agri-Unternehmen im Bereich Regenerative Agriculture; Deutsche Bank als GCF Accredited Entity, Mekong Capital als Fund Manager"
    flow: "Equity-Returns aus Portfolio-Unternehmen (Regenerative-Agriculture-Wertschöpfung); Co-Investment-Leverage auf GCF-Anker"
    payer_obligation: "Co-Investoren (institutionell, via 3:1-Leverage-Struktur); GCF als Anker-Equity trägt First-Loss-artige Konzessionsrolle"
    quadrant: revenue_case
    anchor: contract
    capital: blended
    mismatch: "watch — GCF-konzessionärer Anker + kommerzielles Co-Investment; Biodiversität als Co-Benefit von Regenerative-Agriculture, nicht das primäre Produkt"
    confidence: medium
    status: needs_review
    scope: core
    market_role: fund
    nature_thesis: mixed
    enabler_ref: "GCF Board Approval; Deutsche Bank Accredited-Entity-Status"
    sources:
      - "Lucas Zaehringer, LinkedIn (2026-07-16): GCF-Board-Approval, USD 50M/USD 200M-Struktur, Deutsche Bank/Mekong Capital"
    updated: 2026-07-17
    note: "Intake 2026-07-17-Scan (Item B1). Blended-Finance-Template mit sauberem 3:1-Leverage-Verhältnis — Vergleichsmaterial zu F-52 Ardian Averrhoa (DFI-Anker-Struktur) und F-65 Triodos NBSIP (Emerging-Markets-Leg). Nur Sekundärquelle (LinkedIn) — GCF-Primärdokumentation (Board-Dokument/Funding-Proposal) noch nicht ausgewertet, Promotion-Trigger: GCF.int-Primärquelle + Fund-Manager-Bestätigung Mekong Capital. Cross-ref B7 (Blended Finance), Hank-Arc Public/Contract-Crowding-in-Muster."

  - id: F-124
    name: CapMan Natural Capital — Dasos European Forest Fund IV
    type: "Closed-end Timberland-Fonds (institutionell), Teil der CapMan-Natural-Capital-Plattform (aus Dasos-Capital-Akquisition 2024)"
    size: "Fund IV First Close Dezember 2025 (Zielgröße nicht beziffert); Track-Record >10% net Ø über 8 Vorgänger-Fonds, >EUR 700M realisiert; Fund III (open-ended, 2021) ~EUR 400M GAV; ~225.000 ha AUM gesamt"
    geo: "Europa — Kernmärkte Finnland, Baltikum, Irland"
    instrument: "Direkter Ankauf/Bewirtschaftung von Forstflächen; Timber-Erträge + Ecosystem-Services als 'untapped upside'"
    flow: "Holzverkauf (Kern-Cashflow) + Carbon/Ecosystem-Services (aufkommend, nicht Kern-Revenue)"
    payer_obligation: "Institutionelle LPs erwarten kommerzielle Timberland-Rendite (>8% net Fund-IV-Ziel); kein regulatorischer/mandate-Payer"
    quadrant: revenue_case
    anchor: contract
    capital: institutional
    mismatch: "no — klassisches Timberland-Modell, Biodiversität/Ecosystem-Services explizit als Nebenprodukt/Upside gerahmt, nicht das Produkt"
    confidence: medium
    status: needs_review
    scope: core
    market_role: fund
    nature_thesis: timber_agri_yield
    enabler_ref: "SFDR (promoting sustainable, Art. 8-artig); EU-Taxonomy-aligned; FSC/PEFC-Zertifizierung; TNFD Early Adopter"
    sources:
      - "investESG / esg.guide — Interview Jyri Hietala (CapMan Natural Capital), 2026-07-13"
    updated: 2026-07-17
    note: "Intake 2026-07-17-Scan (Item B2). Vergleichsmaterial zu F-59 New Forests GLO und dem Timberland-$123B-Asset-Class-Datenpunkt aus Brandi 'Stop Counting' (A1.22-Enrichment). TNFD-Early-Adopter-Status + SFDR/Taxonomy-Alignment als (bislang seltenes) Beispiel für ESG-Compliance OHNE dass Biodiversität selbst das gehandelte Produkt wird — reines revenue_case/timber_agri_yield-Profil. Nur Interview-Quelle, keine Fund-Primärdokumentation (Prospekt/LPA) ausgewertet — Promotion-Trigger: CapMan-Primärquelle (Factsheet/Investor-Relations). Cross-ref A1.22 (Timberland als 'bankable' Asset-Class laut Brandi)."

  - id: F-125
    name: Artemeter
    type: "Carbon-Investment-Manager / Structuring & Origination Arm (DRW-Holdings-Tochter, gegründet 2024)"
    size: "$250M zusätzliches Commitment (2024) zu bestehender Project Funding Agreement mit Rubicon Carbon + Freepoint Commodities für Imperative; Gesamtvolumen der PFA dadurch bis $750M. Kein separates Gesamt-Fondsvolumen von Artemeter selbst beziffert — proprietäres Kapital der DRW Holdings (privat gehalten, gegr. 1992)."
    geo: global
    instrument: "Project Funding Agreements / strukturierte Investments in Carbon-Project-Developer-Portfolios (aktuell: Imperative, multi-jurisdiktional); zusätzlich Structuring/Origination/Advisory-Services"
    flow: "Carbon-Credit-Erlöse aus finanzierten Projekt-Portfolios (Compliance + VCM gemischt, laut DRW-Expertise in beiden Märkten)"
    payer_obligation: "Corporate/institutionelle Carbon-Käufer (VCM + Compliance-Märkte)"
    quadrant: revenue_case
    anchor: voluntary
    capital: corporate
    mismatch: "watch — proprietäres Trading-Haus-Kapital (DRW), kein klassisches LP-Fund-Vehikel; strukturell nächster Verwandter ist Rubicon Carbon (F-32, ebenfalls proprietäres institutionelles Kapital statt LP-Fund)"
    confidence: low
    status: needs_review
    scope: core
    market_role: fund
    nature_thesis: carbon_removal
    enabler_ref: "VCM + Compliance-Carbon-Märkte"
    sources:
      - "artemeter.com/about ; drw.com/artemeter (Sponsor-eigene Seiten)"
      - "Imperative Media Release: 'Artemeter invests in Imperative to Continue Scaling Multi-Jurisdictional Portfolio of High-Quality Carbon Projects' (imperativeinc.com)"
      - "CDR.fyi 'This Week in CDR' Week 45 2026 (unabhängige Dritt-Erwähnung)"
    updated: 2026-07-17
    note: "Intake 2026-07-17-Scan / Investor-Match-Day-Follow-up (Carbon Capital Lab Investorenliste, René-Freigabe). Websearch-Verifikation 2026-07-17: DRW-Tochter, reales $250M-Investment-Beispiel gefunden (Imperative/Rubicon Carbon/Freepoint-PFA), aber kein Gesamt-Fondsvolumen von Artemeter selbst — confidence low, Stub-Charakter ähnlich F-95 Arbor Day. Cross-ref F-32 Rubicon Carbon (gleiche Deal-Konstellation, Co-Investor). Promotion-Trigger: Artemeter-Primärquelle mit Gesamt-AUM/Fondsstruktur."

  - id: F-126
    name: "Terraset (Revolving Fund)"
    type: "Nonprofit CDR-Pre-Purchase-Vehikel (501(c)(3)), philanthropisch finanziert, revolvierende Fund-Struktur"
    size: "Revolving Fund: Anker-Grant Schmidt Family Foundation (Größe nicht öffentlich beziffert); Jahr-1-Ergebnisse veröffentlicht (Terraset Substack, 2026); weitere Spender: Grantham Foundation, Conscience Bay Research, Paul Graham, Tim Ferriss, Calvin French-Owen; Company-Matching via Google/PG&E/IBM/Rakuten"
    geo: "global (US-basierte Nonprofit)"
    instrument: "CO2-Removal-Pre-Purchases — Vorabkauf von CDR-Tonnen von Project-Developern aus revolvierendem Spendenkapital; jüngstes Beispiel: 5.000 t von 11 Organisationen"
    flow: "Rückflüsse/Lieferungen aus CDR-Pre-Purchases speisen den Fund für neue Investments (revolving)"
    payer_obligation: "Philanthropie/Donors als Anker; kein Corporate-Payer im klassischen Sinn — Terraset selbst ist der Käufer, kein Vermittler"
    quadrant: protect
    anchor: none
    capital: philanthropic
    mismatch: "no — explizit philanthropisch geankert, kein erwarteter Payer jenseits der Spenderbasis; adressiert bewusst die Funding-Lücke für under-resourced/early-stage CDR"
    confidence: medium
    status: needs_review
    scope: core
    market_role: fund
    nature_thesis: carbon_removal
    enabler_ref: "none"
    sources:
      - "Carbon Herald: 'New Climate Nonprofit Terraset Is Funding Carbon Removal With Philanthropy' + 'Terraset Invests Millions In A New Cohort Of CDR Companies'"
      - "Trellis: 'New carbon-removals fund aims to accelerate decarbonization'"
      - "Terraset Substack: 'Launching the Terraset Revolving Fund' + 'The Terraset revolving fund: year one results'"
    updated: 2026-07-17
    note: "Intake 2026-07-17-Scan / Investor-Match-Day-Follow-up (Carbon Capital Lab Investorenliste, René-Freigabe). Websearch-Verifikation 2026-07-17: gut dokumentiert über mehrere unabhängige Quellen (Carbon Herald, Trellis, eigener Substack) — stärkste Evidenzlage der drei neuen Match-Day-Kandidaten. Gründer: Alex Roetter (ex-Twitter Head of Engineering), Christopher Wedding (ex-PE). Strukturell verwandt zu catalytic/revolving Modellen wie F-95 Arbor Day Impact Fund, adressiert denselben 'Missing Middle'/Pre-Offtake-Catch-22 (A8.50/A8.51, CAND-24). Promotion-Trigger: Gesamtvolumen des Revolving Fund (bislang nur 'Year One'-Ergebnisse, keine kumulierte AUM-Zahl)."

  - id: F-127
    name: Bridges Outcomes Partnerships
    type: "Not-for-Profit Outcomes-/Pay-for-Success-Fund-Manager (Tochter von Bridges Fund Management)"
    size: "Beispiel-Vehikel: $18M EIB-Beitrag zu einem Fund mit UBS Optimus Foundation (Outcomes-Programme in Low-/Middle-Income Countries); portfolioweit >70 Outcomes-Partnerships / >1 Mio. Menschen erreicht / £213M Outcomes-Volumen (nicht nature-spezifisch beziffert)"
    geo: "global — Fokus UK/Europa + Low-/Middle-Income Countries"
    instrument: "Outcomes-Partnerships / Pay-for-Success-Kontrakte: Government + Donors + Impact-Investoren finanzieren Interventionen vor, Rückzahlung/Rendite bei nachgewiesener Zielerreichung"
    flow: "Outcome-Payments von Government/öffentlichen Auftraggebern + Donors bei Zielerreichung"
    payer_obligation: "Government/öffentliche Auftraggeber + Donors (outcome-kontingent, kontraktuell gebunden)"
    quadrant: revenue_case
    anchor: contract
    capital: blended
    mismatch: "watch — Natur/Biodiversität ist eine von mehreren Outcome-Kategorien (neben sozialen Outcomes), nicht dediziert; nature-spezifisches Fund-Volumen nicht separat beziffert"
    confidence: medium
    status: needs_review
    scope: adjacent
    market_role: fund
    nature_thesis: mixed
    enabler_ref: "none"
    sources:
      - "bridgesoutcomespartnerships.org (Sponsor-eigene Seite)"
      - "bridgesfundmanagement.com/investments/outcomes-partnerships/"
      - "Bezos Earth Fund: 'The Bridges We Must Build to Save Nature' (Dritt-Kontext)"
      - "Impact Europe: 'Member Funds in Action – 2025 Update'"
    updated: 2026-07-17
    note: "Intake 2026-07-17-Scan / Investor-Match-Day-Follow-up (Carbon Capital Lab Investorenliste, René-Freigabe). Websearch-Verifikation 2026-07-17: reales, etabliertes Outcomes-Fund-Modell, aber breiter als reine Nature-Finance (Social + Environmental Outcomes gemischt). Strukturell nächste Verwandte im Register: F-118 RE.bound Resilience Bond (nie emittiert) und F-119 DC Water Environmental Impact Bond (beide scope: adjacent, Outcomes-/Pay-for-Success-Logik). scope: adjacent gesetzt, da Nature/Biodiversität nicht dediziertes Mandat. Promotion-Trigger: ein konkretes Bridges-Outcomes-Vehikel mit explizit nature-/biodiversity-fokussiertem Mandat und beziffertem Volumen."

  - id: F-128
    name: Columbia Threadneedle Real Estate — Carlshead Farm (Threadneedle Property Unit Trust)
    type: "BNG-Habitat-Bank innerhalb eines offenen Immobilien-Unit-Trust (erstes Natural-Capital-Investment eines $662-Mrd.-Managers)"
    size: "198 ha Gesamtfläche bei Wetherby, North Yorkshire; davon 365 acres als Habitat-Bank unter Conservation Covenant; 984 Off-Site-Biodiversity-Units; erwartete Erlöse ~£17 Mio. über 10 Jahre. Kaufpreis nicht veröffentlicht. Manager-AUM $662 Mrd. (nicht Fondsvolumen)."
    geo: "England (North Yorkshire, UK)"
    instrument: "Ankauf landwirtschaftlicher Fläche über den Threadneedle Property Unit Trust; Umwandlung eines Teils in eine BNG-Habitat-Bank unter Conservation Covenant; Verkauf von Off-Site-Biodiversity-Units an BNG-pflichtige Entwickler. Farmland-Basiswert als Downside-Protection, BNG-Revenue als Aufschlag. Carbon, Ökotourismus und Stromerzeugung als angekündigte spätere Revenue-Layer."
    flow: "Verkauf von 984 Off-Site-BNG-Units an Entwickler; Pacht-/Agrarerlöse der Restfläche"
    payer_obligation: "BNG-pflichtige Entwickler in England (Environment Act 2021, verpflichtend seit Feb 2024; Ausweitung auf Nationally Significant Infrastructure Projects ab Nov 2026) — Kaufpflicht gesetzlich erzeugt, nicht freiwillig. Conservation Covenant bindet die Fläche 30 Jahre."
    quadrant: underwritable
    anchor: mandate
    capital: institutional
    mismatch: "no — mandate-Anker (BNG) erzeugt Käufer und Haftungspflichtigen zugleich; institutionelles Kapital trifft auf regulatorisch erzeugte Nachfrage. Sauberster Fit im UK-Segment."
    confidence: high
    status: verified
    scope: core
    market_role: instrument
    nature_thesis: bio_onground
    enabler_ref: "E-02"
    sources:
      - "benews.co.uk — 'Columbia Threadneedle Real Estate makes first natural capital investment' (2026-07)"
      - "Carbon Pulse #534126 (2026-07) — Erlösprojektion ~£17 Mio./10 Jahre"
      - "The Nature Premium #10 (Elena Doms & Chris Winter, LinkedIn Pulse, 2026-07-31) — Sekundäraggregation"
    updated: 2026-08-14
    note: "Intake 2026-08-14-Scan (Item B1), René-Freigabe. HÄRTEGRAD: hart — zwei voneinander unabhängige Fachquellen (benews + Carbon Pulse) mit übereinstimmenden, bezifferten Angaben; Existenz-Bar erfüllt. Erster Register-Eintrag, in dem ein Manager dieser Größenordnung (AUM $662 Mrd.) BNG explizit als Asset-Klasse rahmt: Portfolio-Manager Liam Taylor beschreibt BNG als 'a reallocation of capital towards environmental infrastructure and a redefinition of land as an asset class'. Strukturell verwandt: F-44 Environment Bank (Operator), F-66 Gresham House BSIF (institutioneller Wrapper), F-84 Foresight (UK Natural Capital, 'Nature as Infrastructure'-Framing). Unterschied zu F-66: hier keine dedizierte Fondsstruktur, sondern eine Habitat-Bank INNERHALB eines bestehenden generalistischen Immobilien-Unit-Trusts — das ist der eigentliche Neuigkeitswert (Mainstream-Real-Estate-Vehikel nimmt Naturkapital als Position auf, nicht als Produkt). NRF-UK-relevant: institutioneller Referenz-Case mit veröffentlichten Unit- und Erlöszahlen. Cross-ref market_claims_register A4.15 (BNG-Preisstruktur), A9.24 (BNG-Mikrostruktur/Oversupply-Risiko — die 984 Units treten in einen Markt mit dokumentiertem Angebotsüberhang), B11.16 (UK-Mandate-Engines). Hank-Public-DB: Corner Rule-made / Contractable, Who pays 'Regulated developers / permittees'. OFFEN: Kaufpreis, Fondsanteil, Laufzeit des Covenants nicht publiziert; Promotion der Erlösprojektion auf 'high' erst mit erstem realisierten Unit-Verkauf."

  - id: F-129
    name: Restore — Emblehope & Burngrange Estate SPV
    type: "Single-Asset-SPV für Peatland-Restaurierung mit dreischichtiger Kapitalstruktur (Philanthropie + Impact-PE + Senior Debt)"
    size: "7.500 acres (~3.035 ha); Kaufpreis knapp £9 Mio.; Gründungs-Eigenkapital der Firma <£500k; Fundraise in 3 Monaten geschlossen; erwartete Natural-Capital-Erlöse ~£40 Mio. über Projektlaufzeit"
    geo: "England (Northumberland, UK)"
    instrument: "Ein SPV bündelt drei Kapitalarten für ein Asset: philanthropisches Kapital über einen Donor-Advised Fund, Impact-Private-Equity (Alongside) und Senior Debt (Triodos Bank). Restaurierungsprogramm: Wiedervernässung von 800 ha degradiertem Hochmoor, extensive Beweidung, natürliche Rückkehr von Brachvogel, Steinadler und Kranich."
    flow: "Peatland-Carbon-Einheiten (UK Peatland Code, zu verifizieren), weitere Natural-Capital-Erlöse nicht aufgeschlüsselt; Bedienung der Senior-Debt-Tranche aus diesen Erlösen"
    payer_obligation: "nicht abschließend benannt — Peatland-Carbon-Käufer sind freiwillig (kein Mandat); die Debt-Tranche unterstellt vorhersehbare Erlöse, ohne dass ein gebundener Abnehmer dokumentiert ist"
    quadrant: revenue_case
    anchor: contract
    capital: blended
    mismatch: "watch — die £40-Mio.-Erlösprojektion ist nicht nach Revenue-Layer aufgeschlüsselt und nennt keinen gebundenen Abnehmer. Senior Debt gegen überwiegend freiwillige Carbon-Nachfrage ist genau die Konstellation, vor der A4.21/B7.39 warnen. Die Struktur ist lehrreich, die Rückzahlungsquelle ist es noch nicht."
    confidence: medium
    status: needs_review
    scope: core
    market_role: instrument
    nature_thesis: carbon_removal
    enabler_ref: "none"
    sources:
      - "BusinessGreen #4533139 — 'Restore secures 7,500-acre Northumberland estate' (2026-07)"
      - "The Nature Premium #10 (Elena Doms & Chris Winter, LinkedIn Pulse, 2026-07-31) — Sekundäraggregation"
    updated: 2026-08-14
    note: "Intake 2026-08-14-Scan (Item B2), René-Freigabe. HÄRTEGRAD: mittel — eine Fachpresse-Primärmeldung mit konkreten, überprüfbaren Zahlen, aber keine unabhängige Zweitquelle; Erlösprojektion (~£40 Mio.) ist eine Sponsor-Angabe ohne veröffentlichte Herleitung. status: needs_review bis Zweitquelle vorliegt. ANALYTISCHER WERT LIEGT IN DER STRUKTUR, NICHT IN DER GRÖSSE: erster Register-Eintrag, der die Layer-Matching-These aus Concepts/structuring-layers-return-gap.md an einem realen, abgeschlossenen Deal zeigt — Philanthropie trägt das nicht-rückzahlbare Stück, Impact-PE das Risiko-Equity, Bank-Debt die vorhersehbaren Cashflows, und zwar ohne Bilanz und ohne Fondsplattform (Firma <3 Jahre alt, <£500k Startkapital, Abschluss in 3 Monaten). Damit ist es ein Gegenbeispiel zur verbreiteten Annahme, Naturfinanzierung brauche zuerst institutionelle Größe. Cross-ref F-116/F-117 (Oxygen Conservation, UK-Estate-Ankauf mit Multi-Revenue — nächster Verwandter), A8.23 (Grants→Concessional→Commercial-Pathway), A4.21 (Spekboom: funktioniert nur, wo Payer/Mechanismus/Cashflow definiert sind). CANANDÉ-relevant: übertragbares Strukturmuster für ein Multi-Revenue-Vehikel ohne Großbilanz. OFFEN: Peatland-Code-Registrierung, Abnehmer der Carbon-Einheiten, Debt-Tranche-Größe und Laufzeit, Aufschlüsselung der £40 Mio. — alle vier nötig für Promotion auf verified."

  # --- Nachtrag 2026-08-14: Freigabe des liegengebliebenen 2026-07-31-Batches ---

  - id: F-130
    name: Lloyds Banking Group / Wildfarmed — Food & Nature Resilience Fund
    type: "Multi-Payer-Blended-Vehikel: gepooltes Kapital aus Banken, regulierten Versorgern, Versicherern und Unternehmen zur Vergütung von Landwirten für Umweltleistungen"
    size: "Volumen bei Ankündigung nicht beziffert; erste Committer benannt"
    geo: "Vereinigtes Königreich"
    instrument: "Pooling-Vehikel: UK-Banken, Wasserversorger, Versicherer und Unternehmen zahlen ein; Landwirte erhalten Vergütung für Biodiversität, Bodengesundheit, Wasserqualität und Kohlenstoff — ausdrücklich OHNE Fläche aus der Nahrungsmittelproduktion zu nehmen"
    flow: "Zahlungen an Landwirte gegen nachgewiesene Umweltleistungen; Mittelherkunft aus den Bilanzen der einzahlenden Institutionen"
    payer_obligation: "gemischt und überwiegend NICHT rechtlich erzwungen: regulierte Wasserversorger (Severn Trent, Affinity Water) handeln im Schatten von WINEP-Verpflichtungen (mandate-nah), Versicherer (AXA XL) und Lloyds selbst aus Eigeninteresse an Kreditbuch- und Portfolioqualität (contract/voluntary). Keine dokumentierte vertragliche Mindestlaufzeit."
    quadrant: revenue_case
    anchor: contract
    capital: blended
    mismatch: "watch — die Payer-Struktur ist der eigentliche Neuigkeitswert UND die offene Flanke. Regulierte Versorger stehen unter WINEP-Druck (harter Anker, vgl. B11.16), Versicherer und Bank zahlen freiwillig aus Risikoeigeninteresse. Ob das Vehikel trägt, hängt davon ab, welcher Anteil aus dem regulierten und welcher aus dem freiwilligen Topf kommt — genau diese Aufteilung ist nicht veröffentlicht."
    confidence: medium
    status: needs_review
    scope: core
    market_role: instrument
    nature_thesis: bio_onground
    enabler_ref: "E-02"
    sources:
      - "Lloyds Banking Group (LinkedIn, 2026-07-21) — Ankündigung mit Nennung der Erst-Committer"
      - "Intake-Scan-Note _Intake/2026-07-31-inbox-015-markets-weekly-scan.md (Item B1)"
    updated: 2026-08-14
    note: "Intake 2026-07-31-Scan (Item B1) — NACHTRÄGLICH FREIGEGEBEN am 2026-08-14. HÄRTEGRAD: mittel. Die Existenz ist belegt (Sponsor-Primärankündigung mit namentlich benannten Erst-Committern: **Severn Trent, Affinity Water, AXA XL**), aber es liegt nur EINE Quelle vor, und diese ist der Sponsor selbst — die im Vault geltende Existenz-Bar (unabhängige Drittquelle plus Aktualitätssignal) ist damit NICHT vollständig erfüllt. Aufnahme dennoch als `needs_review` statt als Kandidat, weil die benannten Counterparties überprüfbar sind und die Struktur registerrelevant ist. **PROMOTION-TRIGGER: Bestätigung durch Severn Trent, Affinity Water oder AXA XL in eigener Kommunikation; dann status verified.** WARUM DIESER EINTRAG ZÄHLT: Lloyds ist der größte Agrar-Kreditgeber des Vereinigten Königreichs, und das Vehikel adressiert direkt die dokumentierte Finanzierungsbarriere auf Betriebsebene. Vor allem aber ist es die im Register bislang seltenste Payer-Konstellation: **mehrere Zahlertypen in einem Topf, davon mindestens einer regulatorisch getrieben**. Damit ist es das nächste reale Vergleichsobjekt für ein UK-Vehikel mit Wasser- und Versicherungsanker. NRF-UK-RELEVANZ HOCH. Cross-ref B11.16 (WINEP £22,1 Mrd. Public-Mandate-Nature-Engine — der regulatorische Druck hinter den Versorger-Beiträgen), F-120 Rebalance Earth (nature-as-a-service an wasserabhängige Unternehmen, dieselbe Logik in kleinerem Maßstab), A4.19 (Ökosysteme erhalten Versicherbarkeit statt Prämienrabatt — erklärt AXA XLs Interesse), F-128 (institutioneller UK-Referenz-Case). Hank-Public-DB: Corner-Zuordnung erst nach Klärung der Payer-Aufteilung; vorerst NICHT in die Master-DB übernehmen (status needs_review). OFFEN: Fondsvolumen, Rechtsform, Laufzeit, Aufteilung reguliert/freiwillig, Vergütungsmechanik je Umweltleistung, Verhältnis zu Wildfarmeds bestehendem Regenerativ-Programm."

  - id: F-131
    name: Acumen Resilient Agriculture Fund II (ARAF II)
    type: "Climate-Adaptation-/Resilienz-Fonds für Kleinbauern-Agrarwertschöpfungsketten (GCF-kofinanziert)"
    size: "$132 Mio. GCF-Zusage; Zielgruppe laut Ankündigung 19,9 Mio. Kleinbauern in Afrika"
    geo: "Afrika (Schwerpunkt Ost- und Westafrika)"
    instrument: "Beteiligungskapital für Agrarunternehmen mit Kleinbauern-Lieferketten; Fokus auf klimaresiliente Landwirtschaft und Anpassung"
    flow: "Erlöse der Portfoliounternehmen aus Agrarrohstoffen und Vorleistungen; kein naturbezogener Zahlungsstrom"
    payer_obligation: "keiner im naturbezogenen Sinn — Rückflüsse entstehen aus Agrarhandel, nicht aus einer Zahlung für Umweltleistungen"
    quadrant: revenue_case
    anchor: none
    capital: blended
    mismatch: "yes — kein naturbezogenes Zahlungs-Obligo. Der Fonds ist Adaptations-Agrarfinanzierung mit Resilienz-Ko-Nutzen; Biodiversität oder Kohlenstoff sind weder Produkt noch Erlösquelle. Aufgenommen als Randbeobachtung, nicht als Nature-Finance-Vehikel."
    confidence: low
    status: needs_review
    scope: adjacent
    market_role: fund
    nature_thesis: timber_agri_yield
    enabler_ref: "none"
    sources:
      - "GCF-Board-Approval (via LinkedIn-Repost, 2026-07-21) — Primärdokument nicht abgerufen"
      - "Intake-Scan-Note _Intake/2026-07-31-inbox-015-markets-weekly-scan.md (Item B3)"
    updated: 2026-08-14
    note: "Intake 2026-07-31-Scan (Item B3) — NACHTRÄGLICH FREIGEGEBEN am 2026-08-14. HÄRTEGRAD: niedrig, und das aus zwei Gründen. **(1) Quellenweg:** Das Clipping war ein job-/spam-formatierter Repost ('APPLY HERE'), aus dem lediglich der GCF-Approval-Kern extrahierbar war; das GCF-Board-Dokument wurde nicht abgerufen. **(2) Scope:** Der Fonds ist Climate-Adaptation-Agrarfinanzierung ohne naturbezogenen Zahlungsstrom — `scope: adjacent`, `mismatch: yes`, `anchor: none`. Er steht hier, weil das Register Vollständigkeit über die Grenze hinweg anstrebt und weil die Hank-DB-Abgleichfrage gestellt wurde, NICHT weil er Nature Finance wäre. **Das ist bewusst ein Negativbeispiel:** ein $132-Mio.-Vehikel mit Naturbezug im Namensumfeld, das die Payer-Frage nicht beantwortet. PROMOTION-TRIGGER: GCF-Board-Dokument abrufen; sollte sich darin ein expliziter Biodiversitäts- oder Carbon-Offtake finden, Neubewertung. Andernfalls bei nächster Registerbereinigung auf `scope: out` prüfen. Cross-ref F-83 (weitere GCF-kofinanzierte Agrar-Vehikel), F-125 MERF (GCF-approbiert, aber mit Regenerativ-Mandat — der Kontrast ist lehrreich)."

  # --- Batch 2026-08-18: Inbox 015_Markets Weekly Scan ---

  - id: F-132
    name: ADM Capital — Asia Climate-smart Landscapes Fund (ACLF)
    type: "Blended-Finance-Private-Credit-Fonds für klimaresiliente Landnutzung"
    size: "USD 48 Mio. Final Close; darin USD 8 Mio. der australischen Regierung (Australian Development Investments via Sarona) plus USD 8,65 Mio. australischer Stiftungen und Family Offices (Minderoo Foundation, Paul Ramsay Foundation, LEEAF Trust, gebündelt über ADI Climate Partners / Ecotone Partners)"
    geo: "Indonesien"
    instrument: "Langfristiges privates Fremdkapital an unterversorgte kleine und mittlere Unternehmen entlang der Agrar-Lieferkette (nachhaltige Landwirtschaft, Forstwirtschaft, Landnutzungssysteme); **50% Asset-Level-Garantie der U.S. International Development Finance Corporation**; Carried Interest an die Erreichung definierter Umwelt- und Sozialziele gekoppelt"
    flow: "Zins und Tilgung der Portfoliounternehmen aus Agrar- und Forsterlösen"
    payer_obligation: "keine naturbezogene Zahlungsverpflichtung — Rückflüsse stammen aus dem operativen Geschäft der Kreditnehmer; die Naturwirkung ist über Kreditauflagen und die Carry-Kopplung incentiviert, nicht über einen Zahler für Naturleistungen"
    quadrant: revenue_case
    anchor: contract
    capital: blended
    mismatch: "watch — solide Struktur, aber der Naturbezug hängt an Auflagen und Anreizen, nicht an einem Erlösstrom für Naturleistungen. Die DFC-Garantie trägt das Kreditrisiko, nicht das ökologische Lieferrisiko. Bemerkenswert und positiv: die Carry-Kopplung an Umwelt- und Sozialziele ist eine echte, wenn auch nachrangige Bindung."
    confidence: high
    status: verified
    scope: core
    market_role: fund
    nature_thesis: timber_agri_yield
    enabler_ref: "none"
    sources:
      - "ADM Capital (LinkedIn, 2026-07-28) — Final-Close-Ankündigung mit namentlich benannten Investoren"
      - "ADM Capital Pressemitteilung (verlinkt in der Ankündigung)"
    updated: 2026-08-18
    note: "Intake 2026-08-18-Scan. HÄRTEGRAD: hart — Final Close ist ein abgeschlossenes Ereignis, Betrag beziffert, Investoren namentlich benannt (staatlich, philanthropisch, institutionell), DFC-Garantie konkret spezifiziert. Sponsor-Primärquelle, aber die genannten Counterparties sind überprüfbar und die Meldung ist ein Vollzugs-, kein Absichtsbericht — daher verified statt needs_review. **EINORDNUNG:** Klassischer Blended-Private-Credit im Agrar-/Forstsegment; strukturell verwandt mit F-30 &Green (Lieferketten-Covenants) und F-53 eco.business (Kreditvergabe über lokale Banken an zertifizierte Betriebe). Der Unterschied und Neuigkeitswert liegt in zwei Details: die **50%-Asset-Level-Garantie** einer Entwicklungsfinanzierungsinstitution auf Einzelaktivaebene (nicht Portfolioebene) und die **Kopplung des Carried Interest** an Umwelt- und Sozialziele — Letzteres ist im Register selten und macht die Manager-Vergütung selbst zu einem, wenn auch schwachen, Anker. Geografisch relevant: Indonesien ist im Fund-Register unterrepräsentiert. Cross-ref F-30, F-53, A8.23 (Grants→Concessional→Commercial-Pfad), B11.14 (öffentlicher Anker durchgängig)."

  - id: F-133
    name: Shan Shui Fund (山水基金) — Qingshan Village Water Fund
    type: "Lokaler Wasserfonds mit Beneficiary-Pays-Umweg (Tourismusumsatz statt Wasserentgelt)"
    size: "rund 300 Mio. RMB an mobilisiertem privatem Kapital (Fondsangabe)"
    geo: "China (Qingshancun, Provinz Zhejiang; Longwu-Reservoir)"
    instrument: "2015 von The Nature Conservancy und einem Treuhandfonds mit lokalen Partnern (u.a. Alibaba) gegründet — Chinas erster Wasserfonds dieser Art, nicht staatlich initiiert. Da Wasser auf dem chinesischen Land billig oder gratis ist und niemand direkt dafür zahlen will, läuft die Finanzierung über einen Umweg: **Gästehausbetreiber führen 5 bis 10 Prozent ihres Umsatzes an den Fonds ab**, lokale Industrie steuert weitere Beträge bei; der Fonds entlohnt Bauern für reduzierten Düngereinsatz und finanziert Wasserschutz-Infrastruktur."
    flow: "Umsatzanteile aus Tourismus plus Beiträge lokaler Industrie → Zahlungen an Landwirte und Infrastruktur"
    payer_obligation: "vertraglich-freiwillig auf lokaler Ebene; kein Mandat, aber ein klar abgegrenzter Zahlerkreis mit unmittelbarem Eigeninteresse (Tourismus lebt von der Wasserqualität)"
    quadrant: revenue_case
    anchor: contract
    capital: blended
    mismatch: "watch — der Zahler ist real und ökonomisch motiviert, die Bindung aber nicht dokumentiert erzwingbar; die Struktur hängt an lokaler Governance und am Fortbestand des Tourismus. Genau die Konstellation, die Rowan (A7.63) und Broderick-Typ-4 (A8.53) als noch-nicht-durchsetzbaren Nutznießer-Fall beschreiben."
    confidence: low
    status: needs_review
    scope: core
    market_role: instrument
    nature_thesis: bio_onground
    enabler_ref: "none"
    sources:
      - "Maximilian Thess (LinkedIn, 2026-08-12) — Vor-Ort-Bericht"
      - "CGIAR — 'Low-Carbon Future Village: The story of Qingshan Village, China' (Sekundärbeleg im selben Batch geclippt)"
      - "The Nature Conservancy — Water Security in China (Sponsor-Seite)"
    updated: 2026-08-18
    note: "Intake 2026-08-18-Scan. HÄRTEGRAD: niedrig — Reisebericht plus zwei Sponsor-nahe Quellen (CGIAR-Beitrag, TNC-Seite); die 300-Mio.-RMB-Angabe ist eine Fondsangabe ohne unabhängige Prüfung, und die berichteten Wirkungen (Wasserqualität auf höchste nationale Güteklasse, offizielles Trinkwasser-Schutzgebiet, über 200 Neuzuzügler) sind nicht verifiziert. **PROMOTION-TRIGGER: unabhängige Evaluation oder Fondsbericht.** **WARUM DER EINTRAG TROTZDEM LOHNT:** Er ist das einzige nicht-westliche Beneficiary-Pays-Beispiel im Register und zugleich das lehrreichste Detail des Batches — **der Umweg über den Tourismusumsatz.** Direkt für Wasser zahlen wollte niemand; zahlungsfähig und zahlungswillig war erst die Wertschöpfung, die vom sauberen Wasser abhängt. Das ist exakt Rowans Diagnose (A7.63: wer erfasst den Wert bereits, in welcher Form) in einem funktionierenden Kleinfall — und ein Gegenmodell zum Panamakanal (A1.50), wo dieselbe Logik erst nach dem Ausfall griff. Geografisch: China ist im Register praktisch nicht vertreten. Cross-ref A7.63, A8.53 (Typ 4), B11.17 (Evenlode — dasselbe Muster in England), A1.50, F-120 Rebalance Earth."

  # --- Nachtrag 2026-08-18: Einzelprüfung der vier Fund-Kandidaten aus dem Carbon-Cutter-Mapping ---

  - id: F-134
    name: Sienna IM — Sienna Biodiversity Private Credit Fund
    type: "Private-Debt-Impact-Fonds mit dediziertem Biodiversitäts-Mandat (Europas erster)"
    size: "Ziel 200 Mio. €; 100 Mio. € Commitment von Malakoff Humanis (mit France Mutualiste); zusätzlich 60 Mio. € Garantie des Europäischen Investitionsfonds (EIF)"
    geo: "Europa"
    instrument: "Multisektorale Kreditvergabe (Mid-Market-Unternehmensfinanzierung, Immobilienkredit, Energiewende, öffentlicher Sektor) mit Biodiversitäts-Wirkungsziel; **Sustainability-Linked-Loan-Konditionen** — Zinssatz an Biodiversitätsleistung gekoppelt; MSA.km² als Wirkungs-Proxy. Die EIF-Garantie ist ausdrücklich darauf gerichtet, Finanzierung für **frühphasige Biodiversitätsprojekte und Projekte mit schwacher Besicherung** zugänglich zu machen."
    flow: "Zins und Tilgung der Kreditnehmer; Zinsanpassung nach Biodiversitäts-Zielerreichung"
    payer_obligation: "keine naturbezogene Zahlungsverpflichtung Dritter — Rückzahlung aus dem operativen Geschäft der Kreditnehmer. Die Biodiversitätskopplung wirkt über den Zinssatz, also über die Kapitalkosten des Kreditnehmers, nicht über einen Zahler für Naturleistungen."
    quadrant: revenue_case
    anchor: contract
    capital: blended
    mismatch: "watch — das Mandat ist dediziert Biodiversität, aber der Ansatz ist multisektoral und die Rückzahlung hängt an Unternehmensbonität. Sustainability-Linked-Konditionen sind eine echte, wenn auch schwache Bindung: sie verteuern schlechte Leistung, erzwingen aber keine gute. Die EIF-Garantie trägt Kreditrisiko, nicht ökologisches Lieferrisiko."
    confidence: high
    status: verified
    scope: core
    market_role: fund
    nature_thesis: bio_onground
    enabler_ref: "none"
    sources:
      - "European Investment Fund — Pressemitteilung zur 60-Mio.-€-Garantie (eif.org)"
      - "Alternative Credit Investor — 'Sienna IM launches European biodiversity private debt impact fund' (2024-12-17)"
      - "New Private Markets — 'Sienna seeks €200m for biodiversity credit fund'"
      - "Real Asset Insight (2024-12-17); Sienna IM Pressemitteilungen"
      - "Carbon Cutter — 'Panorama des fonds biodiversité dans le Private Equity' (via BioInt, 2026-08)"
    updated: 2026-08-18
    note: "Intake 2026-08-18-Scan, Einzelprüfung der Carbon-Cutter-Kandidaten. **HÄRTEGRAD: hart, Existenz-Bar klar erfüllt** — mehrere voneinander unabhängige Fachquellen (Alternative Credit Investor, New Private Markets, Real Asset Insight) plus, entscheidend, eine **EIF-Pressemitteilung zur 60-Mio.-€-Garantie**. Eine Garantiezusage einer EU-Institution ist das stärkste Aktualitäts- und Existenzsignal, das ein Fonds dieser Größe haben kann. **WARUM scope core und nicht adjacent:** Das Mandat ist nicht ein Biodiversitäts-Screening über ein generalistisches Portfolio, sondern ein dediziertes Biodiversitäts-Kreditmandat, und die EIF-Garantie adressiert ausdrücklich frühphasige Biodiversitätsprojekte mit schwacher Besicherung — also genau das Segment, das sonst durch das Underwriting-Raster fällt (A1.22). **STRUKTURELL BEMERKENSWERT:** Erster Private-Debt-Fonds im Register mit **zinsseitiger** Biodiversitätskopplung. Das ist ein anderer Mechanismus als alles bisher Erfasste: nicht ein Zahler für Naturleistungen, sondern eine Verbilligung von Kapital bei nachgewiesener Leistung. Verwandt mit Uruguays Sovereign SLB (F-40, Kupon-Step-down bei Zielerreichung), aber auf Unternehmensebene. Für die Anker-Matrix ein Grenzfall: die Obligation liegt beim Kreditnehmer gegenüber dem Kreditgeber, nicht bei einem Dritten gegenüber der Natur. OFFEN: Fondsvolumen beim Final Close, Zusammensetzung der Kreditnehmer, Ausgestaltung des MSA.km²-Proxys, Höhe der Zinsanpassung. Cross-ref F-40 (Uruguay SLB), A1.22 (Underwriting-Gap — dieser Fonds adressiert ihn explizit), B11.14 (öffentlicher Anker durchgängig: EIF-Garantie als De-Risking), ES-63."

  - id: F-135
    name: SWEN Capital Partners — SWEN Blue Ocean 2
    type: "Impact-Venture-Fonds für Ozean-Biodiversität (Series-A-Schwerpunkt)"
    size: "160 Mio. € First Close (Juni 2025) = 53% des 300-Mio.-€-Ziels; laut Fachpresse größter Ozean-Impact-Venture-Fonds weltweit"
    geo: "Europa (Schwerpunkt), mindestens 30% außerhalb Europas"
    instrument: "Venture Capital in Startups, die drei Bedrohungen der Ozean-Biodiversität adressieren: Überfischung, Verschmutzung, Klimawandel. Laut Carbon-Cutter-Mapping sind **50% des Carried Interest an Umweltperformance indexiert**."
    flow: "Exit-Erlöse aus Unternehmensverkäufen und -beteiligungen"
    payer_obligation: "keine — Rückflüsse entstehen aus Unternehmenswertsteigerung, nicht aus Zahlungen für Ozean-Leistungen"
    quadrant: revenue_case
    anchor: none
    capital: institutional
    mismatch: "yes — kein naturbezogener Zahlungsstrom. Der Fonds finanziert Unternehmen, die Druck auf Ozean-Ökosysteme senken sollen; die Rendite kommt vom Beteiligungsmarkt. Die Carry-Indexierung (50% an Umweltperformance) ist die stärkste Bindung in der Struktur und betrifft die Managervergütung, nicht den Kapitalrückfluss."
    confidence: high
    status: verified
    scope: adjacent
    market_role: fund
    nature_thesis: label_screen
    enabler_ref: "none"
    sources:
      - "Bloomberg — 'Swen Capital Raises €160 Million in Ocean Fund's First Close' (2025-06-07)"
      - "Impact Investor; New Private Markets; ESG News; Blue Economy Insights (Juni 2025)"
      - "SWEN CP — eigene Ankündigung (2025-06-09)"
      - "Carbon Cutter — Panorama-Analyse (via BioInt, 2026-08)"
    updated: 2026-08-18
    note: "Intake 2026-08-18-Scan, Einzelprüfung. **HÄRTEGRAD: hart** — Bloomberg-Meldung plus mehrere unabhängige Fachmedien plus namentlich benannte LPs (EIF, France 2030, Bpifrance, Macif, Abeille Assurances, Matmut, Suravenir, Mutuelle de Poitiers, CPSTI). Existenz-Bar deutlich erfüllt. **WARUM scope adjacent und NICHT core:** Der Fonds investiert in **Unternehmen**, nicht in Natur. Es gibt keine Hektar, keinen Lebensraum, keine Credits — die Rendite entsteht am Beteiligungsmarkt. Das ist das im Field-Guide-Scope ausdrücklich benannte Ausschlusskriterium ('nature is on the ground, not only in the factsheet'). Nächster Verwandter im Register: F-05 Greensphere (Nature-VC) und F-20 Earthshot Labs (Plattform, adjacent). Der Eintrag steht dennoch, weil Volumen und Sichtbarkeit ihn zu einem Referenzpunkt machen und weil das Register die Grenze dokumentieren sollte, statt sie zu verschweigen. **REGISTERRELEVANTES DETAIL: die 50%-Carry-Indexierung.** Zusammen mit F-132 (ADM Capital: Carry an Umwelt- und Sozialziele gekoppelt) ist das der zweite Fall in kurzer Folge, in dem die **Managervergütung** zum schwächsten, aber realen Anker wird. Falls sich das häuft, wäre es ein eigener Beobachtungsstrang. NICHT in die Hank-Public-DB (scope adjacent). OFFEN: Bestätigung der Carry-Klausel aus einer Primärquelle (bislang nur Carbon-Cutter-Mapping), Final Close. Cross-ref F-05, F-20, F-132, ES-63."

  - id: F-136
    name: Yotta Capital Partners — Yotta Sustainable Industries 2 (YSI 2)
    type: "Grey-to-Green-Buyout-Fonds für Industrie-KMU mit Biodiversitäts-Druckfaktor-Ansatz"
    size: "115 Mio. € eingeworben / 200 Mio. € Ziel (2025, laut Carbon-Cutter-Mapping); Manager-AUM 2025 auf 350 Mio. € verdoppelt"
    geo: "Frankreich und Europa"
    instrument: "Leveraged Buyouts an französischen und europäischen Industrie-KMU mit dem Ziel, deren Umweltfußabdruck zu verbessern — Dekarbonisierung plus Reduktion von Biodiversitäts-Druckfaktoren; laut Carbon Cutter der erste Grey-to-Green-Fonds, der Biodiversität neben Klima integriert, mit Pressure-Mapping vor der Investition. Alle Fonds des Managers SFDR Artikel 9; YSI 2 trägt das Luxflag-ESG-Label."
    flow: "Exit-Erlöse aus dem Verkauf der Portfoliounternehmen"
    payer_obligation: "keine — Rückflüsse aus Unternehmensverkäufen"
    quadrant: revenue_case
    anchor: none
    capital: institutional
    mismatch: "yes — Impact-PE mit Biodiversitäts-Screening, kein Nature-Finance-Vehikel. Biodiversität ist Bewertungs- und Steuerungsdimension der Beteiligungen, nicht Produkt und nicht Erlösquelle."
    confidence: medium
    status: needs_review
    scope: adjacent
    market_role: fund
    nature_thesis: label_screen
    enabler_ref: "none"
    sources:
      - "Yotta Capital Partners — About / ESG (yottacapital.fr)"
      - "Finyear — 'Yotta Capital double ses actifs sous gestion en 2025 à 350M€'"
      - "CFNEWS — 'Yotta Growth Industry franchit un cap'"
      - "Carbon Cutter — Panorama-Analyse (via BioInt, 2026-08)"
    updated: 2026-08-18
    note: "Intake 2026-08-18-Scan, Einzelprüfung. **HÄRTEGRAD: mittel — die dünnste Quellenlage der vier geprüften Kandidaten.** Der Manager ist unstrittig existent und aktiv (Finyear zur AUM-Verdopplung auf 350 Mio. €, CFNEWS zu einem Schwesterfonds, Mitgliedschaften in IC20, Finance for Biodiversity und Impact Valuation Hub, Luxflag-ESG-Label für YSI 2). Die **fondsspezifischen Zahlen (115 Mio. € von 200 Mio. €) stammen jedoch ausschließlich aus dem Carbon-Cutter-Mapping** — keine unabhängige Bestätigung des Zwischenstands gefunden. Daher needs_review. **PROMOTION-TRIGGER: unabhängige Meldung zum Closing-Stand von YSI 2.** **WARUM scope adjacent und mismatch yes:** Das ist ein Industrie-Buyout-Fonds. Biodiversität erscheint als Druckfaktor-Analyse vor dem Investment und als Steuerungsziel danach — es entsteht kein Naturprodukt, keine Fläche, kein Credit, kein Zahler. Der Eintrag steht als **Grenzfall-Dokumentation**: Wenn 'Biodiversitätsfonds' künftig auch solche Strukturen meint, sollte das Register den Unterschied festhalten können. NICHT in die Hank-Public-DB. Cross-ref F-02 Eurazeo (Planetary Boundaries Fund — nächster Verwandter, ebenfalls Buyout mit Umweltmethodik), ES-63."
```

---

## Erste Befunde aus dem Mapping (v0.1 übernommen, v0.2 ergänzt)

- **Fast alles sitzt im revenue case.** Von ~40 Core-Einträgen (v0.2) dominiert revenue_case. Underwritable-Achse (sell yes + charge yes), 2026-06-25 ausgebaut auf 10 Einträge: **F-44 Environment Bank** + Wrapper **F-66 Gresham House**, **F-67 BNIF** (UK); US-Mitigation-Banking **F-68 Conservation Equity Management**, **F-70 Resource Environmental Solutions** (KKR/Onex), **F-71 Ecosystem Investment Partners** (~$1,5B/5 Fonds); **F-72 GreenCollar** (AU, Nature Repair Market, KKR→Ontario Teachers'); **F-69 Terrasos** (CO), **F-81 Westervelt** (US, corporate), **F-82 Wild Capital** (UK Nutrient Neutrality). Reine Liability-Achse (charge, sell no): kein Fund — leere Ecke. Die Regime selbst (BNG, DE Ökopunkte, US Wetland Banking, EU ETS, Paris Art. 6, EU CRCF) sind seit 2026-06-15 in `enabler_markets_register.yaml.md` (Rolle 0) ausgegliedert — sie waren nie Funds. Protect (17): F-11/F-36/F-40–F-43/F-45 + Debt-for-Nature-Welle F-73 Gabon/F-74 Barbados/F-75 Seychelles/F-76 Bahamas/F-77 El Salvador/F-78 Cabo Verde + Trust Fund F-79 Legacy Landscapes + PFP F-80 Enduring Earth + Luxus-Patronage F-86 Kering/LVMH (adjacent).
- **Markt-Rollen-Klassifikation (2026-06-15):** Jeder Eintrag trägt jetzt `market_role` (operator/fund/instrument) + `nature_thesis` (bio_onground/carbon_removal/timber_agri_yield/label_screen) + `enabler_ref`. Grundlage: `Concepts/enabler-markets-vs-funds-classification.md`. Echte `bio_onground`-Produkte sind dünn (F-03/F-34/F-35/F-31 + Operator F-44); Grenzfälle F-30 &Green / F-36 Ames geloggt, aber NICHT auf dem Produkt-Board.
- **Der Anker trennt die Spreu.** Innerhalb des revenue case: contract (TIG, LCF3, Nuveen, Mombak, Campbell, Manulife, New Forests) vs voluntary (Rubicon, VCM-Developer). Gleiche Ecke, völlig andere Haltbarkeit.
- **`standard` als unterschätzter Anker-Typ:** &Green, eco.business, Lestari erzeugen Obligationen über private Standards und Kreditauflagen, ohne Regulierung.
- **Sovereign Cluster jetzt sichtbar (v0.2):** F-40 Uruguay SLB, F-41 Belize, F-42 Ecuador Galápagos, F-43 Ecuador Amazon, F-45 TFFF — bestätigt B7-Hypothese (Sovereign/Debt-for-Nature) empirisch mit fünf verschiedenen Strukturen.
- **Timberland-Konsolidierung (v0.2):** F-37 TIG, F-38 Arbaro, F-46 Campbell, F-47 Manulife, F-48 New Forests — alle revenue_case/contract/institutional. Unterstreicht A8 (Institutional Capital Allocation).

## Workflow-Hook

Intake-Instructions (cowork v3 / PDF-Intake v4) um einen Schritt ergänzen: erwähnt eine Quelle ein Vehikel → Register prüfen → Eintrag updaten/anlegen, `sources` + `updated` pflegen.

## Changelog

- **2026-08-18 — v1.21 (Nachtrag):** Einzelpruefung der vier Fund-Kandidaten aus dem Carbon-Cutter-Mapping (Renes Auftrag). **+3 Eintraege, 1 Enrichment — und eine bewusst gezogene Scope-Grenze.** **F-134 Sienna Biodiversity Private Credit Fund** (verified, **core**, revenue_case/contract/blended): Europas erster Private-Debt-Fonds mit dediziertem Biodiversitaets-Mandat; Ziel 200 Mio. EUR, 100 Mio. EUR von Malakoff Humanis, **60 Mio. EUR EIF-Garantie** ausdruecklich fuer fruehphasige Biodiversitaetsprojekte mit schwacher Besicherung; Zinssatz an Biodiversitaetsleistung gekoppelt (Sustainability-Linked), MSA.km2 als Proxy. Erster Fonds im Register mit **zinsseitiger** Biodiversitaetskopplung — verwandt mit F-40 Uruguay SLB, aber auf Unternehmensebene. **F-135 SWEN Blue Ocean 2** (verified, **adjacent**, mismatch yes): 160 Mio. EUR First Close Juni 2025 von 300 Mio. EUR Ziel, Bloomberg plus benannte LPs (EIF, France 2030, Bpifrance, Macif u.a.); 50% des Carried Interest an Umweltperformance indexiert. **F-136 Yotta Sustainable Industries 2** (needs_review, **adjacent**, mismatch yes): Grey-to-Green-Buyout an Industrie-KMU; Manager unstrittig aktiv (AUM 2025 auf 350 Mio. EUR verdoppelt, Luxflag-ESG-Label), aber die fondsspezifischen Zahlen (115/200 Mio. EUR) nur ueber das Carbon-Cutter-Mapping belegt. **F-57 Astanor** angereichert (Impact-Monetarisierung als Alleinstellungsmerkmal laut Mapping; Bestandsdaten im Uebrigen bestaetigt). **DIE SCOPE-ENTSCHEIDUNG IST DER EIGENTLICHE ERTRAG DIESER PRUEFUNG:** Von vier Kandidaten ist genau **einer** ein Nature-Finance-Vehikel im Sinne des Registers (Sienna — dediziertes Kreditmandat fuer Biodiversitaetsprojekte). Die anderen drei investieren in **Unternehmen**, nicht in Natur: Ozean-Tech-Startups, Industrie-KMU, Agrifood-Wachstum. Es gibt keine Hektar, keinen Lebensraum, keine Credits — das im Field-Guide-Scope benannte Ausschlusskriterium. Sie stehen als `adjacent` im Register, damit die Grenze dokumentiert ist statt verschwiegen; keiner davon geht in die Hank-Public-DB. **NEBENBEFUND fuer die Anker-Systematik:** zwei der geprueften Fonds koppeln die **Managervergütung** an Umweltleistung (F-135 mit 50% des Carry, F-132 ADM Capital analog) — ein schwacher, aber realer Anker, den das Register bislang nicht als eigene Kategorie fuehrt. Cross-ref ES-63, A9.12, A6.50.

- **2026-08-18 — v1.20:** Intake Inbox 015_Markets Weekly Scan (32 Files vom 14./18. August 2026). **+2 Einträge.** **F-132 ADM Capital — Asia Climate-smart Landscapes Fund** (verified, core, revenue_case/contract/blended): USD 48 Mio. Final Close für Indonesien, 50%-Asset-Level-Garantie der US DFC, Carried Interest an Umwelt- und Sozialziele gekoppelt; Investoren namentlich (Australian Development Investments via Sarona, Minderoo, Paul Ramsay Foundation, LEEAF Trust). `mismatch: watch`, weil der Naturbezug an Auflagen und Anreizen hängt, nicht an einem Erlösstrom für Naturleistungen. **F-133 Shan Shui Fund / Qingshan Village** (needs_review, core, revenue_case/contract/blended): Chinas erster Wasserfonds dieser Art, 2015 von TNC und lokalen Partnern gegründet, ~300 Mio. RMB mobilisiert; lehrreich wegen des **Umwegs über den Tourismusumsatz** — Gästehäuser führen 5–10% ihres Umsatzes ab, weil niemand direkt für Wasser zahlen wollte. Einziges nicht-westliches Beneficiary-Pays-Beispiel im Register. **ENRICHMENT F-84 Foresight:** Wachstumsziel von £220 Mio. auf £500 Mio. binnen zwei bis drei Jahren, getragen von LGPS-Pools; struktureller Hintergrund UK 13% Kronendach gegen 46% in Europa, 80% Holzimport, 30.000 ha Pflanzung jährlich bis 2050 nötig; ein staatlich gestützter £250-Mio.-Woodland-Carbon-Purchase-Fund wird für 2027 erwartet. Cross-ref Claims A8.53, A7.63, B11.17.

- **2026-08-14 — v1.19 (Nachtrag):** Freigabe des liegengebliebenen 2026-07-31-Batches. **+2 Einträge, 2 Enrichments.** **F-130 Lloyds Banking Group / Wildfarmed — Food & Nature Resilience Fund** (needs_review, core, revenue_case/contract/blended): Multi-Payer-Pooling aus UK-Banken, regulierten Wasserversorgern, Versicherern und Unternehmen, das Landwirte für Biodiversität, Bodengesundheit, Wasserqualität und Kohlenstoff vergütet, ohne Fläche aus der Nahrungsmittelproduktion zu nehmen; Erst-Committer Severn Trent, Affinity Water, AXA XL. `mismatch: watch`, weil die Aufteilung zwischen regulatorisch getriebenen (WINEP-Schatten) und freiwilligen Beiträgen nicht veröffentlicht ist — genau daran hängt die Haltbarkeit. Existenz-Bar nur teilweise erfüllt (einzige Quelle ist der Sponsor), Aufnahme dennoch wegen überprüfbarer Counterparties; **Promotion-Trigger: Bestätigung durch einen der drei Committer**. **F-131 Acumen Resilient Agriculture Fund II** (needs_review, **adjacent**, revenue_case/none/blended, `mismatch: yes`): GCF-Zusage $132 Mio.; bewusst als Negativbeispiel geführt — ein Vehikel dieser Größe ohne naturbezogenen Zahlungsstrom; bei nächster Bereinigung auf `scope: out` prüfen. **ENRICHMENTS:** F-84 Foresight (£500 Mio. Wachstumsziel UK-Strategie, 8.000 ha Afforestation-Pipeline, >13.000 ha unter Management, LGPS-Pensionsanker, UK importiert >80% seines Holzes) · F-110 Ecobank (Strukturdetails aus Conways Analyse: 10,25-J-Tier-2 kündbar nach 5,25 J, Orderbuch >$1,36 Mrd. gegen $350 Mio. Ziel, Spread −50 bp, 55% UK/Europa gegenüber 38% Afrika über 24 Länder, 3-J-Lookback, 90%-Pure-Play-Schwelle — **mit Korrektur der ursprünglichen Lesart:** die Überzeichnung signalisiert Appetit auf Bank-Kreditrisiko mit Label, nicht auf Naturrisiko). **Ridge** (ISIN-Securitization-Plattform) blieb Tier-2-Kandidat: das Gulf-Times-Interview ist dieselbe Stimme in einem anderen Kanal, keine unabhängige Drittquelle — Kandidateneintrag entsprechend aktualisiert. Cross-ref Claims A9.27, B7.51.

- **2026-08-14 — v1.18:** Intake Inbox 015_Markets Weekly Scan (14 Files vom 10./13. August 2026, René-Freigabe; Master-Note `_Intake/2026-08-14-inbox-015-markets-weekly-scan.md`). **+2 Einträge, beide UK, beide aus The Nature Premium #10 als Aggregator mit nachgezogenen Fachquellen.** **F-128 Columbia Threadneedle Real Estate / Carlshead Farm** (verified, core, underwritable/mandate/institutional — 198 ha North Yorkshire, 365 acres BNG-Habitat-Bank unter Conservation Covenant, 984 Off-Site-Units, ~£17 Mio./10 Jahre; erstes Natural-Capital-Investment eines $662-Mrd.-Managers, gehalten INNERHALB eines generalistischen Immobilien-Unit-Trusts statt in einem dedizierten Naturfonds — das ist der Neuigkeitswert). **F-129 Restore / Emblehope & Burngrange Estate SPV** (needs_review, core, revenue_case/contract/blended — 7.500 acres Northumberland, ~£9 Mio., Drei-Kapital-SPV aus DAF-Philanthropie + Alongside-Impact-PE + Triodos-Senior-Debt, 800 ha Peatland-Rewetting, ~£40 Mio. projizierte Erlöse; strukturell lehrreich als realer Beleg für Layer-Matching ohne Bilanz, aber Rückzahlungsquelle nicht dokumentiert → `mismatch: watch`). Härtegrad-Trennung explizit gesetzt: F-128 hart (zwei unabhängige Fachquellen), F-129 mittel (eine Quelle, Sponsor-Erlösprojektion) — daher unterschiedlicher `status`. Beide sind Hank-Public-DB-Abgleichkandidaten (Master-DB-Nachtrag ausstehend). Cross-ref Claims A4.15/A9.24/B11.16 (F-128), A4.21/A8.23 (F-129).

- **2026-06-10 — v0.1:** Initial-Import Notion-Export (36 Zeilen → 36 Einträge, davon 5 Stubs, 3 out-of-scope), Korrektur Climate-Asset-Management-Zeile, Ergänzung F-37 TIG, F-38 Arbaro, F-39 Spekboom. Matrix-Felder für alle Core-Einträge gesetzt.

- **2026-06-10 — v0.2:** Drei Durchgänge.
  - **Verifiziert / gehärtet (12):** F-01 (GS Biodiversitäts-Bond: Launch Feb 2025 bestätigt, size $300–500M), F-02 (Eurazeo: €360M März 2026 verifiziert), F-03 (Rewilding Europe Capital: sehr klein ~€2,4M, EIB-Primärquelle), F-05 (Greensphere: £66,3M First Close, UKIB-Primärquelle — Typ korrigiert von Reforestation zu Nature-VC), F-09 (Apple Restore Fund: $400M total, Apple Newsroom), F-10 (World Bank Amazon Bond: $225M IBRD, Aug 2024 verifiziert), F-12 (Mombak: $200M raised, Microsoft Offtake verifiziert, capital-Feld korrigiert corporate→institutional), F-13 (Terra Natural Capital: Businesswire Jan 2024 — war Stub, jetzt vollständig), F-15 (Walden: walden.earth direkt abgerufen — war Stub, jetzt vollständig), F-20 (Earthshot Labs: major correction — kein VC/Fonds, Software-Plattform $5,5M Series A, scope: adjacent), F-21 (Fair Carbon: nonprofit/Blue Carbon Capacity-Builder, scope: out — war als kommerzieller Developer beschrieben).
  - **Gelöscht (1):** F-19 (Global Carbon Credit Corp — kein belegbares Vehikel mit Nature-Bezug auffindbar; Websearch ergab keine glaubwürdige Entität).
  - **Neu (10):** F-40 Uruguay Sovereign SLB ($1,5B, 2022), F-41 Belize Blue Bond ($364M, 2021, cross-ref B7.42), F-42 Ecuador Galápagos Blue Bond ($656M, 2023), F-43 Ecuador Amazon Debt Conversion ($1,527B refinanziert/$460M Conservation, 2024, cross-ref B7.46/B7.47), F-44 Environment Bank UK BNG (£210M Pipeline, charge-Quadrant, mandate-Anker), F-45 TFFF ($6,7B angekündigt COP30 Nov 2025, $125B Ziel), F-46 Campbell Global Forest & Climate Fund ($1,5B Final Close März 2025), F-47 Manulife Forest Climate Fund ($480M), F-48 New Forests ANZ Landscapes Fund (A$600M Final Close Jan 2025), F-49 Aviva Investors Carbon Removal Fund (£1B Ziel, Launch Sept 2024).
  - **Register-Claim-Querverweise:** F-41 → B7.42; F-43 → B7.46, B7.47; F-44 → A9.x (BCS-Marktarchitektur); F-45 → B7 (Sovereign Blended Finance), A8.x; F-46/F-47/F-48 → A8.x (Institutional Capital Allocation).
  - **Anchor-Matrix-Check:** Alle neuen Einträge gegen NI-42-Logik geprüft. F-44 Environment Bank ist einziger verifizierter charge-Quadrant-Fall. F-40–F-43 bilden kohärenten Sovereign/protect-Cluster. Timberland-Funds (F-46–F-48) bestätigen revenue_case/contract/institutional als dominante institutionelle Zuordnung.

- **2026-06-10 — v0.3:** Batch-Intake 3 PDFs (BNP/IWC Forestry, Cambridge Judge, WEF Mainstreaming).
  - **Neu (1):** F-50 IWC Investment Partners Timberland Partners I/II + Evergreen III ($5.2bn AUA / $800mn AUM, Northern Europe). Revenue_case/contract/institutional. Source: BNP/IWC CFA Netherlands Event June 2025.
  - **Geprüft (no change needed):** Mirova LDN Fund (F-33), BTG Pactual TIG (F-37), New Forests (F-48), &Green Fund (F-12) — alle WEF-Mainstreaming-Endnote-74-Nennungen bereits im Register.
  - **Claim-Querverweise:** F-50 → A8.43, A8.44, B1.2.

- **2026-06-12 — v0.4:** Einzel-Intake Bregal Sphere (Websearch/Website).
  - **Neu (1):** F-51 Bregal Sphere Nature (natural capital / nature-based Carbon-Removal-Strategie unter Bregal Investments; $500M Deployment-Ambition via Imperative-Partnerschaft 10.03.2026; PUR-Akquise 2022; Conservation International Impact Advisor). Revenue_case/contract/institutional, status needs_review (nur Website + PR). Vorher nur als beiläufige Counterparty 'Bregal Priority Access' im Register.
  - **Claim-Querverweise:** F-51 → A8.x (Institutional/Private Capital Allocation). Profil-Nachbarn F-06 (CAM), F-12 (Mombak).

- **2026-06-16 — v0.6:** Einzel-Intake Ardian Averrhoa NBS (LinkedIn-Post René + Websearch/PR-Verifikation).
  - **Neu (1):** F-52 Ardian Averrhoa Nature-Based Solutions Fund (Art. 9 SFDR; 1. Close €100M DFI-anchored EIB €50M/Proparco €20M/BII €10M + €100M SocGen-Anker Juni 2026; 15 Kohlenstoffsenken je 10–50k ha; Ziel 85 Mt CO₂/40 J; Developer aDryada; Ardian Infrastructure). Revenue_case/contract/blended, carbon_removal, status verified.
  - **Claim-Querverweise:** F-52 → A8.x (Institutional/Private Capital Allocation), B3 (CDR vor NbS), B11 (DFI-Anker → institutionelles Crowding-in).

- **2026-07-03 — v1.7:** Climate Finance Lab Portfolio-Scan (96 Ideas, 8 Seiten climatefinancelab.org/ideas). Tier-A-Shortlist (16 AFOLU/Forestry/Biodiversity-getaggte Kandidaten) recherchiert + Recency-Check (Existenz ≠ nur Website/PR — braucht unabhängige Drittquelle UND Aktualitätssignal letzte 12 Monate).
  - **Neu (3):** F-98 Mitsiry Biodiversity and Climate Fund (Madagaskar, $50M Ziel, DFCD/WWF-NL bestätigt), F-99 The Fund for Nature (CrossBoundary, $100M Ziel, Subsahara-Afrika, Carbon/SAFO-Anker), F-100 Responsible Commodities Facility (Brasilien Cerrado, GCF $85M März 2026, am stärksten verifiziert).
  - **Geprüft, NICHT aufgenommen:** The Landbanking Group (identisch mit bekannter UK/DE-Entität, keine separate Afrika-Fund — René-Kenntnis: faktisch keine aktive Belegschaft mehr, trotz gepflegter Außendarstellung) [**KORRIGIERT 2026-07-16 → siehe unten, jetzt aufgenommen als F-122**], Smallholder Forestry Vehicle/Komaza (Trägerfirma seit Nov 2023 in Insolvenzverwaltung, Kenia-Arbeitsgericht + FMO + Kiva bestätigen Wind-down — Website/LinkedIn wirken noch aktiv, sind es aber nicht), TerraFund/Rural Prosperity Bond (Namens-Dublette von TerraFund for AFR100, kein separates Vehikel), Catalyst Fund (Fehlklassifikation — ist Fintech/Climate-Tech-VC von BFA Global, keine AFOLU-Substanz).
  - **Offen (9, needs_review, Recency-Check ausstehend):** IMPAQTO Amazon Andes Fund, The Natural Investments Platform, Structured Finance for Nature, Amazon Food&Forest Bioeconomy Financing Initiative, GROVE Forestry Smart Ledger, RISCO, Caaporã Socio-Climate Benefits Fund, Blue Energy Mechanism, Tunza Fund.
  - **Lessons-Learned:** Existenz-Prüfbar erst mit unabhängiger Drittquelle (DFI-Projektseite, Finanzpresse, Gerichts-/Aufsichtsregister) UND Aktualitätssignal (LinkedIn-Aktivität, News/Stellenausschreibungen letzte 12 Monate) — reine Sponsor-Website/Medium-Spotlight/PR reicht nicht, kann tote Firmen als aktiv erscheinen lassen (Landbanking, Komaza).
  - **Zweite Runde (restliche 9 Tier-A, Recency-Check):** F-101 IMPAQTO Amazon Andes Fund, F-103 Amazon Food&Forest Bioeconomy Financing Initiative, F-105 Tunza Fund → verified. F-102 Natural Investments Platform (Cashflow-Mechanismus unklar), F-104 Caaporã (Namens-/Vehikel-Identität ungeklärt), F-106 Structured Finance for Nature (Sponsor aktiv, Vehikel ohne frische Meldung), F-107 RISCO (Sponsor aktiv, Vehikel seit >5 Jahren ohne dokumentierten Fortschritt) → needs_review.
  - **Zweiter Insolvenz-/Dead-Vehicle-Fund:** Blue Energy Mechanism (Cloud Forest Blue Energy Mechanism) — Nordic Development Fund listet Projekt in eigener Datenbank explizit als "closed" (2018-2020), Partner haben sich "mutually agreed to not proceed further" geeinigt nach gescheiterten Pilotenverhandlungen (Colombia, ENEL/AES-Wasserkraft). Lab-eigene Portfolio-Seite zeigt weiterhin unveränderte 2017er-Zukunftsprojektionen bis 2026 — nicht aktualisiert. **Nicht ins Register aufgenommen.**
  - **Weiterer Ausschluss:** GROVE Forestry Smart Ledger (FSL) — Sponsor Global Mangrove Trust eindeutig aktiv (Marex/Energy-Risk-Award, Global Mangrove Alliance), aber das spezifische Blockchain-Ledger-Vehikel (GRO-Coin) stammt aus dem 2020-Lab-Zyklus und taucht seither in keiner Sponsor-Kommunikation mehr auf — wirkt wie ein nie über die Konzeptphase hinausgekommener Vorschlag, überholt durch GMTs tatsächliches aktuelles Modell (Easements + GearBank). **Nicht ins Register aufgenommen, kein Stub-Eintrag.**
  - **Ridge (ridge.global) geprüft — NICHT aufgenommen:** Securitization-/Strukturierungs-Plattform (natürliche Assets → ISIN-gelistete regulierte Finanzprodukte, Bankvertrieb). Rolle 1 (Operator/Intermediär, Markt-Infrastruktur), kein Fund. Nur Website-Selbstangaben (4 ISIN-Produkte, 3 Vertriebspartner, €230M Pipeline) → Kandidat/needs_review-Niveau. Entscheidung über Aufnahme bei René.

- **2026-07-16 — v1.15:** Intake aus zwei PDFs (Landbanking 'Nature Equity', WWF BNS/DFCD) + z-eco-Recherche + Scope-Kritik-Bearbeitung. Analyse: [[2026-07-16_Analysis_Scope-Intake_z-eco_NatureEquity_WWF-BNS]]; Placement-Regeln: [[../Concepts/field-guide-scope-and-placement]]. Direkt in Notion angelegt (alle `needs_review`, Sync ins yaml offen):
  - **Neu in Funds-Tabelle (2), yaml-Einträge angelegt:** F-121 WWF France Nature Impact (NGO-PES-Fonds, €40M/10J, ORE-Verträge, mécénat; quadrant protection, anchor contract, `bio_onground`) · F-122 The Landbanking Group — Nature Equity/landler.io (proposed asset class / NatCap-Accounting-Plattform; quadrant unclear, anchor contract, `value-without-payer`-Archetyp neben F-93 IEG). (Notion-Fund-IDs entsprechend F-121/F-122 — frühere Vergabe F-108/F-109 kollidierte mit Rebalance Earth/TNAT, korrigiert.)
  - **KORREKTUR zu 2026-07-03:** Landbanking war als „faktisch keine aktive Belegschaft mehr" ausgeschlossen. Web-Recherche 2026-07-16 widerlegt das: Seed $11M (Okt 2023, BonVenture + André Hoffmann), Folgerunde €4,75M (2025, ClimaNow/Kara Impact), landler.io live, >2M ha / >30 Kunden. Auf Renés Anweisung als aktiver Teilnehmer aufgenommen (F-122). Lessons-Learned von 2026-07-03 (Existenz braucht Aktualitätssignal) bleibt gültig — hier war das negative Signal veraltet.
  - **Neu: Enabler-Board (eigene Notion-DB, Rolle-0-Layer, Regimes & Payment Mechanisms).** IDs am `enabler_markets_register` ausgerichtet: E-01–E-11 aus dem Register nach Notion gespiegelt (EU ETS, UK BNG, DE Ökopunkte, US Wetland Banking, Paris Art. 6, EU CRCF, US OPA/NRDA, Costa Rica PES, Ecuador Socio Bosque, E-10 France Crédits Biodiversité, E-11 EU Carbon Farming Performance Certs). Neu ergänzt E-12 MoorFutures · E-13 Waldaktie · E-14 Streuobstgenussschein · E-15 HeckenScheck (z-eco / Kompetenzzentrum Ökowertpapiere MV). Grund: PES/public/retail-Schemes sind Rolle 0, gehören nicht in die Funds-Tabelle (Placement-Regel, [[../Concepts/field-guide-scope-and-placement]]).
  - **Geprüft, NICHT als Funds-Zeile:** DFCD, Climate Investor 2, BRED Sustainability Bond (Development-Finance-Fazilitäten, nature-adjazent; die naturbezogenen Kinder MBCF F-98 / RCF F-100 stehen bereits). WWF 'Crédits du Vivant' (separates neues WWF-FR-Programm) — später prüfen.
  - **Scope-Kommentar bearbeitet:** Antwort-Draft [[Reply — Field Guide Scope Comment]] (in 000_Inbox/011_FeedbackHank/, voice-checked). Struktur-Follow-ups: Enabler-Board gebaut ✅, Developer-View gebaut ✅, Guide-Seite umbenannt ✅.

- **2026-06-18 — v0.7:** Batch-Intake EU B&B Platform 'Business Models and Investments for Nature' (Summary 2nd Ed., April 2026, igo/EU-Commission Finance Workstream) via 01_New-Reports-Batch.
  - **Neu (6):** F-53 ASR Dutch Farmland Fund (€2,4 Mrd. NAV, farmland, revenue_case/contract/institutional), F-54 BNP Paribas AM Environmental Solutions Fund (~€85M UCITS listed equity, label_screen/voluntary), F-55 SLM Silva Fund I+II (€30M→€150M, CCF-Forestry, EIB-backed, IRR 10,29%, blended), F-56 Tornator Forestry Green Bond (€350M/1,25%/6J + €300M/3,750%/7J Okt 2024, Mirova-Investor, instrument), F-57 Astanor (€800M Agrifood-PE, contract/institutional), F-58 La Société Forestière/Seeds Invest (Forestry + Carbon/Nature Credits/PES Revenue-Stacking, blended, status needs_review da AUM unklar).
  - **Nicht angelegt (3):** Triodos Wyre River SLL (£850k), EBRD Chisinau River Bic (€20M), Caisse des Dépôts Branche-de-Croix (€8M) — Projekt-Level-Loans/SLLs ohne Fondsstruktur → in Claims B11.14/B7 als public-first/blended dokumentiert.
  - **Claim-Querverweise:** F-53–F-58 → A8.46 (Institutional Allocation / Return-Profile); F-55/F-58 → B11.14 (Public-Anker), A7 (Real-Asset-Yield); F-58 → A3.21 (Revenue-Stacking), B6 (Nature Credits forthcoming).
  - **Stock-Typ-Disziplin:** F-56 zwei distinkte Tornator-Emissionen getrennt gehalten (Featured €350M vs Okt-2024 €300M); F-53/F-54/F-57 als AUM/NAV gekennzeichnet, kein Zielvolumen-Mix.

- **2026-06-18 — v0.8:** Einzel-Check zweier von René verlinkter Fonds (Ardian, New Forests).
  - **F-52 Ardian Averrhoa NBS — angereichert (kein Konflikt):** Carbon-Herald-Quelle (COP30, 12.11.2025) bestätigt bestehende DFI-Splits (EIB €50M/Proparco €20M/BII €10M → €100M Ende 2025) und ergänzt Deployment-Ambition €1,5 Mrd./$1,7 Mrd. (v.a. EMDE, Pipeline LatAm/Afrika/Asien). Stock-Typen getrennt gehalten (First Close ≠ Deployment).
  - **Neu (1): F-59 New Forests Global Landscape Opportunities (GLO)** (A$1 Mrd./$707M Ziel, global, Launch 15.06.2026, ESG Today). ABGRENZUNG: NICHT identisch mit F-48 (New Forests ANZ Landscapes & Forestry Fund, A$600M, regional) — separates, globales Vehikel desselben Managers. revenue_case/contract/institutional, mixed, status verified.
  - **Claim-Querverweise:** F-59 → A8 (Institutional Allocation), A7 (Nature-as-Asset). Profil-Cluster Timberland F-37/F-46/F-47/F-48/F-50.

- **2026-06-18 — v0.9:** Einzel-Intake Livelihoods Carbon Fund 4 (René-Link, PR-Verifikation).
  - **Neu (1): F-60 Livelihoods Carbon Fund 4 (LCF4)** (Initial Raise €124M / Ziel €150M, Launch 18.06.2026, 25-J-Commitment, 8 Corporate-Anker, Ziel 7–10 Mt CO₂/25 J). revenue_case/contract/corporate, carbon_removal, status verified. ABGRENZUNG zu F-29 (LCF3, €100M): separates, größeres Vehikel mit erweitertem Anker-Kreis (McCain/MCB/Schneider Electric/Voyageurs du Monde neu).
  - **Claim-Querverweise:** F-60 → A3 (Multi-Year-Corporate-Offtake), B5 (Anchor-Buyer/Buyers'-Club), A6/B10 (NbS + Community/Resilience), B3 (NbS vs Engineered CDR). Profil-Nachbar F-29.

- **2026-06-22 — v1.0:** Intake Forest Trends Ecosystem Marketplace / TNC NatureVest — 'Gaining Ground: State of Private Investment in Nature 2026' (Juni 2026, ngo_advocacy, 78 S., 681 Transaktionen). Plus von René angeforderte MEAG-Aufnahme.
  - **Neu (2):** F-61 MEAG Sustainable Forestry Equity Fund (Munich Re/ERGO In-House-AM; Timberland-RAIF Luxemburg, Debüt Pacific Northwest 5.250 ha; US 60–80%/AUS+NZ; revenue_case/contract/institutional, timber_agri_yield; medium/needs_review — keine Fonds-AUM belegt). F-62 Stafford Capital Partners (LatAm-Timberland-Allokator, im Report neben BTG/Nuveen/Campbell genannt; revenue_case/contract/institutional; low/STUB — nur Namensnennung).
  - **Angereichert (1):** F-37 BTG Pactual TIG — Quelle ergänzt (Report: 'the central operator' im LatAm-Timberland-Markt), updated 2026-06-22. Kein Konflikt.
  - **Geprüft, kein Eintrag:** Nuveen (F-27) und Campbell Global/JPM (F-46) im Report bestätigt (LatAm-Timberland) — keine neuen Datenpunkte, kein Update. Supply-chain-Corporates (Tyson/JBS/Agrosuper/Cooke) = Käufer/Akquisiteure, keine Funds → kein Eintrag.
  - **Report-Befund stützt das Mapping:** Kapital konzentriert sich in revenue_case (Sustainable Agriculture $32,8 Mrd = >½ Dekade; Forestry); Biodiversitäts-/Nature-Credit-Revenue fast nur in Compliance-Märkten; Blue/Protection-Deals >$100M durchweg MDB/DFI-getragen. Claims im market_claims_register (A8.47/A8.48/A7.56/A6.48/A3.26/B11.15/B3.11).

- **2026-06-22 — v1.1:** Einzel-Check Triodos NbS-Fonds (René-Anfrage: Triodos im Register?). Vorher nur Triodos Wyre River SLL als 'nicht angelegt' geloggt (Projekt-Loan, v0.7) — die eigentlichen Triodos-NbS-Fondsvehikel fehlten.
  - **Neu (2):** F-63 Value Nature Fund I (Triodos IM + Fondaction; €300M Ziel/US$351M, C$25M Fondaction-Anker, Launch 13.04.2026; Regen-Ag + closer-to-nature Forestry, Europa/Kanada/USA; revenue_case/contract/institutional, timber_agri_yield, Art. 9 SFDR; status verified). F-65 Triodos Nature-Based Solutions Impact Platform/NBSIP (Emerging Markets Afrika/Indien/LatAm, blended/DFI-anchored; Größe/Close nicht belegt; revenue_case/contract/blended, mixed; status needs_review).
  - **ABGRENZUNG:** F-63 = Developed-Markets-Leg, F-65 = Emerging-Markets-Leg desselben Zwei-Fonds-NbS-Vorstoßes von Triodos IM. Beide unter Triodos Bank €500M-NbS-bis-2030-Commitment (Integrated Climate & Nature Strategy, 04.12.2025). Das €500M-Bank-Commitment selbst ist KEIN Fund (Bank-Finanzierungsziel) → kein eigener Eintrag.
  - **Claim-Querverweise:** F-63 → A8 (Institutional Allocation), A7 (Nature-as-Asset: Inflation-Hedge); F-65 → A8, B11 (DFI-Anker → Crowding-in, analog F-52 Ardian). Profil-Cluster Farmland/Natural-Capital F-04/F-53/F-59.
  - **Stock-Typ-Disziplin:** F-63 als Target Size + Anchor Commitment gekennzeichnet (kein Close belegt); F-65 als angekündigt ohne Zahl. €250M-Kombi-Ziel als ältere/weichere Angabe markiert, nicht mit F-63s €300M vermischt.

- **2026-06-25 — v1.2: Tiefen-Recherche alle Quadranten (René-Anfrage), +14 Einträge (F-73–F-86), gesamt 84.**
  - **Protection (8→17):** Debt-for-Nature-Welle komplettiert — F-73 Gabon, F-74 Barbados, F-75 Seychelles (Pionier 2016), F-76 Bahamas (2024), F-77 El Salvador ($1B, größter weltweit, Freshwater/Lempa), F-78 Cabo Verde (needs_review). Plus Conservation-Trust-Fund-Pol: F-79 Legacy Landscapes Fund (Endowment) und F-80 Enduring Earth / Project Finance for Permanence (härtester Protection-Anker: Single-Close + Sovereign-Commitment, ~231M ha).
  - **Underwritable (8→10):** F-81 Westervelt (US, corporate-owned Mitigation Banker), F-82 Wild Capital (UK Nutrient Neutrality = zweiter UK-Compliance-Markt neben BNG).
  - **Revenue (47→50):** F-83 rePLANET (Wallacea voluntary Biodiversity Credits, bio_onground — Biodiversität IST das Produkt, aber freiwillig), F-84 Foresight Natural Capital (UK/EU, Pensionsfonds, BNG+Forestry+Peatland), F-85 Just Climate (Generation IM, NCS, ~$375M).
  - **Adjacent (neu):** F-86 Kering Regenerative Fund for Nature + LVMH ACT — Luxus-Patronage als Beleg für 'Cultural/Reputational Flow' (Hank-Walk Flow-Kapitel). Kein investierbares Vehikel; Payer-Typ Marke-zahlt-für-Zugehörigkeit. Offene Anker-Frage: Reputations-Stake härter als Goodwill?
  - **Geprüft, bewusst NICHT angelegt:** Schroders Greencoat (= Renewables-Infra, kein NatCap), abrdn (kein klares NatCap-Vehikel), Côte d'Ivoire Swap (Debt-for-Development/Bildung, kein Nature). Savimbo/CreditNature/Wilderlands (voluntary Bio-Credit-Peers zu F-83) als Cluster bei F-83 vermerkt, kein Einzeleintrag.

- **2026-06-26 — v1.3:** Einzel-Intake aus Inbox 015_Markets (Hank-Quellenscan 'Who Pays to Keep Nature Alive', René-Freigabe).
  - **Neu (1): F-94 GreenTrees — Mississippi Alluvial Valley ARR (Climate Impact Partners Offtake)** (1-Mio-CRU-Einzeldeal 2026 für ungenannten Fortune-Global-500-Käufer, ~2,5 Mt kumuliert seit 2020; erste ICVCM-CCP-approved Reforestation-Credits; half-issued/half-verified-Struktur als Cashflow-Timing-Lösung). revenue_case/voluntary/corporate, carbon_removal, operator, status verified. Profil analog F-12 Mombak (US/ARR statt Amazonas).
  - **Geprüft, kein Eintrag:** Climate Impact Partners = Intermediär/Portfolio-Manager (Käufer-Aggregator), kein Fund → als Quelle/Counterparty bei F-94 vermerkt. Rowan-'most-hyped-least-investable' (Inbox) = Analyse ohne Vehikel; Bloom $6,72M / NC-Report £3,15T / SBTi V2.0 / Sovereign-Debt = bereits in Claims-Register verarbeitet (kein neues Vehikel).
  - **Claim-Querverweise:** F-94 → A3.25/A3.26 (Corporate Forward Offtake / Income-Stacking), A4.x (Integrity-Anker ICVCM-CCP). Cross-ref market_claims_register v5.7 (A1.47, ES-45).

- **2026-06-30 — v1.5:** Web-Recherche „Carbon zahlt für biodiverse Plots" (René-Anfrage, Hank-Walk NI-43-Revision). Breite Suche nach Projekten/Funds, wo Biodiversität näher an „das bezahlte Ding" rückt.
  - **Neu (1): F-97 Chestnut Carbon** (US-Südosten, native Afforestation auf marginalem Farmland, Kimmeridge-backed; Microsoft >7 Mt/25 J.; erstes US-Projekt mit FSC Verified Impact for Biodiversity Conservation, Feb 2026). revenue_case/contract/institutional, carbon_removal, operator, status verified. Stärkster Beleg für „Carbon zahlt für biodiversen Wald" — Biodiversität verifiziert + Premium-bepreist, bleibt aber Passagier auf der Tonne (Tip, nicht Bill).
  - **Geprüft, bereits vorhanden (kein Doppeleintrag):** F-37 BTG Pactual TIG Reforestation Strategy ($1,24B Close, Microsoft 8M/2043 + Meta 1,3M/2038, VM0047-Erstausgabe — alle Session-Fakten bereits erfasst, updated 2026-06-22). F-69 Terrasos (Colombia Habitat Banks, mandate-Anker = Bio-Credit mit Regel-Payer). F-83 rePLANET/Wallacea (voluntary Bio-Credits). F-94 GreenTrees (US-ARR).
  - **Geprüft, NICHT angelegt (Developer-Cluster, Kandidaten für René):** Mombak-Peers Mast Reforestation, Land Life, Terraformation, Miombo Restoration Alliance (native-species ARR-Developer, je Einzelprojekte); Catona Climate (bereits als Funder bei F-24 Nature Re vermerkt). Bei Bedarf als Einzeleinträge promotebar.
  - **Befund stützt das Mapping:** Drei Wege, auf denen Biodiversität echtes Geld zieht — (1) verifizierter Premium auf Carbon-Tonne (F-12/F-94/F-97, ~30% CCB-Aufschlag laut Sylvera), (2) Kompensationsregel macht Käufer (F-69 Terrasos, UK BNG via F-44/F-66/F-67), (3) eigenständiger voluntary Bio-Credit, $5-10 und winzig (F-83 + Cluster Savimbo/CreditNature/Wilderlands). In (1) und (2) ist der Payer hergestellt; der eigenständige marktpreisige Bio-Kunde fehlt weiter. KORREKTUR (René-Check): Biodiversitäts-Premium ist KEIN offener Kandidat — bereits formalisiert als A5.16 (CCB +30% Premium, confidence high, Deloitte/TNC) und nuanciert A5.31 (Premiums decken Integrity-Kosten nicht, Forest Trends VCM 2025) im A5-Bifurkations-Cluster. Sylvera ~30% = unabhängige Re-Bestätigung von A5.16. F-97 als Vehikel-Beleg zu A5.16 verlinkt. Weitere relevante: A6.45 (Bio-Credit: Indigenous-Integrity ohne Premium), A4.19 (Access vs Premiums), A7.40 (3-Tier).

- **2026-07-08 — v1.8:** Nachzug aus Notion Field Guide Publish-Session (Hank Companion Piece).
  - **Neu (1): F-108 Rebalance Earth (RE Darwin Fund)** (UK, £150M Ziel, nature-as-a-service/Catchments, Pensionsfonds als Ziel-LPs, erstes Investment Great Yellow März 2026; kein First Close belegt). revenue_case/contract/institutional, mixed, verified/medium. In Notion Field Guide als Stage: Raising publiziert.
  - **Geprüft, NICHT angelegt: Conservation Capital** — Arranger/Pipeline-Builder ohne eigenes Vehikel (Produkt = Deal/Advisory-Fee, kein Claim auf Natur-Cashflow). Steht als Caveat-Kategorie auf der Field-Guide-Page; Register-Eintrag erst, wenn ein Vehikel closed.
  - **Kontext:** Notion-DB "Hank's Field Guide to Nature Funds & Instruments" trägt seit 2026-07-08 zusätzlich Vehicle-, Who-pays- und Stage-Selects (Live/Raising/Concept: 75/9/3 von 87 publizierten) plus "In one sentence"-Spalte; Stage-Recherche siehe Session-Notes in Who-Pays-Fund-Table_LinkedIn-Post-and-Notion-Intro.md (v2/v3-Notes).

- **2026-07-10 — v1.9:** Intake aus Inbox 015_Markets/july (July-Scan, René-Freigabe). Siehe `_Intake/2026-07-10-inbox-015-markets-july-scan.md`.
  - **Neu (6):** F-109 Tasmania Natural Asset Trust ($142M Aviva/CEFC/Gresham House; Afforestation+Wetland+ACCU, blended, distinkt vom Aviva Carbon Removal Fund). F-110 Ecobank Nature Bond ($450M, erste ICMA-designated Commercial-Bank Nature Bond, Afrika; instrument/label_screen). F-111 IDB Invest Swiss-Franc Blue Bond (CHF 100M, erster CHF-Supranational-Bond in CH, Water/Marine LatAm; instrument/label_screen; öffnet Swiss Investor-Base). F-112 Mere Plantations Sustainable Teak Forestry Fund I ($115M, LSE DMI; low/needs_review — ~14,7% Firmenangabe, Simone-Return-Gap-Caveat). F-113 QBE Buyers Club/Boothby Wildland (Corporate-Co-Investment 50 J. in benanntes Land; contract/corporate, mismatch:no — Private-Contract-Anker/Build-Sleeve-Exemplar der Hank-Arc). F-114 ProFloresta+ Petrobras/BNDES Auktion (5M Amazon-Restoration-Credits @ $55,33/$55,76/$73,82; sovereign/public, Public-Offtake+concessional Debt; Preis-Benchmark A3/A5).
  - **Geprüft, bereits im Register (kein Eintrag):** Amazon/WB Spekboom $120M Outcome Bond (A4.18–A4.21, WB-SPEKBOOM), Livelihoods LCF4 (bereits F), Gaining Ground $14B (A8.47 etc.). Nature Premium #6/#7 = Sekundär-Bulletins über bereits erfasste Primärquellen.
  - **Claim-Querverweise:** F-109 → A8/B11 (blended crowding-in). F-113 → Hank-Arc HK-7/Corporate-as-Payer (2026-07-03), A3.26 (Income-Stacking). F-114 → A3/A5 (Preis/Integrity), Canandé (LatAm-De-Risking-Template). F-112 → Simone Layer-Matching (Concept-Note Structuring-Layer). Enabler-Neuzugänge E-10/E-11 im enabler_markets_register (France Crédits Biodiversité, EU Carbon Farming Performance Certificates).

- **2026-07-11 — v1.10:** Nachtrag (René-Anfrage). +1: F-115 Forest Resilience Bond (FRB) / Blue Forest — Beneficiary-pays-Archetyp (Nutznießer = Wasser-/Stromversorger, Landwirte zahlen für Wildfire-/Watershed-Resilienz; Yuba I 2018 erste Emission; Skalierung via FRB Catalyst Facility). revenue_case/contract/blended, instrument, verified/high. Enges Analog zu F-108 Rebalance Earth. Im July-Scan zunächst nur als Referenz-Instrument vermerkt, jetzt als voller Eintrag nachgezogen + parallel in Notion Field Guide angelegt. Cross-ref A7 (Nature-as-Infrastructure/beneficiary-pays), B11.

- **2026-07-11 — v1.11:** Nachtrag Blue-Forest-Cluster (René-Anfrage). +2: F-116 FRB Catalyst Facility (pooled investment vehicle, ≥$50M, Portfolio von FRBs, OR/CA/WA; Fund-Wrapper von F-115; revenue_case/contract/blended, fund, verified/high — hoher Hank-Fit) und F-117 Blue Forest Asset Management/BFAM (AM-Arm, Forestry-Value-Chain-Investing, beherbergt CWIF; revenue_case/contract/institutional, fund/timber_agri_yield, needs_review/medium — schwächerer Hank-Fit, Supply-/System-Capacity-Layer). CWIF (California Wildfire Innovation Fund) als Sub-Strategie in F-117 vermerkt, eigener Eintrag erst bei belastbaren Fakten. Beide parallel in Notion Field Guide. Cross-ref F-115, F-108.

- **2026-07-12 — v1.12:** Carbon-Verifizierung F-115 (René-Anfrage, Kontext Projekt Nature Resilience Fund UK / Thompson). Präzisierung der F-115-Notiz: FRB monetarisiert Carbon BEWUSST NICHT — Investoren bevorzugten fixe avoided-cost-Rückzahlungen statt volatiler Carbon-Credit-Returns; Revenue = Beneficiary-Zahlungen + Federal/State-Milestones + Timber (USFS Master Stewardship Agreement). Kein Statuswechsel (bleibt verified/high), reine Revenue-Struktur-Schärfung. Neue Cross-Ref: Projekt Nature Resilience Fund UK (200_Projects), das den FRB als Schicht-1-Archetyp gegen Thompsons Multi-Hazard+Env-Service-Modell hält. Verwandte Vehikel im Projektdoc erfasst (RE.bound Resilience Bond, DC Water Environmental Impact Bond) — Promotion zu eigenen F-Einträgen erst bei René-Freigabe/belastbaren Fakten.

- **2026-07-12 — v1.13:** +2 Einträge (René-Freigabe nach Recherche, Kontext Nature Resilience Fund UK / Thompson). **F-118 RE.bound Resilience Bond** (re:focus/Goldman/RMS/Swiss Re/Rockefeller, 2015; Cat-Bond+Project-Finance-Hybrid, 'resilience rebate' aus reduziertem Expected Loss; protect/contract/institutional, adjacent, verified/high). CAUTIONARY: NIE EMITTIERT — seit ~10 J. Blueprint, an Cat-Model-Attribution zu Natural Capital gescheitert. Strukturell nächster Verwandter zu Thompsons Insurance-Logik, aber als Negativ-Fall = Beleg für Verify-Blocker. **F-119 DC Water Environmental Impact Bond** ($25M, Sept 2016, erster EIB; Green Stormwater Infra, Pay-for-Success; revenue_case/contract/institutional, adjacent, verified/high). Outcome-Payment funktionierte nur symbolisch klein ($3,3M Risk-Share auf $25M) — Kernfinanzierung ruhte auf Ratepayer-Umsatz. Beide scope: adjacent (Resilienz-/Green-Infra, nature-adjacent). Zusatz: F-115-Notiz um GFI-Hive-Detail geschärft — FRB hat pay-for-performance geplant und VERWORFEN ('complexities of tying environmental outcomes to payment') = direkteste Evidenz für Thompson-Verify-Challenge. Beide zu Notion Field Guide (Stage: Concept für F-118 nie emittiert; Live/matured für F-119). Cross-ref F-115, F-108, A7, Projekt Nature Resilience Fund UK.

- **2026-07-12 — v1.14:** Verifizierung + Promotion (René-Research, Blue-Forest-/Mere-Cluster). **F-112 Mere Plantations** needs_review→verified: GOV.UK/FCDO (2026-06-03) bestätigt £85M Article-9-'dark green'-Fonds, erster auf LSE Private Markets (Launch-Client), Ghana-Forestry-Commission-Backer; Return ~14,7% bleibt Firmenangabe (confidence medium). **F-117 BFAM** needs_review→verified: registrierte AM-Subsidiary, managt CWIF. **+1 F-120 California Wildfire Innovation Fund (CWIF)**: erster Fund unter BFAM, $50M capitalized (Ziel $50–60M), 10J extendible Delaware LP; Anker CSAA Insurance $25M (2023) + California IBank $25M (2024, erster Climate Catalyst Commitment); deployt via FRBs + Wildfire-Tech (FYREBX/BurnBot); revenue_case/contract/blended, fund/mixed, verified/high. CWIF war in v1.10/v1.11 als promotebare Sub-Strategie vermerkt. Notion Field Guide: F-112/F-117 auf verified gesetzt + F-120 angelegt → Published-Count 94→97 (Live 82→84, Raising 9→10), Intro-Text + Published-View-Name entsprechend aktualisiert. Cross-ref F-115/F-116 (FRB/Catalyst), F-108.

- **2026-07-17 — v1.16:** Intake aus 2026-07-17-Scan (26 neue Inbox-Items, René-Freigabe Schritte 1-5). Siehe `_Intake/2026-07-17-inbox-015-markets-weekly-scan.md`. **+2: F-123 Mekong Earth Regeneration Fund (MERF)** (GCF-approbierter Blended-Finance-PE-Klimafonds, USD 50M GCF-Anker + USD 150M Ziel-Co-Investment @ 3:1-Leverage, Lower Mekong Regenerative Agriculture, Deutsche Bank/Mekong Capital) und **F-124 CapMan Natural Capital/Dasos European Forest Fund IV** (europäischer Timberland-Fonds, Finnland/Baltikum/Irland, Track-Record >10% net über 8 Vorgänger-Fonds, TNFD Early Adopter). **Enrichment:** F-02 Eurazeo (Erstinvestments Bioline/SMP, 20%-IRR-Ziel), F-37 BTG Pactual Reforestation ($1,24 Mrd. Close via Brandi-Artikel re-bestätigt — KORRIGIERT: scan-note nannte fälschlich F-63, tatsächlich F-37). Claim-Querverweise: F-123 → B7 (Blended Finance); F-124 → A1.22 (Timberland als 'bankable' Asset-Class laut Brandi). Enabler-Neuzugang E-16 Barclays SFF/TFF parallel im enabler_markets_register (v0.4). Cross-ref market_claims_register v6.4.

- **2026-07-17 — v1.17:** Hank-Follow-up zur Investor-Match-Day-Investorenliste (Carbon Capital Lab, aus 2026-07-17-Scan Item H6; René-Freigabe nach Websearch-Verifikation). Von 9 gelisteten Investoren waren F-95 Arbor Day, F-32 Rubicon Carbon, F-99 The Fund for Nature (CrossBoundary) bereits erfasst; Proparco bewusst kein eigener Eintrag (nur DFI-Co-Investor in anderen Fonds, kein eigenes Vehikel); Compeer Financial ausgeschlossen (Agrar-Kreditgenossenschaft, nur Referral-Fee auf Drittprogramme, kein Fundprodukt); Wild Assets ausgeschlossen (keine verifizierbare Existenz im Nature/Carbon-Kontext gefunden). **+3 neue Candidates (needs_review): F-125 Artemeter** (DRW-Holdings-Tochter, $250M-Investment-Beispiel via Imperative/Rubicon Carbon/Freepoint-PFA, confidence low — kein Gesamt-AUM verifiziert), **F-126 Terraset (Revolving Fund)** (Nonprofit CDR-Pre-Purchase, Schmidt-Family-Foundation-Anker, confidence medium — stärkste Evidenzlage der drei), **F-127 Bridges Outcomes Partnerships** (Bridges-Fund-Management-Tochter, Pay-for-Success/Outcomes-Kontrakte, $18M EIB-Beispiel-Fund, scope: adjacent da nicht nature-dediziert). Cross-ref F-32 (Artemeter), F-95/CAND-24 (Terraset), F-118/F-119 (Bridges Outcomes — Outcomes-Bond-Vergleichsfälle).
