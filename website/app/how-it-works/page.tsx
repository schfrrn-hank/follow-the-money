import Link from 'next/link';

export default function HowItWorksPage() {
  return <main className="route-page"><Link href="/" className="back">← Follow the Money</Link><p className="eyebrow">HOW IT WORKS</p><h1>Start with one dollar.</h1><p>Someone provides capital. A structure puts it to work. Nature-related activity is financed. Money may come back. If it does, that money must come from somewhere — and somebody ultimately bears the cost.</p><Link className="button primary" href="/methodology">Read the Methodology →</Link></main>;
}
