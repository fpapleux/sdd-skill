"use client"
import { Composition } from "./index"

export default function Fixture() {
  return (
    <Composition
      transactions={{
        title: "Transactions",
        detailActionLabel: "View transaction details",
        identityLabel: "Transaction",
        records: [
          {
            id: "1",
            name: "TX-721",
            status: "Captured",
            facts: [
              ["Amount", "$240.00"],
              ["Reference", "INV-2041"],
              ["Method", "Card · 4242"],
              ["Date", "10 Dec"],
            ],
            sortValues: { Amount: 240.0, Date: "2026-12-10" },
            description: "Captured on the studio plan.",
            date: "2026-12-10",
          },
          {
            id: "2",
            name: "TX-722",
            status: "Pending",
            facts: [
              ["Amount", "$1,680.00"],
              ["Reference", "INV-2042"],
              ["Method", "Bank transfer"],
              ["Date", "09 Dec"],
            ],
            sortValues: { Amount: 1680.0, Date: "2026-12-09" },
            description: "Awaiting settlement from Cedar Assembly.",
            date: "2026-12-09",
          },
          {
            id: "3",
            name: "TX-723",
            status: "Declined",
            facts: [
              ["Amount", "$95.00"],
              ["Reference", "INV-2043"],
              ["Method", "Card · 1881"],
              ["Date", "08 Dec"],
            ],
            sortValues: { Amount: 95.0, Date: "2026-12-08" },
            description: "The issuer declined the collection attempt.",
            date: "2026-12-08",
          },
        ],
        mode: "table",
        filterDate: true,
      }}
    />
  )
}
