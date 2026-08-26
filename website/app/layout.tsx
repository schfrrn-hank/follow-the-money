import type { Metadata } from 'next';
import './globals.css';

export const metadata: Metadata = {
  title: 'Follow the Money — Nature Finance, followed to the money',
  description: 'A living research database tracing the financial structures that channel capital into Nature.',
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return <html lang="en"><body>{children}</body></html>;
}
