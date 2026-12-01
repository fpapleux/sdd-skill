import type { Metadata } from "next"

import "./globals.css"
import { AppProviders } from "@/components/layout"

export const metadata: Metadata = {
  title: "App",
  description: "Built with the SDD UI standard.",
}

export default function RootLayout({
  children,
}: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="en" suppressHydrationWarning>
      <body>
        <AppProviders>{children}</AppProviders>
      </body>
    </html>
  )
}
