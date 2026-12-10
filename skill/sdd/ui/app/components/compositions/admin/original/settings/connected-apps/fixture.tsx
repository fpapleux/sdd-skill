"use client"
import { Composition } from "./index"
import { useState } from "react"
export default function Fixture() {
  const [calendar, setCalendar] = useState(true)
  const [storage, setStorage] = useState(false)
  return (
    <Composition
      navigation={{
        title: "Settings sections",
        selected: "/gallery/admin/original/settings/connected-apps",
        sections: [
          {
            label: "General",
            href: "/gallery/admin/original/settings/settings-form",
          },
          {
            label: "Billing and plans",
            href: "/gallery/admin/original/settings/billing-and-plan-management",
          },
          {
            label: "Connected apps",
            href: "/gallery/admin/original/settings/connected-apps",
          },
          {
            label: "Notifications",
            href: "/gallery/admin/original/settings/notification-preferences",
          },
        ],
      }}
      calendar={{
        name: "Studio calendar",
        details: "Sync due dates to a shared calendar.",
        connected: calendar,
        onToggle: () => setCalendar(!calendar),
      }}
      storage={{
        name: "Archive drive",
        details: "Store approved project exports.",
        connected: storage,
        onToggle: () => setStorage(!storage),
      }}
    />
  )
}
