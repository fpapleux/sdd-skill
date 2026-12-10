"use client"
import { Composition } from "./index"

export default function Fixture() {
  return (
    <Composition
      health={{
        metrics: [
          {
            label: "Active subscriptions",
            value: "2",
            comparison: "Of 3 agreements",
          },
          {
            label: "At-risk revenue",
            value: "$95.00",
            comparison: "Monthly recurring",
          },
          {
            label: "Next renewal",
            value: "10 January",
            comparison: "Lantern Studio",
          },
        ],
      }}
      subscriptions={{
        title: "Subscriptions",
        detailActionLabel: "View subscription details",
        identityLabel: "Plan",
        records: [
          {
            id: "1",
            name: "Studio monthly",
            status: "Active",
            facts: [
              ["Subscriber", "Lantern Studio"],
              ["Amount", "$240.00 / month"],
              ["Renews", "10 Jan"],
            ],
            sortValues: { Amount: 240.0, Renews: "2027-01-10" },
            description: "Studio workspace with five seats.",
          },
          {
            id: "2",
            name: "Enterprise annual",
            status: "Active",
            facts: [
              ["Subscriber", "Cedar Assembly"],
              ["Amount", "$1,680.00 / year"],
              ["Renews", "09 Dec 2027"],
            ],
            sortValues: { Amount: 1680.0, Renews: "2027-12-09" },
            description: "Annual workspace contract with support.",
          },
          {
            id: "3",
            name: "Core monthly",
            status: "Past due",
            facts: [
              ["Subscriber", "Rowan Press"],
              ["Amount", "$95.00 / month"],
              ["Renews", "08 Jan"],
            ],
            sortValues: { Amount: 95.0, Renews: "2027-01-08" },
            description: "One failed payment. Contact the account owner.",
          },
        ],
        mode: "table",
        filterDate: false,
      }}
    />
  )
}
