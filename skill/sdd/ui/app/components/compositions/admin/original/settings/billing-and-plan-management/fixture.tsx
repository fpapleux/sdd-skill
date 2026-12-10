"use client"
import { Composition } from "./index"
import { useState } from "react"
import { Choice } from "@/components/blocks/admin/surfaces"
import { Facts } from "@/components/blocks/admin/surfaces"
export default function Fixture() {
  const [plan, choose] = useState("Studio")
  return (
    <Composition
      navigation={{
        title: "Settings sections",
        selected:
          "/gallery/admin/original/settings/billing-and-plan-management",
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
      payment={{
        title: "Payment details",
        facts: [
          ["Method", "Visa ending 4242"],
          ["Invoice email", "billing@example.test"],
          ["Billing cycle", "Monthly"],
        ],
      }}
      plan={{
        title: "Current plan",
        children: (
          <>
            <Facts
              items={[
                ["Plan", plan],
                ["Monthly amount", plan === "Studio" ? "€24" : "€60"],
                ["Included seats", plan === "Studio" ? "5" : "15"],
              ]}
            />
            <Choice
              label="Change plan"
              value={plan}
              onChange={choose}
              options={["Studio", "Team"]}
            />
          </>
        ),
      }}
    />
  )
}
