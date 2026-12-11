"use client"
import { Composition } from "./index"
import { FactPanel } from "@/components/compositions/admin/record-regions"
import { RecordCollection } from "@/components/compositions/admin/record-regions"
import { EventTimeline } from "@/components/blocks/admin/shared/event-timeline"

export default function Fixture() {
  return (
    <Composition
      summary={{
        title: "Studio monthly",
        facts: [
          ["Price", "$240.00 / month"],
          ["Status", "Active"],
          ["Billing", "On enrollment anniversary"],
        ],
      }}
      details={{
        sections: [
          {
            label: "Transactions",
            content: (
              <RecordCollection
                title="Plan transactions"
                identityLabel="Transaction"
                records={[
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
                    description: "Captured on the studio plan.",
                    date: "2026-12-10",
                  },
                ]}
              />
            ),
          },
          {
            label: "Subscribers",
            content: (
              <RecordCollection
                title="Subscribers"
                identityLabel="Account"
                records={[
                  {
                    id: "1",
                    name: "Lantern Studio",
                    status: "Active",
                    facts: [
                      ["Contact", "Mae Ellis"],
                      ["Balance", "$0.00"],
                      ["Plan", "Studio"],
                    ],
                    description:
                      "Pays by corporate card on a monthly schedule.",
                  },
                ]}
              />
            ),
          },
          {
            label: "Discounts",
            content: (
              <FactPanel
                title="Launch discount"
                facts={[
                  ["Code", "FIELD10"],
                  ["Reduction", "10% for 3 months"],
                ]}
              />
            ),
          },
          {
            label: "Activity",
            content: (
              <EventTimeline
                events={[
                  {
                    id: "0",
                    title: "Plan updated",
                    context: "Billing interval set to monthly.",
                    iso: "2026-12-10T09:30:00Z",
                    time: "09:30 UTC",
                  },
                ]}
              />
            ),
          },
        ],
      }}
    />
  )
}
