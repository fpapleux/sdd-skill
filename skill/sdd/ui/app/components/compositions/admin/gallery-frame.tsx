"use client"

import { useState, type ReactNode } from "react"
import { useRouter, usePathname } from "next/navigation"
import { ShoppingBag } from "lucide-react"
import { CommandPalette } from "@/components/blocks/admin/shared/command-palette"
import { Notifications } from "@/components/blocks/admin/shared/notification-menu"
import { AdminShell } from "@/components/blocks/admin/shared/admin-shell"

export function GalleryFrame({
  children,
  entries,
}: {
  children: ReactNode
  entries: { area: string; name: string; purpose: string; gallery: string }[]
}) {
  const router = useRouter()
  const pathname = usePathname()
  const current = entries.find((e) => e.gallery === pathname)
  const area = current?.area ?? "Ecommerce"
  const local = entries.filter((e) => e.area === area)
  const purposes = [...new Set(local.map((e) => e.purpose))]
  const nav = purposes.map((p) => {
    const option =
      local.find((e) => e.purpose === p && e.gallery === pathname) ??
      local.find((e) => e.purpose === p)!
    return {
      title: p,
      group: area,
      href: option.gallery,
      icon: <ShoppingBag />,
    }
  })
  const [alerts, setAlerts] = useState([
    { id: "dispatch", label: "Dispatch review due" },
  ])
  return (
    <AdminShell
      brand="Admin gallery"
      brandHref="/gallery/admin"
      nav={nav}
      utilities={
        <>
          <CommandPalette
            groups={[...new Set(entries.map((e) => e.area))].map((area) => ({
              label: area,
              commands: entries
                .filter((e) => e.area === area)
                .map((e) => ({
                  label: e.purpose + " · " + e.name,
                  run: () => router.push(e.gallery),
                })),
            }))}
          />
          <Notifications
            items={alerts}
            onDismiss={(id) => setAlerts((a) => a.filter((i) => i.id !== id))}
            onOpen={() =>
              router.push("/gallery/admin/ecommerce/shipments/shipment-queue")
            }
          />
        </>
      }
    >
      {children}
    </AdminShell>
  )
}
