"use client"
import { Composition } from "./index"

export default function Fixture() {
  return (
    <Composition
      organization={{
        title: "Cedar Assembly Group",
        facts: [
          ["Agreement", "Enterprise annual"],
          ["Contract owner", "Noa Ross"],
          ["Renewal", "9 December 2027"],
        ],
      }}
      metrics={{
        metrics: [
          {
            label: "Contract value",
            value: "$1,680.00",
            comparison: "Annual commitment",
          },
          {
            label: "Cost centers",
            value: "2",
            comparison: "Consolidated billing",
          },
          { label: "Seats", value: "18", comparison: "Across both units" },
        ],
      }}
      units={{
        title: "Cost centers",
        identityLabel: "Unit",
        records: [
          {
            id: "1",
            name: "Research",
            status: "Active",
            facts: [
              ["Billing owner", "Noa Ross"],
              ["Seats", "12"],
            ],
            description: "Workshops and field research.",
          },
          {
            id: "2",
            name: "Studio",
            status: "Active",
            facts: [
              ["Billing owner", "Mae Ellis"],
              ["Seats", "6"],
            ],
            description: "Studio coordination and tooling.",
          },
        ],
        mode: "table",
        filterDate: false,
      }}
    />
  )
}
