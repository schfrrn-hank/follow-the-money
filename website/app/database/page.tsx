import Link from 'next/link';

export default function DatabasePage() {
  return <main className="route-page"><Link href="/" className="back">← Follow the Money</Link><p className="eyebrow">DATABASE</p><h1>Research database</h1><p>The public database route is ready for the approved canonical dataset. No records, filters, or counts are shown before publication.</p></main>;
}
