"use client"
import { Composition } from "./index"

export default function Fixture() {
  return (
    <Composition
      account={{
        title: "Lantern Studio",
        facts: [
          ["Billing contact", "Mae Ellis"],
          ["Open balance", "$0.00"],
          ["Plan", "Studio monthly"],
        ],
      }}
      methods={{
        title: "Default payment method",
        facts: [
          ["Type", "Corporate card"],
          ["Number", "•••• 4242"],
          ["Expiry", "09 / 29"],
        ],
      }}
      invoices={{
        title: "Lantern invoices",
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
            description: "Studio services, two consulting hours at $120.00.",
          },
        ],
        mode: "table",
        filterDate: false,
      }}
    />
  )
}
