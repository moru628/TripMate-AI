import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "TripMate — Your AI Travel Companion",
  description:
    "Plan your next adventure with personalized AI-powered travel itineraries.",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {

  return (
    <html lang="en">
      <body>
        {children}
      </body>
    </html>
  );
}