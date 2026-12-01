import {
  HomeIcon,
  LayoutDashboardIcon,
  SettingsIcon,
  UsersIcon,
} from "lucide-react"

import { AppShell } from "@/components/layout"

export default function DashboardLayout({
  children,
}: Readonly<{ children: React.ReactNode }>) {
  return (
    <AppShell
      brand="Acme Inc."
      nav={[
        { title: "Home", href: "/", icon: <HomeIcon /> },
        {
          title: "Dashboard",
          href: "/gallery/templates/dashboard",
          icon: <LayoutDashboardIcon />,
        },
        {
          title: "Customers",
          href: "/gallery/templates/list",
          icon: <UsersIcon />,
        },
        {
          title: "Settings",
          href: "/gallery/templates/settings",
          icon: <SettingsIcon />,
        },
      ]}
    >
      {children}
    </AppShell>
  )
}
