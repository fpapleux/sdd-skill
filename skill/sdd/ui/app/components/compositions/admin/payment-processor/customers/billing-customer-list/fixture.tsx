"use client"
import { Composition } from "./index"

export default function Fixture() {
  return (
    <Composition
      customers={{
        title: "Billing customers",
        identityLabel: "Account",
        records: [
          {
            id: "1",
            name: "Lantern Studio",
            status: "Active",
            facts: [
              ["Contact", "Mae Ellis"],
              ["Balance", "$0.00"],
              ["Plan", "Studio"],
            ],
            description: "Pays by corporate card on a monthly schedule.",
          },
          {
            id: "2",
            name: "Cedar Assembly",
            status: "Active",
            facts: [
              ["Contact", "Noa Ross"],
              ["Balance", "$1,680.00"],
              ["Plan", "Enterprise"],
            ],
            description: "Annual contract with bank settlement.",
          },
          {
            id: "3",
            name: "Rowan Press",
            status: "Past due",
            facts: [
              ["Contact", "Kit Lowe"],
              ["Balance", "$95.00"],
              ["Plan", "Core"],
            ],
            description: "Review delivery of the most recent invoice.",
          },
        ],
        mode: "table",
        filterDate: false,
      }}
    />
  )
}
