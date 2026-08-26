import type { Metadata } from 'next';
import './globals.css';

export const metadata: Metadata = {
  title: 'Follow the Money — Nature Finance',
  description: 'A living research database studying real financial structures that channel capital towards Nature and the economics behind them.',
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return <html lang="en"><body>{children}</body></html>;
}
