"use client"
import { Composition } from "./index"
import { useState } from "react"
export default function Fixture() {
  const [items, setItems] = useState([
    {
      id: "0",
      label: "Email digest",
      help: "Receive a weekly summary by email.",
      enabled: true,
    },
    {
      id: "1",
      label: "In-app alerts",
      help: "Show activity notices in your workspace.",
      enabled: false,
    },
  ])
  const [message, save] = useState("")
  return (
    <Composition
      navigation={{
        title: "Settings sections",
        selected: "/gallery/admin/original/settings/notification-preferences",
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
      channels={{
        title: "Delivery channels",
        preferences: items,
        onChange: (id, value) =>
          setItems(
            items.map((i) => (i.id === id ? { ...i, enabled: value } : i))
          ),
        onSave: () => save("Preferences saved"),
        feedback: message,
      }}
    />
  )
}
