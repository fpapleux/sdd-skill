"use client"
import { Composition } from "./index"

export default function Fixture() {
  return (
    <Composition
      metrics={{
        metrics: [
          {
            label: "Outstanding",
            value: "$1,775.00",
            comparison: "Two unpaid invoices",
          },
          {
            label: "Overdue",
            value: "$95.00",
            comparison: "One overdue account",
          },
          {
            label: "Collected",
            value: "$240.00",
            comparison: "Current billing period",
          },
        ],
      }}
      invoices={{
        title: "Invoices",
        detailActionLabel: "View invoice details",
        identityLabel: "Invoice",
        records: [
          {
            id: "1",
            name: "INV-2041",
            status: "Paid",
            facts: [
              ["Client", "Lantern Studio"],
              ["Amount", "$240.00"],
              ["Due", "10 Dec"],
            ],
            sortValues: { Amount: 240.0, Due: "2026-12-10" },
            description: "Studio services, two consulting hours at $120.00.",
          },
          {
            id: "2",
            name: "INV-2042",
            status: "Open",
            facts: [
              ["Client", "Cedar Assembly"],
              ["Amount", "$1,680.00"],
              ["Due", "22 Dec"],
            ],
            sortValues: { Amount: 1680.0, Due: "2026-12-22" },
            description: "Fourteen research hours at $120.00.",
          },
          {
            id: "3",
            name: "INV-2043",
            status: "Overdue",
            facts: [
              ["Client", "Rowan Press"],
              ["Amount", "$95.00"],
              ["Due", "08 Dec"],
            ],
            sortValues: { Amount: 95.0, Due: "2026-12-08" },
            description: "Core plan subscription, one monthly seat.",
          },
        ],
        mode: "table",
        filterDate: false,
      }}
    />
  )
}
