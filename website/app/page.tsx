'use client';

import { useEffect, useRef, useState } from 'react';

const records = [
  { id: 'F-10', name: 'World Bank Amazon Reforestation-Linked Outcome Bond', kind: 'Vehicle', geography: 'Brazil · Amazon' },
  { id: 'F-116', name: 'FRB Catalyst Facility — Blue Forest', kind: 'Vehicle', geography: 'United States · Western US' },
  { id: 'F-37', name: 'BTG Pactual TIG Reforestation Strategy', kind: 'Vehicle', geography: 'Latin America · Brazil emphasis' },
  { id: 'F-128#carlshead', name: 'Carlshead Farm BNG Habitat Bank', kind: 'Vehicle', geography: 'England · North Yorkshire' },
  { id: 'F-121', name: 'WWF France — Nature Impact', kind: 'Vehicle', geography: 'France · mainland' },
];

const chapters = [
  { eyebrow: '01 · THE NEED', title: 'Nature needs substantially more finance.', body: 'UNEP estimates that annual investment in nature-based solutions must reach $571bn by 2030—2.5 times the 2023 level.', stage: 0 },
  { eyebrow: '02 · CAPITAL', title: 'Private capital is increasingly part of the proposed answer.', body: 'Public and philanthropic finance remain essential. Mobilising private capital adds a different question: what economic logic brings it in?', stage: 1 },
  { eyebrow: '03 · A PLACE TO GO', title: 'Capital moves into structures—not an abstract gap.', body: 'Funds, bonds, facilities and comparable structures pool, allocate or deploy money toward Nature-related activity.', stage: 2 },
  { eyebrow: '04 · DEPLOYMENT', title: 'The structure puts capital to work.', body: 'Financing Nature is one side of the system. It shows where capital goes and what activity it supports.', stage: 3 },
  { eyebrow: '05 · EXPECTATION', title: 'But is the money expected back?', body: 'Sometimes no—and that is a valid outcome. Where return is expected, a second flow needs explaining.', stage: 4 },
  { eyebrow: '06 · THE PAYER GAP', title: 'Ecological value does not automatically create cash flow.', body: 'What could generate the money? Who ultimately bears the payment? And what, if anything, keeps them paying?', stage: 5 },
];

const questions = [
  ['01', 'Where can it go?', 'An identifiable fund, bond, facility or comparable financing structure.'],
  ['02', 'What does it finance?', 'The Nature-related activity, asset, outcome or obligation the capital supports.'],
  ['03', 'Do you expect money back?', 'Yes, no, concessional—or not yet established by the evidence. “No” is not a failure.'],
  ['04', 'What would generate that money?', 'A Nature-related payment, conventional revenue, public or philanthropic funding—or an unresolved source.'],
  ['05', 'Who ultimately pays?', 'The first actor whose own resources bear the payment. This may not be the capital provider.'],
  ['06', 'What keeps them paying?', 'A contract, regulation, budget, scheme rule, internal policy—or nothing established yet.'],
];

function MoneyMap({ stage }: { stage: number }) {
  return (
    <div className={`money-map stage-${stage}`} aria-label="An evolving diagram of capital, a financial structure, Nature, and an unresolved payment source">
      <div className="map-kicker">FOLLOW THE FLOW</div>
      <div className="map-grid">
        <div className="map-node capital"><span>CAPITAL</span><small>provided</small></div>
        <div className="map-line capital-line"><i>↓</i><span>$1</span></div>
        <div className="map-node structure"><span>FINANCIAL<br />STRUCTURE</span><small>allocates &amp; deploys</small></div>
        <div className="map-line nature-line"><i>↓</i><span>finances</span></div>
        <div className="map-node nature"><span>NATURE</span><small>activity · asset · outcome</small></div>
        <div className="return-side">
          <div className="return-question"><b>$ ?</b><span>payment / revenue</span></div>
          <div className="return-arrow">↑</div>
          <div className="payer-node"><span>WHO PAYS?</span><small>not established by default</small></div>
        </div>
      </div>
      <p className="map-note">Capital provision and payment are different relationships.</p>
    </div>
  );
}

export default function Home() {
  const [recordIndex, setRecordIndex] = useState(0);
  const [stage, setStage] = useState(0);
  const chapterRefs = useRef<(HTMLElement | null)[]>([]);

  useEffect(() => {
    const observer = new IntersectionObserver((entries) => {
      const visible = entries.filter((entry) => entry.isIntersecting).sort((a, b) => b.intersectionRatio - a.intersectionRatio)[0];
      if (visible) setStage(Number((visible.target as HTMLElement).dataset.stage || 0));
    }, { rootMargin: '-28% 0px -48% 0px', threshold: [0.15, 0.5, 0.85] });
    chapterRefs.current.forEach((node) => node && observer.observe(node));
    return () => observer.disconnect();
  }, []);

  const shift = (direction: number) => setRecordIndex((current) => (current + direction + records.length) % records.length);

  return (
    <main>
      <header className="site-header">
        <a className="brand" href="#top" aria-label="Follow the Money home"><span>FTM</span><b>Follow the Money</b></a>
        <nav aria-label="Primary navigation"><a href="#records">Explorer</a><a href="#follow-one">How It Works</a><a href="#why">Research &amp; Analysis</a></nav>
        <a className="contribute" href="#contribute">Contribute <span>↓</span></a>
      </header>

      <section className="hero" id="top">
        <div className="hero-copy">
          <p className="eyebrow">NATURE FINANCE, FOLLOWED TO THE MONEY</p>
          <h1>Nature needs capital. <em>Where can it actually go?</em></h1>
          <p className="lede">Follow the Money is a living database of the funds, bonds, facilities and other structures financing Nature — tracing what they finance, who provides the capital, who ultimately pays, and what keeps the money moving.</p>
          <div className="hero-actions"><a className="button primary" href="#records">Explore the database <span>↗</span></a><a className="button text" href="#why">Why we built this <span>↓</span></a></div>
          <p className="scope-note">V1 investigates financial structures that channel capital into Nature. It is a research corpus, not a census of the wider Nature Finance ecosystem.</p>
        </div>
        <div className="record-preview" id="records">
          <div className="preview-top"><span>RESEARCH CORPUS · PILOT RECORDS</span><div><button onClick={() => shift(-1)} aria-label="Previous record">←</button><button onClick={() => shift(1)} aria-label="Next record">→</button></div></div>
          <article className="record-card" aria-live="polite">
            <div className="record-id">{records[recordIndex].id}</div>
            <h2>{records[recordIndex].name}</h2>
            <dl><div><dt>Structure</dt><dd>{records[recordIndex].kind}</dd></div><div><dt>Geography</dt><dd>{records[recordIndex].geography}</dd></div></dl>
            <div className="record-foot"><span>Migration pilot · qualification evidenced</span><span>Public detail view pending</span></div>
          </article>
          <div className="record-dots" aria-label="Choose a record">{records.map((record, index) => <button key={record.id} className={index === recordIndex ? 'active' : ''} onClick={() => setRecordIndex(index)} aria-label={`Show ${record.name}`} />)}</div>
          <p className="preview-caveat">Names, structure class and geography are taken from the repository’s non-public V1 migration pilot. No unsupported status, amount or return claim is shown.</p>
        </div>
      </section>

      <section className="metrics" aria-label="Corpus proof">
        <div><strong>[DATA PLACEHOLDER]</strong><span>structures researched</span></div><div><strong>[DATA PLACEHOLDER]</strong><span>geographies</span></div><div><strong>[DATA PLACEHOLDER]</strong><span>source references</span></div><div><strong>[DATA PLACEHOLDER]</strong><span>updated recently</span></div>
      </section>

      <section className="why-intro" id="why">
        <p className="eyebrow">WHY FOLLOW THE MONEY?</p>
        <h2>Finance is often discussed as a gap.<br /><em>We start with the machinery.</em></h2>
        <div className="context-stat"><span>EXTERNAL CONTEXT · UNEP 2026</span><strong>$571bn</strong><p>Annual investment in nature-based solutions needed by 2030, compared with $220bn tracked for 2023.</p><a href="https://www.unep.org/resources/state-finance-nature-2026" target="_blank" rel="noreferrer">State of Finance for Nature 2026 ↗</a></div>
      </section>

      <section className="scroll-story">
        <div className="story-visual"><MoneyMap stage={stage} /></div>
        <div className="story-chapters">
          {chapters.map((chapter, index) => <article key={chapter.eyebrow} data-stage={chapter.stage} ref={(node) => { chapterRefs.current[index] = node; }} className={stage === chapter.stage ? 'active' : ''}><span>{chapter.eyebrow}</span><h3>{chapter.title}</h3><p>{chapter.body}</p>{index === 4 && <div className="outcomes"><b>YES</b><span>A return or repayment source must be traced.</span><b>NO</b><span>Non-return capital can still validly finance Nature.</span></div>}</article>)}
        </div>
      </section>

      <section className="follow-one" id="follow-one">
        <div className="section-head"><p className="eyebrow">FOLLOW $1</p><h2>Six questions.<br /><em>One economic journey.</em></h2><p>We ask the same questions of each documented structure. A missing answer stays missing—it is not filled to make the diagram work.</p></div>
        <div className="question-list">{questions.map(([number, title, body]) => <article key={number}><span>{number}</span><h3>{title}</h3><p>{body}</p></article>)}</div>
        <div className="final-map">
          <div><span>CAPITAL PROVIDER</span><i>provides capital →</i></div><strong>FINANCIAL<br />STRUCTURE</strong><div><i>← payment / revenue</i><span>ULTIMATE PAYER</span></div><p>Nature is what the structure finances. Nature is not assumed to be the payer.</p>
        </div>
        <div className="real-transition"><p className="eyebrow">ABSTRACT → REAL</p><h3>Now see it in a real structure.</h3><p>The current migration pilot supports record identities and selected relationships, but it is not yet an approved public-data export. A real evidence map should wait rather than visually complete unresolved economic machinery.</p><span>Pending Database &amp; Schema publication gate</span></div>
      </section>

      <footer id="contribute"><div className="brand"><span>FTM</span><b>Follow the Money</b></div><p>A living Nature Finance research database and analytical product.</p><p>Contribute a structure, correction or source · Reviewed workflow pending</p></footer>
    </main>
  );
}
