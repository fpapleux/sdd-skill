"use client"
import { Composition } from "./index"

export default function Fixture() {
  return (
    <Composition
      document={{
        number: "INV-2041",
        sender: "Field Office Studio",
        client: "Lantern Studio",
        status: "Paid",
        due: "10 Dec",
        lines: [
          {
            id: "service",
            description: "Studio services",
            quantity: 2,
            rate: 120,
          },
        ],
      }}
      payment={{
        title: "Payment context",
        status: "Paid",
        events: [
          {
            title: "Card payment captured",
            time: "10:24",
            detail: "TX-721 · card ending 4242 · $240.00",
          },
          {
            title: "Settlement scheduled",
            time: "10:28",
            detail: "Funds available on 12 December.",
          },
        ],
      }}
    />
  )
}
