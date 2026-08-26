'use client';

import { useEffect, useRef, useState } from 'react';

type Branch = 'return' | 'no-return' | 'unresolved';
type PublishedRecord = { id: string; name: string; structure: string; geography: string; href?: string };
type CorpusMeasure = { value: string; label: string };

// Publication adapters remain empty until Database & Schema produces approved public output.
const publishedRecords: PublishedRecord[] = [];
const corpusMeasures: CorpusMeasure[] = [];

const states = [
  { title: 'Start with one dollar.', body: 'Take one unit of capital and follow where it goes — and what happens next.', accessible: 'One unit of capital begins a journey through a financial structure.' },
  { title: 'Where can it go?', body: '', accessible: 'The capital provider directs capital into a financial structure through which the money can be organised or deployed.' },
  { title: 'What does it finance?', body: "What activity, asset or intervention related to Nature does the structure's capital actually support?", accessible: 'The map follows capital from the financial structure to the activity, asset or intervention it supports. This relationship does not itself establish ecological impact or success.' },
  { title: 'Do you expect money back?', body: 'Capital entering a financial structure can carry different expectations about money coming back.', accessible: 'These are three equally valid research outcomes. “Not established” describes the available evidence; it does not infer an economic model.' },
  { title: 'Branch consequence', body: '', accessible: 'The selected expectation determines whether the map opens a money-back path, ends without a financial-return path, or leaves the expectation unresolved.' },
  { title: 'What would generate that money?', body: 'Where repayment or return is expected, what economic activity, revenue or payment could support money flowing back?', accessible: 'This question applies only to the Return expected path. The economic source supporting money back is not automatically the investor return itself.' },
  { title: 'Who ultimately pays?', body: 'The actor providing the capital and the actor making the relevant payment may be different.', accessible: 'The map distinguishes capital provision from the payment relationship rather than assuming that the original capital provider is also the payer.' },
  { title: 'What keeps them paying?', body: 'Identifying a payer is not enough: why does the payment exist, and what might sustain it over time?', accessible: 'A reason or binding attaches to the relevant payment relationship; identifying it does not guarantee that a payment continues.' },
] as const;

const outcomes = [
  { value: 'return' as const, label: 'Return expected', text: 'Repayment or financial return is expected.' },
  { value: 'no-return' as const, label: 'No financial return expected', text: 'The capital validly supports Nature without financial return.' },
  { value: 'unresolved' as const, label: 'Not established', text: 'The available evidence does not establish the expectation.' },
];

function MoneyMap({ stage, branch, compact = false }: { stage: number; branch: Branch; compact?: boolean }) {
  const returnPath = stage >= 5 && branch === 'return';
  return (
    <figure className={`money-map stage-${stage} branch-${branch} ${compact ? 'compact' : ''}`} aria-label="Cumulative map of capital provision, deployment, return expectation, economic source, payer, and binding">
      <div className="map-flow">
        <div className="map-node provider"><span>Capital provider</span></div>
        <div className="map-edge edge-capital"><span>capital</span><i aria-hidden="true">↓</i></div>
        <div className="map-node structure"><span>Financial structure</span></div>
        <div className="map-edge edge-deployment"><span>allocation / deployment</span><i aria-hidden="true">↓</i></div>
        <div className="map-node nature"><span>Nature-related activity, asset, or intervention</span></div>
      </div>
      {stage >= 3 && <div className="map-expectation"><span>Return expectation</span><strong>{outcomes.find((item) => item.value === branch)?.label}</strong></div>}
      {returnPath && <div className="map-return">
        <div className={`map-node source ${stage === 5 ? 'current' : ''}`}>Return/revenue source</div>
        <div className="map-edge return-edge"><i aria-hidden="true">↑</i><span>relevant payment / revenue</span></div>
        <div className={`map-node payer ${stage === 6 ? 'current' : ''}`}>Payer</div>
        {stage >= 7 && <div className="map-binding current"><span>Reason / binding</span><small>may sustain the payment; does not guarantee it</small></div>}
      </div>}
      {stage >= 4 && branch === 'no-return' && <p className="map-resolution">Valid complete path · no financial-return loop</p>}
      {stage >= 4 && branch === 'unresolved' && <p className="map-resolution">Expectation unresolved · no return model inferred</p>}
      <figcaption className="sr-only">Capital provision and payment are separate relationships. The capital provider and payer remain separate roles. Deployment does not prove ecological impact, success, or realised cashflow. Unknown, none, and not applicable are not interchangeable.</figcaption>
    </figure>
  );
}

function Header() {
  return <header className="site-header">
    <a className="brand" href="#top" aria-label="Follow the Money home"><span>FTM</span><b>Follow the Money</b><small>Nature Finance</small></a>
    <nav aria-label="Primary navigation">
      <a href="/database">Database</a>
      <a href="/research-analysis">Research &amp; Analysis</a>
      <a href="/how-it-works">How It Works</a>
    </nav>
  </header>;
}

function RecordPreview({ records }: { records: PublishedRecord[] }) {
  const [index, setIndex] = useState(0);
  if (records.length === 0) return null;
  const record = records[index];
  const content = <><span className="record-id">{record.id}</span><h2>{record.name}</h2><dl><div><dt>Structure</dt><dd>{record.structure}</dd></div><div><dt>Geography</dt><dd>{record.geography}</dd></div></dl></>;
  return <aside className="record-preview" aria-label="Published database record preview">
    <article>{record.href ? <a href={record.href}>{content}</a> : content}</article>
    {records.length > 1 && <div className="record-controls"><button type="button" onClick={() => setIndex((index - 1 + records.length) % records.length)} aria-label="Previous record">←</button><span aria-live="polite">{index + 1} of {records.length}</span><button type="button" onClick={() => setIndex((index + 1) % records.length)} aria-label="Next record">→</button></div>}
  </aside>;
}

function CorpusProof({ measures }: { measures: CorpusMeasure[] }) {
  if (measures.length < 2) return null;
  return <section className="corpus-proof" aria-label="Corpus proof">{measures.slice(0, 4).map((measure) => <div key={measure.label}><strong>{measure.value}</strong><span>{measure.label}</span></div>)}</section>;
}

export default function Home() {
  const [stage, setStage] = useState(0);
  const [branch, setBranch] = useState<Branch>('return');
  const stateRefs = useRef<(HTMLElement | null)[]>([]);

  useEffect(() => {
    const update = () => {
      const threshold = window.innerHeight * 0.46;
      let active = 0;
      stateRefs.current.forEach((node, index) => {
        if (node && node.getBoundingClientRect().top <= threshold) active = index;
      });
      setStage(active);
    };
    update();
    window.addEventListener('scroll', update, { passive: true });
    window.addEventListener('resize', update);
    return () => { window.removeEventListener('scroll', update); window.removeEventListener('resize', update); };
  }, []);

  return <>
    <Header />
    <main id="top">
      <section className={`hero ${publishedRecords.length ? 'with-preview' : ''}`} aria-labelledby="hero-title">
        <div className="hero-copy">
          <p className="eyebrow">FOLLOW THE MONEY</p>
          <h1 id="hero-title">Nature needs capital. <em>Where can it actually go?</em></h1>
          <p className="lede">Follow the Money is a living research database studying real financial structures that channel capital towards Nature and the economics behind them.</p>
          <a className="button primary" href="/database">Explore the Database <span aria-hidden="true">→</span></a>
        </div>
        <RecordPreview records={publishedRecords} />
      </section>
      <CorpusProof measures={corpusMeasures} />

      <section className="why" aria-labelledby="why-title">
        <div className="why-heading">
          <p className="eyebrow">WHY FOLLOW THE MONEY</p>
          <h2 id="why-title">Money doesn&apos;t flow into a financing gap. <em>It flows into structures.</em></h2>
        </div>
        <div className="why-copy">
          <p className="statement">The gap tells us the scale of the need. It doesn&apos;t tell us how financing actually happens.</p>
          <p className="statement">Capital needs an identifiable structure through which it can be organised and deployed towards Nature.</p>
          <p className="boundary">That is where Follow the Money starts. V1 studies financial structures that channel capital towards Nature; it does not attempt to catalogue every organisation, company or individual project in the wider Nature Finance ecosystem.</p>
        </div>
      </section>

      <section className="bridge" aria-label="Nature and Finance perspectives meet at a shared financial structure">
        <article><p className="eyebrow">NATURE SIDE</p><p>For conservation organisations, projects and communities, understanding available finance means understanding what capital can support — and what different forms of capital require.</p></article>
        <div className="bridge-core" aria-label="Shared financial structure"><span>Shared</span><strong>Financial structure</strong></div>
        <article><p className="eyebrow">FINANCE SIDE</p><p>For investors and financial institutions, financing Nature means understanding where value arises, who benefits, and where viable payment relationships might exist.</p></article>
      </section>

      <section className="follow" id="follow-one" aria-labelledby="follow-title">
        <div className="follow-intro">
          <p className="eyebrow">FOLLOW $1</p>
          <h2 id="follow-title">Start with one dollar.</h2>
          <p>Take one unit of capital and follow where it goes — and what happens next.</p>
        </div>
        <div className="desktop-follow">
          <div className="map-sticky"><MoneyMap stage={stage} branch={branch} /></div>
          <div className="state-list">
            {states.map((item, index) => <article key={item.title} ref={(node) => { stateRefs.current[index] = node; }} className={stage === index ? 'active' : ''} aria-labelledby={`state-${index}`}>
              <span className="state-number">{index === 0 ? 'INTRODUCTION' : index === 4 ? 'SELECTED PATH' : `0${index}`}</span>
              {index !== 4 && <h3 id={`state-${index}`}>{item.title}</h3>}
              {item.body && <p>{item.body}</p>}
              {index === 3 && <BranchSelector name="desktop-return-expectation" branch={branch} setBranch={setBranch} />}
              {index === 4 && <p className="branch-label" id={`state-${index}`}>{outcomes.find((item) => item.value === branch)?.label}</p>}
              <p className="sr-only">{item.accessible}</p>
            </article>)}
            <article ref={(node) => { stateRefs.current[8] = node; }} className="completed" aria-label="Completed model">
              <p>Where a relationship cannot be established from the evidence, Follow the Money leaves it unresolved.</p>
            </article>
          </div>
        </div>
        <div className="mobile-follow">
          {states.map((item, index) => <article className="snapshot" key={item.title}>
            <span className="state-number">{index === 0 ? 'INTRODUCTION' : index === 4 ? 'SELECTED PATH' : `0${index}`}</span>
            {index !== 4 && <h3>{item.title}</h3>}
            {item.body && <p>{item.body}</p>}
            {index === 3 && <BranchSelector name="mobile-return-expectation" branch={branch} setBranch={setBranch} />}
            {index === 4 && <p className="branch-label">{outcomes.find((item) => item.value === branch)?.label}</p>}
            <MoneyMap stage={index} branch={branch} compact />
            <p className="sr-only">{item.accessible}</p>
          </article>)}
          <p className="integrity">Where a relationship cannot be established from the evidence, Follow the Money leaves it unresolved.</p>
        </div>
      </section>

      <section className="database-transition" aria-labelledby="database-title">
        <h2 id="database-title">Now follow the money through real structures.</h2>
        <p>Explore the evidence behind how financial structures have sought, or are seeking, to channel capital towards Nature.</p>
        <a className="button light" href="/database">Explore the Database <span aria-hidden="true">→</span></a>
      </section>

      <section className="research-analysis" aria-labelledby="research-title">
        <p className="eyebrow">RESEARCH &amp; ANALYSIS</p>
        <h2 id="research-title">What are we investigating?</h2>
        <p>Research &amp; Analysis looks across the shared evidence base to investigate patterns, differences and open questions that individual structures cannot answer on their own.</p>
        <div className="primary-question"><span>PRIMARY RESEARCH QUESTION</span><strong>Where does money coming back actually come from?</strong></div>
        <details>
          <summary>Other questions we&apos;re investigating</summary>
          <ul><li>Who provides capital — and who ultimately pays?</li><li>Where do Nature Markets create or organise payment relationships?</li><li>Which economics remain prospective, and which become established?</li></ul>
        </details>
      </section>

      <section className="research-method" aria-labelledby="method-title">
        <p className="eyebrow">HOW WE RESEARCH</p>
        <h2 id="method-title">Follow the evidence, too.</h2>
        <p>Follow the Money distinguishes between what sources establish, what remains uncertain, and what we cannot yet know.</p>
        <p>Our research approach, definitions and evidence rules are documented and open to scrutiny.</p>
        <div className="action-row"><a className="button secondary" href="/how-it-works">How It Works <span aria-hidden="true">→</span></a><a className="button secondary" href="/methodology">Read the Methodology <span aria-hidden="true">→</span></a></div>
      </section>
    </main>
    <footer><a className="brand" href="#top"><span>FTM</span><b>Follow the Money</b><small>Nature Finance</small></a><nav aria-label="Footer navigation"><a href="/database">Database</a><a href="/research-analysis">Research &amp; Analysis</a><a href="/how-it-works">How It Works</a><a href="/methodology">Methodology</a></nav></footer>
  </>;
}

function BranchSelector({ name, branch, setBranch }: { name: string; branch: Branch; setBranch: (value: Branch) => void }) {
  return <fieldset className="branch-options">
    <legend className="sr-only">Return expectation</legend>
    {outcomes.map((outcome) => <label key={outcome.value} className={branch === outcome.value ? 'selected' : ''}>
      <input type="radio" name={name} value={outcome.value} checked={branch === outcome.value} onChange={() => setBranch(outcome.value)} />
      <span><strong>{outcome.label}</strong><small>{outcome.text}</small></span>
    </label>)}
  </fieldset>;
}
