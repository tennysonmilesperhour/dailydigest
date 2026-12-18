import type { Metadata } from "next";
import "./globals.css";

// This is what fixes the text-message link preview.
// Title and description here are exactly what shows in iMessage / social cards.
export const metadata: Metadata = {
  // Makes the relative image path below resolve to an absolute URL.
  metadataBase: new URL("https://dailydigest-pi.vercel.app"),
  title: "The Daily Dump",
  description: "The Daily Dump",
  openGraph: {
    title: "The Daily Dump",
    description: "The Daily Dump",
    type: "website",
    images: [{ url: "/og.png", width: 1200, height: 630, alt: "The Daily Dump" }],
  },
  twitter: {
    card: "summary_large_image",
    title: "The Daily Dump",
    description: "The Daily Dump",
    images: ["/og.png"],
  },
  icons: {
    icon: "/favicon.ico",
  },
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
