import type { Metadata } from "next";
import "./globals.css";
export const metadata: Metadata = { description: "Warehouse IQ research analytics workspace. Historical forecasting evidence and public methodology. Local thirteen-page workspace.", icons: { icon: "/brand-mark.svg" } };
export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {return <html lang="en"><body>{children}</body></html>;}
