---
title: Nature Enabler-Markets Register
version: 0.7
created: 2026-06-15
updated: 2026-08-21
type: register
scope: nature-markets
source_basis: "Ausgliederung aus nature_funds_register (Rolle-0-Trennung 2026-06-15). Klassifikation: Concepts/enabler-markets-vs-funds-classification.md"
---

# Nature Enabler-Markets Register

> **Rolle 0 der Markt-Klassifikation.** Hier leben die **Regime** — Regeln, Compliance-Märkte, Zertifizierungs- und Liability-Rahmen, die die *Obligation, den Payer oder die anerkannte Einheit erzeugen*. Sie sind **nicht investierbar**: man kann kein Geld reinstecken und Rendite erwarten. Sie definieren die Ecken der Anchor-Matrix, in denen Funds (→ `nature_funds_register.yaml.md`) dann operieren.

**Abgrenzung:** Ein Enabler *erzeugt* die Obligation/Einheit. Ein Operator (Rolle 1, z.B. Environment Bank) *nutzt* sie und baut ein Geschäft darauf. Ein Fund (Rolle 2) allokiert Kapital, gestützt auf den Anker. Ein Instrument (Rolle 3) ist ein einzelner Deal.

## Schema

| Feld | Werte |
|---|---|
| `regime_type` | mandate / compliance / liability / standard / certification / PES / sovereign |
| `market` | carbon / biodiversity / wetlands / multi |
| `anchor` | mandate / sovereign / liability / standard (analog Funds-Register) |
| `manufactures` | obligation / tradable_unit / payer / authorization (was erzeugt das Regime?) |
| `maturity` | consolidating / fragmenting / nascent (A9-Dimension) |
| `status` | established / live / emerging |
| `used_by` | Register-IDs der Operatoren/Funds/Instrumente, die diesen Anker nutzen |
| `confidence` | high / medium / low |

---

## Einträge

```yaml
enablers:
  - id: E-01
    name: EU Emissions Trading System (EU ETS)
    regime_type: compliance
    market: carbon
    anchor: mandate
    manufactures: [obligation, tradable_unit, payer]
    maturity: consolidating
    status: established
    jurisdiction: EU
    quadrant_role: "contractable — Cap erzeugt Käufer + Liability gleichzeitig"
    used_by: ["referenziert von Carbon-Funds als Compliance-Demand-Anker; kein Nature-Fund direkt"]
    hypotheses_ref: ["A9", "A5", "A10"]
    confidence: high
    sources:
      - "climate.ec.europa.eu/eu-action/eu-emissions-trading-system-eu-ets"
    updated: 2026-06-15
    note: "Referenz-Fall der contractable-Ecke (sell yes + charge yes). Markt-Wert hunderte Mrd. Kein Fund — die Regel selbst. Hank-Artikel: Gegenbeispiel zum freiwilligen Carbon-Markt."

  - id: E-02
    name: UK Biodiversity Net Gain (BNG)
    regime_type: mandate
    market: biodiversity
    anchor: mandate
    manufactures: [obligation, tradable_unit, payer]
    maturity: fragmenting
    status: live
    jurisdiction: England (UK)
    quadrant_role: "charge → contractable — Mandat (Environment Act 2021, 10% BNG seit Feb 2024) erzeugt Payer (Bauträger) + handelbare Biodiversity-Unit; 30-Jahres-Pflicht"
    used_by: ["F-44 Environment Bank (Operator)", "F-17 Oxygen Conservation (nahe)"]
    hypotheses_ref: ["A6", "A9"]
    confidence: high
    sources:
      - "gov.uk/guidance/understanding-biodiversity-net-gain"
      - "Toth 'Nature Finance in Action' 2026-05 (murky-Fall: frühe Liefermenge gering)"
    updated: 2026-06-15
    note: "DAS Regime hinter Environment Bank. NICHT selbst ein Fund — war auf der ersten Matrix fälschlich als Token gemischt. A6: eigenständige Biodiversitäts-Infrastruktur, lokal-äquivalent (nicht global-fungibel)."

  - id: E-03
    name: DE Eingriffsregelung / Ökokonto / Ökopunkte
    regime_type: mandate
    market: biodiversity
    anchor: mandate
    manufactures: [obligation, tradable_unit, payer]
    maturity: fragmenting
    status: established
    jurisdiction: Deutschland (16 Länder-Ökokonto-Verordnungen, kein bundeslandübergreifender Transfer)
    quadrant_role: "charge → contractable — BNatSchG §§13–15: Eingriffsverursacher muss kompensieren; Ökokonto bankt Maßnahmen vorab, Ökopunkte = handelbare Einheit"
    used_by: ["Flächenagenturen (z.B. Flächenagentur Baden-Württemberg) als Operatoren — noch kein eigener Register-Eintrag"]
    hypotheses_ref: ["A6", "A9"]
    confidence: medium
    sources:
      - "BNatSchG §§13–15 (Eingriffsregelung) — gesetzliche Grundlage, evergreen"
      - "Flächenagentur Baden-Württemberg GmbH — flaechenagentur-bw.de (abgerufen 2026-06-15)"
      - "oekopunktemarkt.de: Ökokonto-Verordnungen nach Bundesland (abgerufen 2026-06-15)"
      - "WebSearch 2026-06-15"
    updated: 2026-06-15
    note: "Umgezogen aus nature_funds_register F-64 (2026-06-15) — war dort fehlklassifiziert als Fund. Älteres, größeres Pendant zu UK BNG, aber 16-Länder-fragmentiert, kein nationaler Preis/Standard (A9: Biodiversitäts-Enabler fragmentieren). Mechanik rechtlich eindeutig; Marktvolumen national nicht erhoben → confidence medium."

  - id: E-04
    name: US Wetland Mitigation Banking (Clean Water Act §404)
    regime_type: mandate
    market: wetlands
    anchor: mandate
    manufactures: [obligation, tradable_unit, payer]
    maturity: established
    status: established
    jurisdiction: USA
    quadrant_role: "charge → contractable — CWA §404: Feuchtgebiets-Eingriffe müssen kompensiert werden; Credits aus vorab restaurierten Banks"
    used_by: ["US Mitigation Banker (Operatoren) — kein eigener Register-Eintrag"]
    hypotheses_ref: ["A6", "A9"]
    confidence: medium
    sources:
      - "epa.gov/cwa-404/mitigation-banks-under-cwa-section-404"
      - "Toth 'Nature Finance in Action' 2026-05 (good-Fall: ~$3 Mrd Credits/Jahr; nur bei starken Standards)"
    updated: 2026-06-15
    note: "Ältestes funktionierendes Habitat-Banking-Regime; Vorbild für UK BNG + DE Ökopunkte. Drittes mandate-Biodiversitäts-Regime im Cluster."

  - id: E-05
    name: Paris Agreement Article 6 (6.2 ITMOs / 6.4 PACM)
    regime_type: sovereign
    market: carbon
    anchor: sovereign
    manufactures: [tradable_unit, authorization]
    maturity: consolidating
    status: live
    jurisdiction: global (UNFCCC)
    quadrant_role: "contractable (enabler) — souveräne Autorisierung + corresponding adjustment hebt eine naturbasierte Tonne aus dem Voluntary-Limbo"
    used_by: ["Carbon-Funds/Developer als Compliance-/Souverän-Anker; Indonesia MoF Reg 6 (JREDD Art.6); Bahamas 6.2 Blue Carbon"]
    hypotheses_ref: ["A9", "A10", "B12"]
    confidence: high
    sources:
      - "UNFCCC: 'UN carbon market approves first-ever issuance under the Paris Agreement' (Feb 2026)"
      - "Source-Notes: Indonesia-MoF-Reg6 JREDD-Article6; Carbon/Hypotheses B5/B6/A3/A7"
    updated: 2026-06-15
    note: "PACM (6.4) seit Feb 2026 live — erste Credits (Clean-Cooking Myanmar → Korea). ≠ EU CRCF: Art. 6 = zwischenstaatlicher Transfer mit NDC-Anrechnung. A9: Carbon-Enabler konsolidieren."

  - id: E-06
    name: EU Carbon Removal & Carbon Farming Certification Framework (CRCF)
    regime_type: certification
    market: carbon
    anchor: standard
    manufactures: [tradable_unit]
    maturity: nascent
    status: emerging
    jurisdiction: EU
    quadrant_role: "contractable (enabler) — EU-interne Zertifizierung einer Removal-/Farming-Einheit (QU.A.L.ITY-Kriterien), zunächst freiwillig, Pfad in den ETS"
    used_by: ["Removal-Developer/Funds als Zertifizierungs-Anker; erste Transaktion März 2026 ClimeFi → BECCS Stockholm"]
    hypotheses_ref: ["B3", "A9", "A10"]
    confidence: high
    sources:
      - "Reg (EU) 2024/3012 (CRCF); Implementing Reg (EU) 2025/2358 (Nov 2025); Delegated Act (EU) 2026/285 (Feb 2026, DACCS/BioCCS/BCR)"
      - "Source-Note: 2026-04_EPRS_EU-CRCF-Permanent-Carbon-Removal-Certification (B3.8, ES-39)"
      - "WebSearch 2026-06-15"
      - "EU-Kommission — Vorschlag zur Integration von CDR in das EU ETS, 2026-07-17 (via Carbon Herald + Isometric-Analyse; Primärdokument nachzuziehen)"
    updated: 2026-08-14
    note: "≠ Art. 6: CRCF = EU-interne Zertifizierung, ETS-Integration ~Mitte 2026; Carbon-Farming-Methodik (Agroforst/Peatland/Afforestation) vor Sommer 2026. B3: CRCF bevorzugt bisher Engineered CDR (DACCS/BioCCS/BCR) → NbS/Biodiversität strukturell hinten. Öko-Institut: Integrität niedriger als PACM. Carbon, nicht Biodiversität — aber Carbon-Farming-Arm hat Nature-Overlap. ENRICHMENT 2026-08-14 (Intake 2026-08-14-Scan, René-Freigabe): Der von diesem Eintrag seit Juni erwartete ETS-Pfad ist am **2026-07-17** als Kommissionsvorschlag konkret geworden — die Kommission würde **250 Mt Removals zwischen 2031 und 2040** ankaufen, ansteigend auf **48 Mt/Jahr bis 2040**, Gesamtvolumen **~€50 Mrd.**; Gesetzgebung soll 2027 abgeschlossen sein, Verträge ab 2029, Lieferungen ab 2031. Zum Größenvergleich: die gesamte Removal-Industrie hat bis heute gut 1,6 Mt geliefert. **Initial qualifizieren nur BECCS und DAC; NbS sind als spätere Kandidaten benannt, ausdrücklich abhängig vom Permanenznachweis, mit Review 2034.** Damit ist die bislang qualitative B3-These ('CRCF bevorzugt Engineered CDR, NbS strukturell hinten') erstmals **datiert und beziffert**: NbS bleiben mindestens bis 2034 aus der größten geplanten Compliance-Nachfragequelle für Removals ausgeschlossen. HÄRTEGRAD: mittel — Kommissionsvorschlag (kein verabschiedeter Rechtsakt), Zahlen über zwei Sekundärquellen (Carbon Herald, Isometric) konsistent; Primärdokument der Kommission nachzuziehen, dann auf high. Cross-ref market_claims_register A2.58 (paralleler Claim), B3.12/A2.53 (Article-6-Flexibilität in EU-2040), ES-44."

  - id: E-07
    name: US Oil Pollution Act / Natural Resource Damage Assessment (NRDA)
    regime_type: liability
    market: multi
    anchor: liability
    manufactures: [obligation, payer]
    maturity: established
    status: established
    jurisdiction: USA
    quadrant_role: "liability (sell no · charge yes) — wer die Ressource schädigt, zahlt die Wiederherstellung; gibt dem Schaden eine Adresse"
    used_by: ["kein Fund — Gerichte/Treasuries; Hank-Artikel Referenzfall"]
    hypotheses_ref: ["A1"]
    confidence: high
    sources:
      - "justice.gov/enrd/deepwater-horizon ($8,1 Mrd Natural Resource Damages)"
    updated: 2026-06-15
    note: "Reinster liability-Anker: Deepwater Horizon bepreiste den Golf-Schaden. Zeigt die charge-Seite, wo kein Produkt verkauft, aber Schaden adressiert wird. A1: charge-Seite = die größere, vernachlässigte Zahl (33:1)."

  - id: E-08
    name: Costa Rica National PES Program
    regime_type: PES
    market: biodiversity
    anchor: sovereign
    manufactures: [payer]
    maturity: established
    status: established
    jurisdiction: Costa Rica
    quadrant_role: "protection (sell no · charge no) — Staat zahlt Landeigner für Walderhalt; Payer = Staatsbudget"
    used_by: ["kein Fund — staatliches Programm"]
    hypotheses_ref: ["B11"]
    confidence: high
    sources:
      - "Toth 'Nature Finance in Action' 2026-05 (good-Fall; $30–75/ha/Jahr; seit 1990ern)"
    updated: 2026-06-15
    note: "PES = Enabler + Payer in einem (der Staat). B11: public-finance-first — genau hier trägt öffentliches Geld, weil privates Kapital sich nicht selbst katalysiert."

  - id: E-09
    name: Ecuador Socio Bosque Program
    regime_type: PES
    market: biodiversity
    anchor: sovereign
    manufactures: [payer]
    maturity: established
    status: established
    jurisdiction: Ecuador
    quadrant_role: "protection — Staat zahlt für Walderhalt; bricht bei Budget-Stopp"
    used_by: ["kein Fund — staatliches Programm; TMA/Jama-Coaque war eingeschrieben (Toth)"]
    hypotheses_ref: ["B11"]
    confidence: high
    sources:
      - "Toth 'Nature Finance in Action' 2026-05 (murky-Fall: Zahlungs-Aussetzung bei Budget-Stopp → Erhalt brach in Hochdruck-Gebieten)"
    updated: 2026-06-15
    note: "Kronzeuge gegen schwache Anker: PES funktioniert nur, solange der Souverän zahlt. Konsequenz-Mechanismus fehlt. Direkt relevant für Canandé/Ecuador-Multi-Revenue-Design."

  - id: E-10
    name: France Crédits Biodiversité (ex-SNCRR)
    regime_type: compliance
    market: biodiversity
    anchor: mandate
    manufactures: [tradable_unit, obligation]
    maturity: nascent
    status: live
    jurisdiction: France
    quadrant_role: "rule-made — brückt regulatorische Kompensation (avoid-reduce-offset) UND freiwillige Corporate-Beiträge für net biodiversity gain; jede Site staatlich approved, min. 30 J."
    used_by: ["3 sites staatlich genehmigt Stand Mai 2026 (Cossure 2020, Cros du Mouton Juni 2024, Abbaye de Valmagne Juli 2024); insgesamt ~870 Crédits (UCRR), >Hälfte bereits verkauft/reserviert; 4 weitere Anträge für 2026 erwartet, 'mehrere Dutzend' Sites in Vorbereitung; SNB2030-Ziel ~10 Sites bis 2027; kein Fund-Register-Eintrag (market_role: enabler, kein Kapitalvehikel)"]
    hypotheses_ref: ["A6", "A9", "B7"]
    confidence: high
    sources:
      - "The Biodiversity Footprint Intelligence Company (BioInt) — LinkedIn 2026-07 (offizielle Karte; Umbenennung SNCRR→'France Crédits Biodiversité' Mai 2026; Loi Industrie Verte 2023, operativ seit Nov 2024; Ziel 30 sites/€15M voluntary bis 2030)"
      - "CGDD-DGALN (Gaubert/Hardelin/Voia) — 'France Crédits Biodiversité' Guide, Juni 2026 (ecologie.gouv.fr) — PRIMÄRQUELLE jetzt vollständig ausgewertet 2026-07-13 (vorher nur via BioInt-Kommentar bekannt), siehe market_claims_register A9.25 und market_source_register CGDD-DGALN-FRANCE-CREDITS-BIODIVERSITE-2026-06"
    updated: 2026-07-13
    note: "Intake Inbox 015_Markets/july 2026-07-10, Primärquelle nachgetragen 2026-07-13. Erster benannter, staatlich-approved Biodiversitäts-Compliance-/Contribution-Hybrid in Europa — Datenpunkt gegen die 'Biodiversitäts-Enabler fragmentieren'-Befund (A9) UND direkter Test der Hank-Beobachtung 'rule-made wächst, aber demand-thin' (BioInt selbst: 'Whether voluntary demand will follow is the key question'). Caveat: 'biodiversity credits'-Label deckt sehr heterogene Einheiten/Metriken je Site. Relevant für Viva Biodiversity (BCS-Counterparty-Positionierung) und ENS. KORREKTUR 2026-07-13: vorheriger Eintrag nannte '~750 ha (Cossure 357 ha)' — Primärquelle spricht durchgängig von CRÉDITS/UCRR (Stückzahl), nicht Hektar-Summen; kein Widerspruch zwischen Quellen, sondern Einheiten-Klärung anhand der jetzt verfügbaren Primärquelle, used_by entsprechend korrigiert. Zusatzbefund Primärquelle: Frankreich ist 1 von nur 4 Ländern weltweit (mit Kolumbien, Indien, Südafrika) mit einem Dual-Purpose-Regime (Compliance + Voluntary im selben Site) — IAPB-Referenz 'Learnings from Government-Led Approaches to Nature Credit Markets' (2025)."

  - id: E-11
    name: EU Carbon Farming Performance Certificates (CRCF-Review 2026)
    regime_type: certification
    market: multi
    anchor: standard
    manufactures: [authorization]
    maturity: nascent
    status: emerging
    jurisdiction: EU
    quadrant_role: "KEIN Markt-Anker im klassischen Sinn — erzeugt keine handelbare Obligation, sondern eine provenance-basierte Reporting-Autorisierung; nur Scope-1/3-Nutzung innerhalb der eigenen Wertschöpfungskette, nicht bankbar/nicht second-hand verkäuflich"
    used_by: ["noch keine Operatoren — Unit wird mit CRCF-Review später 2026 offizieller Teil der EU Carbon Removal Certificates Family"]
    hypotheses_ref: ["A9", "B3", "B7"]
    confidence: medium
    sources:
      - "Olesen — 'Maybe last chance to get more forests in Europe? Introducing the Carbon Farming Performance Certificates' (LinkedIn Pulse, 2026-07-03)"
    updated: 2026-07-10
    note: "Intake Inbox 015_Markets/july 2026-07-10. NEUER EU-Unit-Typ, komplementär zu CRCF Carbon Farming Units (Credits). Löst deren First-Mover- + Slow-/Slim-Carbon-Schwächen: keine Additionalität/Permanenz/Buffer, nur Provenance + Reporting im Erzeugungsjahr. Konzeptionell interessant: Demand über REPORTING-Pflicht (CSRD/Scope 1/3) statt über Zahlungs-Obligation — ein Enabler, der einen Payer NICHT herstellt (manufactures: authorization, nicht payer/obligation). HOCH relevant für ENS (European Nature Standard muss sich dazu positionieren: Reporting-Unit vs. Credit). Concept-Note-Kandidat."

  - id: E-12
    name: MoorFutures
    regime_type: standard
    market: carbon
    anchor: standard
    manufactures: [tradable_unit]
    maturity: established
    status: live
    jurisdiction: Deutschland (MV, SH, BB, NI — länderübergreifend, Marke MV)
    quadrant_role: "voluntary/revenue — freiwilliges 1 t CO2-eq-Zertifikat aus Moorwiedervernässung; eigener MoorFutures-Standard + wissenschaftlicher Beirat (peer review, Greifswald/Eberswalde/Kiel/Osnabrück); Biodiversität + Wasserhaushalt als Co-Benefit"
    used_by: ["kein Fund — Landesministerien/-agenturen als Verkäufer; z-eco / Kompetenzzentrum Ökowertpapiere (MV)"]
    hypotheses_ref: ["A5"]
    confidence: medium
    sources:
      - "z-eco.de/oekowertpapiere/moorfutures ; moorfutures-mv.de (abgerufen 2026-07-16)"
    updated: 2026-07-16
    note: "Intake 2026-07-16 (z-eco-Recherche). Einziges der vier z-eco-Ökowertpapiere mit echter handelbarer Einheit + eigenem Standard. 'World's first peatland carbon certificate (~2011)' — vor Veröffentlichung verifizieren. In Notion Enabler-Board als E-12 (Voluntary programme, Standard). Grenzfall Enabler/Instrument: standard-basiertes freiwilliges Programm, nicht investierbar."

  - id: E-13
    name: Waldaktie (z-eco / Ökowertpapiere MV)
    regime_type: PES
    market: multi
    anchor: standard
    manufactures: [payer]
    maturity: established
    status: live
    jurisdiction: Deutschland (Mecklenburg-Vorpommern)
    quadrant_role: "protection (retail eco-sponsoring) — ~€10 = 5 m² Neuwald; nicht handelbar, kein Return; Payer = freiwilliges Retail/Tourismus; Landesmarke"
    used_by: ["kein Fund — Landesforst MV / z-eco; tourismus-verknüpft (auf-nach-mv.de)"]
    hypotheses_ref: ["B11"]
    confidence: high
    sources:
      - "z-eco.de/portfolio ; auf-nach-mv.de/nachhaltig/waldaktie (abgerufen 2026-07-16)"
    updated: 2026-07-16
    note: "Grenzfall: kein Regime, sondern staatliches Retail-Ökosponsoring als Pseudo-Wertpapier (rechtlich keine Wertpapiere). Anchor faktisch goodwill (Feld 'standard' mangels Enum-Option). In Notion Enabler-Board als E-13 (Retail eco-sponsoring, Goodwill). Textbook-Fall der Hank-These: Biodiv/Klima-Co-Benefit, manufactured payer (Landesmarke + Retail), kein Return."

  - id: E-14
    name: Streuobstgenussschein (z-eco / Ökowertpapiere MV)
    regime_type: PES
    market: biodiversity
    anchor: standard
    manufactures: [payer]
    maturity: established
    status: live
    jurisdiction: Deutschland (Mecklenburg-Vorpommern)
    quadrant_role: "protection (retail eco-sponsoring) — ~€10, Streuobstwiesen-Anlage/Pflege; EU-geschützte Marke (Land MV); Biodiversität selbst = Produkt, aber Goodwill-Payer, kein Return"
    used_by: ["kein Fund — z-eco / MV"]
    hypotheses_ref: ["B11"]
    confidence: high
    sources:
      - "z-eco.de/portfolio (abgerufen 2026-07-16)"
    updated: 2026-07-16
    note: "Grenzfall wie E-13. In Notion Enabler-Board als E-14 (Retail eco-sponsoring, Goodwill)."

  - id: E-15
    name: HeckenScheck (z-eco / Ökowertpapiere MV)
    regime_type: PES
    market: biodiversity
    anchor: standard
    manufactures: [payer]
    maturity: established
    status: live
    jurisdiction: Deutschland (Mecklenburg-Vorpommern)
    quadrant_role: "protection (retail eco-sponsoring) — Neuanlage strukturreicher Feldhecken (je 1 m²); Biodiversität + Klimafolgenanpassung; Goodwill-Payer, kein Return"
    used_by: ["kein Fund — z-eco / MV"]
    hypotheses_ref: ["B11"]
    confidence: high
    sources:
      - "z-eco.de/portfolio (abgerufen 2026-07-16)"
    updated: 2026-07-16
    note: "Grenzfall wie E-13/E-14. In Notion Enabler-Board als E-15 (Retail eco-sponsoring, Goodwill)."

  - id: E-16
    name: Barclays Sustainable & Transition Finance Framework for Nature (SFF/TFF)
    regime_type: standard
    market: multi
    anchor: standard
    manufactures: [eligibility_classification]
    maturity: nascent
    status: live
    jurisdiction: global
    quadrant_role: "Eligibility-/Klassifikationsregime für Bank-eigene Finanzierungsaktivität — kein tradable unit/keine Obligation für Dritte, sondern interne Methodik, die bestimmt, welche Finanzierungen als 'Nature-Positive' innerhalb des Barclays USD 1 Bio. Sustainable & Transition Finance Commitment zählen"
    used_by: ["Barclays (eigenes Finanzierungsbuch); kein Fund-Register-Eintrag (market_role: enabler, keine investierbare Einheit)"]
    hypotheses_ref: ["A7", "A2"]
    confidence: medium
    sources:
      - "The Biodiversity Consultancy (TBC) — 'Enhancing Barclays' Sustainable and Transition Finance Framework for nature' (Case Study, 2026), created 2026-07-17"
    updated: 2026-07-17
    note: "Intake 2026-07-17-Scan (Item B4). Erster im Register erfasster Fall einer Commercial-Bank-eigenen Nature-Eligibility-Methodik (Enabling/Reduction/Restoration-Kategorien, GBF-aligned) — neuer Anchor-Typ (Commercial-Bank-Balance-Sheet als Klassifikationsinstanz). CAVEAT: TBC-Case-Study (Advocacy-/Referenzkunden-Bias), keine Barclays-Primärmethodik ausgewertet. Cross-ref market_claims_register A7.60 (paralleler Claim-Eintrag), A7.57 (MSCI-Analog), A2.55 (Disclosure-Stack)."

  - id: E-17
    name: EU ESG Rating Providers Regulation (Reg. (EU) 2024/3005) — Carbon-Rating-Aufsicht durch ESMA
    regime_type: compliance
    market: carbon
    anchor: mandate
    manufactures: [eligibility_classification, market_infrastructure]
    maturity: nascent
    status: live
    jurisdiction: EU
    quadrant_role: "Reguliert nicht die Nachfrage, sondern den Bewertungs-Layer: Carbon-Rating-Anbieter, die EU-Kunden beliefern, brauchen eine ESMA-Zulassung. Erzeugt keine Käufer und keine handelbare Einheit — erzeugt aber die Voraussetzung für Vergleichbarkeit (Grade), ohne die Fungibilität und damit Financeability strukturell nicht entsteht. Art. 16 verbietet Ratinganbietern gleichzeitiges Consulting (Projektdesign, Verifikation) — strukturelle Trennung analog zur Reform der Kreditratingagenturen nach 2008."
    used_by: ["Sylvera, MSCI, BeZero Carbon (Zulassungsabsicht bis 2026-08-02 notifiziert); indirekt jeder VCM-Fund/Developer, dessen Preis- oder Qualitätsargument auf einem Rating fußt"]
    hypotheses_ref: ["A9", "A5", "A4", "B5"]
    confidence: high
    sources:
      - "Reg. (EU) 2024/3005 (ESG Rating Providers), EUR-Lex — https://eur-lex.europa.eu/eli/reg/2024/3005/oj/eng"
      - "ESMA — ESG Rating Providers, Übersichtsseite (Stand 2026-08)"
      - "The Nature Premium #11 (Elena Doms & Chris Winter, LinkedIn Pulse, 2026-08-07) — Sekundäraggregation inkl. Ricketts-Zitat"
    updated: 2026-08-14
    note: "Intake 2026-08-14-Scan (Item B4), René-Freigabe. HÄRTEGRAD: hart — Regulierungstext im Amtsblatt, benannte Anbieter, datierte Fristen. Timeline: Notifikations-Stichtag 2026-08-02 (erfüllt von Sylvera/MSCI/BeZero), Vollanträge bis 2026-11-02, ESMA-Entscheidungen erwartet Q1/Q2 2027; wer die November-Frist verpasst, darf EU-Kunden nicht mehr rechtmäßig beliefern. STRUKTURELLE EINORDNUNG: Das ist die Institutionalisierung genau des Grade-/Referenz-Layers, dessen Fehlen Brandi (2026-07-31-Scan, Item B4, 'The Carbon Market Isn't a Market') als bindende Ursache dafür benennt, dass der VCM ökonomisch kein Markt ist. Bemerkenswert: der Layer entsteht nicht durch Marktkoordination (Xpansiv/CCP-Spot, Symbiosis, AFF), sondern durch Aufsichtsrecht — ein weiterer Beleg für die A9-Kernlinie 'Carbon-Enabler konsolidieren, Biodiversitäts-Enabler fragmentieren'. Kein Biodiversitäts-Äquivalent in Sicht: Reg. 2024/3005 adressiert ESG-Ratings breit, Carbon-Ratings sind der erste Anwendungsfall mit realen Anbietern. ENS-IMPLIKATION: Ein europäischer Biodiversitätsstandard entsteht künftig in einem Umfeld, in dem Bewertung reguliert und von Beratung getrennt sein muss — Governance-Randbedingung fürs Design, keine Option. Ricketts (BeZero) zur Wirkung von Art. 16: Käufer können sich darauf verlassen, 'the rating agency has not set the exam, taken it, and then marked it'. Cross-ref market_claims_register A9.26 (paralleler Claim), A5.29 (Preisverteilung nach Rating), B5.10 (MIT-Sloan-Befund, dass der beobachtete Rating-Spread teilweise Käufer-Fixed-Effect ist — genau der Missstand, den ein regulierter Rating-Layer adressieren soll). OFFEN: ESMA-Zulassungsentscheidungen Q1/Q2 2027; ob weitere Anbieter (Calyx, Renoster) nachziehen oder den EU-Markt aufgeben."

  # --- Batch 2026-08-18 ---

  - id: E-18
    name: MDB Common Principles for Tracking Nature Finance + Common Nature Finance Taxonomy
    regime_type: standard
    market: multi
    anchor: standard
    manufactures: [eligibility_classification]
    maturity: nascent
    status: live
    jurisdiction: global
    quadrant_role: "Definitions- und Nachverfolgungsregime, kein Marktregime. Erzeugt weder Obligation noch handelbare Einheit noch Zahler — legt fest, welche Finanzierung als Nature Finance zählt und wie sie getrackt wird. Zwei Unterkategorien: Nature Positive Finance (drei Kriterien: substanzieller Beitrag, messbare Ergebnisse, keine erheblichen adversen Risiken) und Nature Mainstreaming Finance."
    used_by: ["zehn multilaterale Entwicklungsbanken (Federführung IFC / Weltbank / MIGA); ausdrücklich zur Nutzung durch Unternehmen, Investoren, Finanzierer und Regierungen empfohlen; abgestimmt mit ICMA 'Sustainable Bonds for Nature: A Practitioner's Guide'"]
    hypotheses_ref: ["A9", "A2", "A7"]
    confidence: high
    sources:
      - "MDB Common Principles for Tracking Nature Finance (Arbeit seit 2023, Aktualisierung 2025)"
      - "MDB Common Nature Finance Taxonomy"
      - "Irina Likhachova (IFC, Mit-Autorin) auf LinkedIn; unabhängige Einordnung durch Joshua Berger"
    updated: 2026-08-18
    note: "Intake 2026-08-18-Scan. HÄRTEGRAD: hart — offizielle MDB-Dokumente mit benannten Autoren und öffentlichen Links; über zwei LinkedIn-Posts erfasst, Primärdokumente nicht gelesen. **Erster Enabler im Register, der ausschließlich klassifiziert, ohne irgendetwas zu erzeugen** — deshalb `manufactures: [eligibility_classification]` allein, ohne obligation, tradable_unit oder payer. Verwandt mit E-16 (Barclays SFF/TFF), aber eine Ebene höher: dort die Methodik einer einzelnen Bank, hier die abgestimmte Grundlage von zehn multilateralen Institutionen. A9-EINORDNUNG: stärkster Gegenbefund zur Fragmentierungs-These auf der Biodiversitätsseite — die Konsolidierung findet aber auf der Definitionsebene statt, nicht auf der Ebene von Obligation oder Einheit. Eine Taxonomie erzeugt keinen Zahler, sie sortiert Zahlungen, die ohnehin fließen. MITAUFGENOMMENE KRITIK (Joshua Berger): keine Pflicht zur Ex-post-Neubewertung der Ergebnisse; reines Ex-ante-Tracking überschätzt die Flüsse systematisch — derselbe Einwand wie in A2.57/A6.56 und in Conways Lektion 4, hier auf die Definition selbst angewandt. PROMOTION-TRIGGER: Taxonomie im Volltext, insbesondere die Aktivitätsliste — sie wäre für Fund-Klassifikationen im Register direkt nutzbar. Cross-ref market_claims_register A9.28, B7.51, A2.57."

  - id: E-19
    name: Cali Fund / Multilateraler DSI-Mechanismus (CBD Decision 16/2)
    regime_type: compliance
    market: biodiversity
    anchor: mandate
    manufactures: [payer, obligation]
    maturity: nascent
    status: emerging
    jurisdiction: global (CBD, 196 Vertragsparteien)
    quadrant_role: "Erzeugt erstmals einen multilateral vereinbarten Zahler für die Nutzung digitaler Sequenzinformation (DSI) aus genetischen Ressourcen. Finanzarm des auf der COP16 in Cali von 196 Regierungen angenommenen multilateralen Mechanismus zur fairen und gerechten Aufteilung der Vorteile aus der DSI-Nutzung; Unternehmen und Nutzer von DSI leisten Beiträge in den Fonds."
    used_by: ["Unternehmen mit DSI-Nutzung (Pharma, Agrar, Kosmetik, Biotech); CBD-Sekretariat als Interims-Sekretariat, Leitfäden gemeinsam mit UNDP und UNEP"]
    hypotheses_ref: ["A2", "A9", "B11"]
    confidence: medium
    sources:
      - "CBD — Cali Fund Guide 2026 (cbd.int/califund), Leitfäden für Parteien und für Datenbanken, sieben Sprachfassungen"
      - "CBD COP16 Decision 16/2"
    updated: 2026-08-18
    note: "Intake 2026-08-18-Scan. HÄRTEGRAD: mittel. Der Mechanismus ist beschlossen und institutionell verankert (Decision 16/2, 196 Vertragsparteien, Sekretariat, publizierte Leitfäden in sieben Sprachen) — das ist hart. Ungeklärt und deshalb nicht als high geführt: Verbindlichkeit und Höhe der Unternehmensbeiträge. Die Leitfäden sind ausdrücklich als 'living documents' ohne offizielle Auslegung gekennzeichnet, und die geclippte Quelle nennt weder Beitragssätze noch Durchsetzungsmechanik noch bislang eingegangene Mittel. Damit ist offen, ob `manufactures: [payer, obligation]` in der Praxis trägt oder faktisch ein Appell bleibt — die Felder beschreiben die Konstruktionsabsicht, nicht den erwiesenen Vollzug. WARUM DER EINTRAG WICHTIG IST: Es ist der einzige globale Mechanismus im Register, der einen Zahler für einen nicht-flächenbezogenen Naturnutzen erzeugt — Nutzung genetischer Information statt Hektar, Tonnen oder Einheiten. Damit liegt er quer zur übrigen Anker-Systematik und ist der nächste Verwandte einer Lizenzgebühr. Für die Hank-Arc: ein Fall, in dem 'charge the harm' auf einen Nutzen angewandt wird, der keinen physischen Eingriff voraussetzt. PROMOTION-TRIGGER: Beitragssätze, erste Zahlungseingänge, Durchsetzungsmechanik. Cross-ref E-18."

  - id: E-20
    name: Agences de l'eau (Frankreich) — Flussgebiets-Abgabensystem
    regime_type: compliance
    market: water
    anchor: mandate
    manufactures: [payer, obligation]
    maturity: mature
    status: established
    jurisdiction: Frankreich
    quadrant_role: "Wandelt diffuse Nutzung, Belastung und Abhängigkeit von einem Ökosystem in einen dauerhaften kollektiven Erlöspool. Sechs öffentliche Agenturen organisiert entlang großer Flusseinzugsgebiete statt Verwaltungsgrenzen; Abgaben nach Verursacher- und Entnehmerprinzip von Wassernutzern; jedes eingenommene Euro fließt als Beihilfe an Kommunen sowie wirtschaftliche und landwirtschaftliche Akteure zurück, die Arbeiten zur Wiederherstellung der Wasserqualität ausführen."
    used_by: ["Kommunen, Landwirtschaft, Industrie und Wasserwirtschaft in allen sechs französischen Flussgebieten; Vorbildcharakter für Beneficiary-Pays-Strukturen in anderen Jurisdiktionen"]
    hypotheses_ref: ["B11", "A7", "A8"]
    confidence: high
    sources:
      - "Code de l'environnement, Art. L213-10 ff. (Redevances des agences de l'eau)"
      - "Les agences de l'eau — Organisation et fonctionnement / Moyens d'actions"
      - "Peter Rowan — 'Who Captures The Value?' (2026-07-28), analytische Einordnung"
    updated: 2026-08-18
    note: "Intake 2026-08-18-Scan. HÄRTEGRAD: hart — Gesetzestext im Code de l'environnement, Agentur-Primärseiten, seit dem Wassergesetz 1964 in Betrieb. **Der älteste und größte Beneficiary-Pays-Mechanismus im Register**, und er war bislang nicht erfasst. Kennzahl: das laufende zwölfte Sechs-Jahres-Programm mobilisiert 2 Mrd. € jährlich. VIER KONSTRUKTIONSMERKMALE, die den Eintrag registerrelevant machen (nach Rowan, A7.63): (1) das Einzugsgebiet, nicht die politische Grenze, definiert den Perimeter; (2) mehrere Nutzerklassen zahlen ein; (3) Erhebung und Verwendung liegen in einem Beckensystem, das Geld bleibt zweckgebunden; (4) Legitimität entsteht über repräsentative Governance — jedes Becken hat ein Komitee aus Kommunen, Industrie, Landwirtschaft, Verbrauchern, Umweltverbänden und Staat, in Frankreich 'lokales Wasserparlament' genannt, das über Programm und Abgabensätze innerhalb gesetzlicher Obergrenzen abstimmt — und nicht über die individuelle Zustimmung von Millionen Zahlern. Frankreich bepreist ausdrücklich NICHT jeden Nutzen einzeln, sondern konstruiert kollektiven Erlös auf Basis von Nutzung und Belastung. Struktureller Verwandter auf anderem Rechtsweg: Business Improvement Districts in England und Wales (Local Government Act 2003, Part 4), wo eine Mehrheitsabstimmung der ansässigen Unternehmen eine Abgabe erzeugt, die die gesamte Klasse bindet, einschließlich der Gegenstimmen. NRF-UK- und ENS-Relevanz hoch: das ist die belegte Blaupause für die Frage, wie aus diffusem Nutzen ein tragfähiger Zahlerpool wird. Cross-ref market_claims_register A7.63 (Quelle dieses Eintrags), B11.16 (WINEP), B11.17 (Evenlode), E-08 (Costa Rica PES — das zweite Glied derselben Kette), Concepts/value-capture-chain.md."

  - id: E-21
    name: Schweizerisches Forstgesetz (eidgenössisch seit 1876, landesweit ab 1902)
    regime_type: compliance
    market: forest
    anchor: mandate
    manufactures: [obligation]
    maturity: mature
    status: established
    jurisdiction: Schweiz
    quadrant_role: "Erzeugt eine dauerhafte Nutzungs- und Flächenobligation ohne handelbare Einheit und ohne Zahler: Genutzt werden darf nur, was nachwächst (Kapital erhalten, nur Zinsen entnehmen); Wald muss Wald bleiben; Kahlschlag verboten; Rodung nur gegen flächengleichen Realersatz."
    used_by: ["alle Waldeigentümer in der Schweiz; historisches Referenzmodell für flächenbezogene No-Net-Loss-Regime"]
    hypotheses_ref: ["A2", "B11"]
    confidence: medium
    sources:
      - "Simon Tschendlik (LinkedIn, 2026-08-15) — WALDFAKTEN Folge 1, Quellen im Kommentarstrang"
      - "historische Einordnung: Jeremias Gotthelf (Albert Bitzius), 'Die Wassernot im Emmental' (1837); Verfassungsauftrag 1874; erstes eidgenössisches Forstgesetz 1876"
    updated: 2026-08-18
    note: "Intake 2026-08-18-Scan. HÄRTEGRAD: mittel — die Rechtslage ist unstrittig und leicht verifizierbar, erfasst wurde sie aber über einen LinkedIn-Beitrag, nicht am Gesetzestext; die Kennzahl (Schweizer Waldfläche allein in den letzten zehn Jahren um 23.000 Hektar gewachsen) ist ungeprüft. PROMOTION-TRIGGER: Waldgesetz und Waldflächenstatistik im Original; dann high. WARUM EIN 150 JAHRE ALTES GESETZ INS REGISTER GEHÖRT: Es ist das sauberste historische Beispiel für den Anker-Typ **mandate ohne Markt** — eine bindende Flächen- und Nutzungsobligation, die seit anderthalb Jahrhunderten trägt, ohne je eine handelbare Einheit oder einen Zahler erzeugt zu haben. Genau das, was die Liability-/Compensation-Ecke der Anker-Matrix beschreibt und wofür das Register bislang kein etabliertes Beispiel führte. Die Entstehung ist zugleich das Lehrstück: Nach dem Unwetter von 1837 im Emmental, das Albert Bitzius (Jeremias Gotthelf) in 'Die Wassernot im Emmental' festhielt, und nach der Flutkatastrophe von 1868 handelte die Schweiz — Verfassungsauftrag 1874, Gesetz 1876. Die Ursache war vorher bekannt (jahrhundertelange Übernutzung hatte die Hänge kahl gefressen); gehandelt wurde nach dem zweiten Schaden. Das ist Replacement-Cost-Logik (A1.50) in politischer statt finanzieller Form. AKTUELLES SIGNAL aus dem Kommentarstrang: Mit der Motion Würth soll gerodeter Wald künftig nur noch zur Hälfte mit Realersatz kompensiert werden — die Regel wird gerade aufgeweicht; für die Register-Linie 'Obligationen zerfallen, wenn der Druck nachlässt' (vgl. Zerfall des Amazon Soy Moratorium) ein europäischer Beleg. WRITING: Renés Comment am Clipping — 'coole story für \"wir wussten es\" serie'. Cross-ref A1.50, E-03 (DE Eingriffsregelung — nächster kontinentaleuropäischer Verwandter), B11."

  - id: E-22
    name: Australia Nature Repair Market (Nature Repair Act; Reformen 2025)
    regime_type: certification
    market: biodiversity
    anchor: standard
    manufactures: [tradable_unit]
    maturity: nascent
    status: live
    jurisdiction: Australien (Commonwealth)
    quadrant_role: "Erzeugt eine handelbare Einheit (Biodiversitaets-Zertifikat) OHNE eigene Obligation und ohne eigenen Zahler — freiwillige Teilnahme. Der registerentscheidende Mechanismus: die 2025er Reformen erlauben es, **je Methode einzeln** festzulegen, ob die erzeugten Zertifikate zusaetzlich als **regulatorische Offsets** verwendbar sind. Damit ist die Bruecke vom freiwilligen zum compliance-getragenen Markt ein **methodenweise gesetzter Schalter**, nicht eine Eigenschaft des Regimes."
    used_by: ["Landeigentuemer und Projektentwickler in Australien; Schnittstelle zum ACCU-Regime (Co-Lokation auf derselben Flaeche erlaubt)"]
    hypotheses_ref: ["A5", "A9", "A4", "A6"]
    confidence: medium
    sources:
      - "Sarah Hart — 'Net gain compared to what?' (LinkedIn Pulse, 2026-08-11); Konferenz EIANZ National Biodiversity Offsets Conference August 2026"
      - "Primaertexte nachzuziehen: Nature Repair Act samt Aenderungen 2025; Bestimmung der ersten zugelassenen Methode (Wiederbepflanzung nativer Wald- und Woodland-Oekosysteme)"
    updated: 2026-08-21
    note: "Intake 2026-08-21-Scan (Claim A5.35). HAERTEGRAD: mittel — Rechtslage amtlich nachpruefbar, erfasst aber ueber einen Konferenzbericht, Primaertexte ungelesen. **PROMOTION-TRIGGER: Aenderungstext 2025 und erste Methodenbestimmung im Volltext; dann high.** WARUM DIESER EINTRAG DIE ENABLER-SYSTEMATIK BERUEHRT: Der Nature Repair Market ist im Register der erste Fall eines Regimes, das eine **anerkannte Einheit erzeugt, aber keine Obligation** — und der die Anschlussfaehigkeit an ein Obligationsregime **pro Methode** dosiert. Die erste zugelassene Methode ist ausdruecklich **nicht** offsetfaehig, erlaubt aber ein ACCU-Projekt auf derselben Flaeche; ein Landeigentuemer kann also Biodiversitaets-Zertifikat und ACCUs halten, sofern beide Programme unabhaengig erfuellt sind. Das ist die **feinkoernigste Stacking-Regulierung im Bestand** und praezisiert A5.33 (Cassowary/Envomark-Erlaubnisfall) um den Verbotsfall derselben Jurisdiktion. Fuer ENS relevant, weil es zeigt, dass Stapelbarkeit als Methodenparameter und nicht als Regimeeigenschaft konstruierbar ist. Cross-ref E-23 (NSW BOS), A5.33, A5.35, A9.25."

  - id: E-23
    name: NSW Biodiversity Offsets Scheme (inkl. Strategic Offset Delivery Agreement und Biodiversity Conservation Fund)
    regime_type: compliance
    market: biodiversity
    anchor: mandate
    manufactures: [obligation, tradable_unit, payer]
    maturity: consolidating
    status: established
    jurisdiction: New South Wales (Australien)
    quadrant_role: "Erzeugt Obligation, handelbare Einheit (Biodiversity Credits) und Zahler in einem — und bietet dem Verpflichteten **drei Erfuellungswege**: (1) direkter Kauf und Stilllegung von Like-for-Like-Credits; (2) Zahlung in den **Biodiversity Conservation Fund**, womit die Beschaffungsverantwortung uebergeht; (3) fuer bestimmte Erneuerbare-Energien-Infrastrukturvorhaben ein **Strategic Offset Delivery Agreement (SODA)**, das die Verpflichtung auf den Environment Agency Head uebertraegt, erfuellbar durch Credit-Stilllegung ODER durch Finanzierung von Erhaltungsmassnahmen, deren Nutzen den der Credit-Stilllegung erreichen oder uebertreffen muss."
    used_by: ["Entwickler in NSW; Environment Agency Head; Erneuerbare-Energien-Infrastrukturvorhaben (SODA-Berechtigung)"]
    hypotheses_ref: ["A4", "A5", "A9", "B11"]
    confidence: medium
    sources:
      - "Sarah Hart — 'Net gain compared to what?' (LinkedIn Pulse, 2026-08-11)"
      - "Primaertexte nachzuziehen: NSW Biodiversity Conservation Act und BOS-Leitlinien; SODA-Rahmen und Eignungskriterien"
    updated: 2026-08-21
    note: "Intake 2026-08-21-Scan (Claim A5.35). HAERTEGRAD: mittel — Existenz und Grundmechanik des NSW-BOS sind unstrittig, die hier erfassten Details (SODA-Mechanik, Gleichwertigkeitspruefung durch das Department) stammen aus einem Konferenzbericht. **PROMOTION-TRIGGER: SODA-Leitlinie im Volltext; dann high.** REGISTERRELEVANZ: Das NSW-BOS ist nach UK BNG, DE Eingriffsregelung und US Wetland Banking der **vierte harte Biodiversitaets-Compliance-Anker** im Register — und der erste, der die **Aufweichung des Like-for-Like-Prinzips ausdruecklich institutionalisiert**. SODA erlaubt, eine Offset-Verpflichtung durch ein Paket strategischer Erhaltungsmassnahmen zu erfuellen, wenn deren Nutzen mindestens gleichwertig ist. Harts offene Frage dazu ist auch die des Registers: **Ab wann kompensiert man keinen Verlust mehr, sondern leistet einen allgemeinen Naturschutzbeitrag — und muesste das dann anders heissen?** Zweitens: Der Zahlungsweg in den Biodiversity Conservation Fund macht Biodiversitaetskompensation faktisch zu einer **eingepreisten Entwicklungsverbindlichkeit** — planbar fuer den Entwickler, aber mit wachsender Distanz zwischen Eingriff und Naturschutzhandlung. Das ist derselbe Governance-Vorbehalt, den A4.29 fuer UK BNG belegt: Ein Mandat ist nur so hart wie seine Vollzugs- und Nachweisfaehigkeit. NICHT AUFGENOMMEN: der **Pilbara Environmental Offsets Fund** (Western Australia), der Offset-Zahlungen mehrerer Vorhaben zu bioregionalen Programmen poolt und ausdruecklich festschreibt, dass Offset-Massnahmen zusaetzlich zu bestehenden gesetzlichen Verpflichtungen sein muessen. Er **erzeugt keine Obligation**, sondern buendelt bestehende — nach der Registerdefinition ein **Operator (Rolle 1)**, kein Enabler; als Eintragskandidat fuer das Funds-/Operator-Register vermerkt. Cross-ref E-02 (UK BNG), E-03 (DE Eingriffsregelung), E-04 (US Wetland Banking), E-22, A5.35, A4.29."

```

---

## Erste Befunde (v0.1)

- **Carbon-Enabler konsolidieren, Biodiversitäts-Enabler fragmentieren (A9).** Carbon: EU ETS + Art. 6 (PACM live) + CRCF — kohärente, sich verdichtende Architektur. Biodiversität: UK BNG + DE Ökopunkte + US Wetland Banking — drei *separate, nationale* mandate-Regime, kein gemeinsamer Markt, nicht fungibel (A6).
- **Die charge/contractable-Ecken gehören den Regimen, nicht den Fonds.** Alle harten Anker (mandate/compliance/sovereign) sind Rolle 0. Funds nutzen sie oder warten.
- **B11-Bestätigung:** Wo es funktioniert (PES, BNG, Mitigation Banking), trägt ein Mandat oder ein Staatsbudget den Payer — nicht privates Kapital aus eigenem Antrieb.
- **Lücke für Biodiversität:** CRCF (B3) und Art. 6 bauen Carbon-Infrastruktur; ein vergleichbarer *compliance-harter, übernationaler* Biodiversitäts-Enabler fehlt. BCS bleibt fragmentiert/pre-mature (A9/A6).

## Workflow-Hook

Enabler-Intake analog Funds-Hook: erwähnt eine Quelle ein Regime/Compliance-Markt/Standard/Liability-Regel → hier prüfen → Update oder Neueintrag (E-ID), `sources` + `updated`. Hypothesen-Querverweis (A9/A10/B7/B11/B12) pflegen.

## Changelog

- **2026-08-21 — v0.7:** Intake Inbox 015_Markets Weekly Scan (8 Files vom 18. August 2026; Master-Note `_Intake/2026-08-21-inbox-015-markets-weekly-scan.md`). **+2 Enabler — und beide fuellen dieselbe Luecke: Australien war im Register bisher gar nicht vertreten, obwohl es der am weitesten fortgeschrittene Stacking-Regulierungsraum der Welt ist.** **E-22 Australia Nature Repair Market** — erster Fall im Bestand eines Regimes, das eine **anerkannte Einheit erzeugt, aber keine Obligation**, und das die Anschlussfaehigkeit an das Obligationsregime **methodenweise dosiert**: die 2025er Reformen erlauben je Methode festzulegen, ob die Zertifikate auch als regulatorische Offsets taugen; die erste zugelassene Methode darf es ausdruecklich nicht, erlaubt aber ein ACCU-Projekt auf derselben Flaeche. **E-23 NSW Biodiversity Offsets Scheme** — vierter harter Biodiversitaets-Compliance-Anker neben UK BNG, DE Eingriffsregelung und US Wetland Banking, und der erste, der die **Aufweichung des Like-for-Like-Prinzips institutionalisiert** (SODA: Verpflichtung uebertragbar auf den Environment Agency Head, erfuellbar durch gleichwertige strategische Erhaltungsmassnahmen statt durch Credit-Stilllegung) sowie ueber den Biodiversity Conservation Fund einen Zahlungsweg anbietet, der Kompensation zur eingepreisten Entwicklungsverbindlichkeit macht. Beide mit confidence medium, weil ueber einen Konferenzbericht erfasst und nicht an den Primaertexten. **BEWUSST NICHT AUFGENOMMEN:** der Pilbara Environmental Offsets Fund (WA) — er poolt bestehende Obligationen, erzeugt aber keine; nach der Registerdefinition ein Operator, kein Enabler. Ebenfalls nicht aufgenommen, weil unbelegt: das **Natural Asset Accounting Standards Board** (aus dem A7.64-Kommentarstrang) — Kandidat, sobald eine belastbare Quelle vorliegt. Claims: A5.35, A4.29, A7.64. Cross-Register: market_claims_register v7.0, market_source_register v3.9.

- **2026-08-18 — v0.6:** Intake Inbox 015_Markets Weekly Scan (32 Files). **+4 Enabler — der größte Zuwachs seit v0.1, und er verschiebt das Bild.** **E-18 MDB Common Principles + Common Nature Finance Taxonomy** (zehn multilaterale Entwicklungsbanken, abgestimmt mit ICMA): erster Enabler im Register, der ausschließlich klassifiziert, ohne Obligation, Einheit oder Zahler zu erzeugen. **E-19 Cali Fund / Multilateraler DSI-Mechanismus** (CBD Decision 16/2, 196 Vertragsparteien): einziger globaler Mechanismus im Register, der einen Zahler für einen **nicht-flächenbezogenen** Naturnutzen erzeugt — Nutzung genetischer Information statt Hektar oder Tonnen; Verbindlichkeit der Beiträge noch ungeklärt, daher confidence medium. **E-20 Agences de l'eau (Frankreich)**: der älteste und größte Beneficiary-Pays-Mechanismus überhaupt, seit dem Wassergesetz 1964 in Betrieb, laufendes Sechs-Jahres-Programm mit 2 Mrd. € jährlich, organisiert entlang Flusseinzugsgebieten mit Beckenkomitees als 'lokalen Wasserparlamenten' — war bislang nicht erfasst. **E-21 Schweizerisches Forstgesetz (1876/1902)**: sauberstes historisches Beispiel für **mandate ohne Markt** — bindende Flächen- und Nutzungsobligation ohne handelbare Einheit und ohne Zahler, seit 150 Jahren tragend; aktuelles Gegensignal: die Motion Würth will den Realersatz bei Rodung halbieren. **ENRICHMENT-BEDARF vermerkt:** E-10 France Crédits Biodiversité — Nature Premium #9 meldet ~40 Projekte in der Pipeline, 3 vollständig genehmigte Sites mit 870 ausgegebenen Credits (Hälfte verkauft oder reserviert), Ziel 30 Sites bis 2030 mit 15 Mio. € Unternehmensfinanzierung, 30-Jahre-Landkontrolle verpflichtend; Erstkäufer La Poste und La Banque Postale am 150-ha-Projekt Cros du Mouton. Cross-ref Claims A9.28, A7.63, ES-61.

- **2026-08-14 — v0.5:** Intake Inbox 015_Markets Weekly Scan (14 Files vom 10./13. August 2026, René-Freigabe; Master-Note `_Intake/2026-08-14-inbox-015-markets-weekly-scan.md`). **+1: E-17 EU ESG Rating Providers Regulation (Reg. (EU) 2024/3005)** — ESMA-Aufsicht über Carbon-Rating-Anbieter; Sylvera/MSCI/BeZero notifiziert bis 2026-08-02, Vollanträge bis 2026-11-02, Entscheidungen Q1/Q2 2027; Art. 16 trennt Rating von Consulting/Verifikation. Erster Enabler im Register, der nicht Nachfrage oder Einheit erzeugt, sondern den **Bewertungs-Layer** reguliert — dafür `manufactures: [eligibility_classification, market_infrastructure]` (zweiter Wert neu eingeführt). Bestätigt die A9-Kernlinie aus einer neuen Richtung: der Grade-Layer, dessen Fehlen Brandi als Marktdefekt diagnostiziert, entsteht per Aufsichtsrecht statt per Marktkoordination. **ENRICHMENT E-06 (CRCF):** EU-Kommissionsvorschlag vom 2026-07-17 zur CDR-Integration ins EU ETS ergänzt (250 Mt Removals 2031–2040, ~€50 Mrd., 48 Mt/yr bis 2040; initial nur BECCS/DAC, **NbS erst nach Permanence-Nachweis, Review 2034**) — verschiebt die CRCF-Linie von Zertifizierung zu Compliance-Nachfrage und datiert das NbS-Ausschlussfenster erstmals. **KORREKTUR:** Die Scan-Note nannte für die CRCF-Linie irrtümlich E-13 (= Waldaktie); korrekt ist E-06. Cross-ref Claims A9.26 (E-17), A2.58 (E-06-Enrichment).

- **2026-07-16 — v0.3:** z-eco-Intake + Notion-Sync. +4: E-12 MoorFutures (freiwilliges Peatland-Carbon-Zertifikat, eigener Standard), E-13 Waldaktie, E-14 Streuobstgenussschein, E-15 HeckenScheck (Land MV / Kompetenzzentrum Ökowertpapiere, Retail-Ökosponsoring — Grenzfälle, kein Regime, aber Rolle-0/nicht-investierbar). **Notion-Sync:** neues Notion-Enabler-Board ("Regimes & Payment Mechanisms") mit E-01–E-15 gespiegelt; France Crédits Biodiversité = E-10 (kanonisch, Register-ID beibehalten). Kontext: Scope-Kommentar-Bearbeitung, Placement-Regeln in Concepts/field-guide-scope-and-placement.

- **2026-07-17 — v0.4:** Intake 2026-07-17-Scan (René-Freigabe Schritte 1-5). +1: E-16 Barclays Sustainable & Transition Finance Framework for Nature (SFF/TFF) — erste Commercial-Bank-eigene Nature-Eligibility-Methodik im Register (Enabling/Reduction/Restoration-Kategorien, GBF-aligned), neuer Anchor-Typ Commercial-Bank-Balance-Sheet. Cross-ref market_claims_register A7.60 (paralleler Claim-Eintrag).

- **2026-07-10 — v0.2:** Intake Inbox 015_Markets/july (July-Scan, René-Freigabe). +2: E-10 France Crédits Biodiversité (ex-SNCRR; erster benannter EU-Biodiversitäts-Compliance-/Contribution-Hybrid, testet 'rule-made demand-thin'), E-11 EU Carbon Farming Performance Certificates (neuer CRCF-Unit-Typ, Reporting-Autorisierung ohne Payer-Herstellung; ENS-relevant). Beide → Concept-Note-Kandidaten. Cross-ref funds_register v1.9, `_Intake/2026-07-10-inbox-015-markets-july-scan.md`.
