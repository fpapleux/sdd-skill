"use client"
import { Composition } from "./index"

export default function Fixture() {
  return (
    <Composition
      balances={{
        metrics: [
          {
            label: "Available balance",
            value: "$18,420.00",
            comparison: "Settled USD funds",
          },
          {
            label: "In transit",
            value: "$1,680.00",
            comparison: "Expected 12 Dec",
          },
          {
            label: "Pending fees",
            value: "$48.00",
            comparison: "Current settlement cycle",
          },
        ],
      }}
      volume={{
        title: "Processing volume",
        unit: "USD",
        periods: [
          {
            name: "This week",
            points: [
              { label: "Mon", current: 670, previous: 540 },
              { label: "Tue", current: 930, previous: 950 },
              { label: "Wed", current: 810, previous: 720 },
            ],
          },
          {
            name: "Last week",
            points: [
              { label: "Mon", current: 540, previous: 450 },
              { label: "Tue", current: 950, previous: 890 },
              { label: "Wed", current: 720, previous: 620 },
            ],
          },
        ],
      }}
      methods={{
        title: "Payment methods",
        items: [
          { label: "Card", count: 64 },
          { label: "Bank transfer", count: 28 },
          { label: "Wallet", count: 8 },
        ],
      }}
    />
  )
}
