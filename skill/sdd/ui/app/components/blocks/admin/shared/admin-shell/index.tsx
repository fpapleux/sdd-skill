"use client"

import { type ReactNode } from "react"
import { AppShell, type NavItem } from "@/components/layout"

export function AdminShell({
  brand,
  brandHref,
  nav,
  utilities,
  children,
}: {
  brand: string
  brandHref?: string
  nav: NavItem[]
  utilities: ReactNode
  children: ReactNode
}) {
  return (
    <div data-block="shared/admin-shell">
      <AppShell
        brand={brand}
        brandHref={brandHref}
        nav={nav}
        utilities={utilities}
      >
        {children}
      </AppShell>
    </div>
  )
}
