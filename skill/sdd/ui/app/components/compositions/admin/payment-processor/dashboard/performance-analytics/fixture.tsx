"use client"
import { Composition } from "./index"
import { useState } from "react"
import { Choice } from "@/components/blocks/admin/surfaces"
const months: Record<
  string,
  {
    metrics: { label: string; value: string; comparison: string }[]
    countries: { label: string; count: number }[]
    outcomes: { label: string; count: number }[]
  }
> = {
  December: {
    metrics: [
      { label: "Approval rate", value: "97.8%", comparison: "December" },
      { label: "Volume", value: "$24,100", comparison: "December" },
      { label: "Completed charges", value: "412", comparison: "December" },
    ],
    countries: [
      { label: "Belgium", count: 9400 },
      { label: "France", count: 8100 },
      { label: "Germany", count: 6600 },
    ],
    outcomes: [
      { label: "Captured", count: 412 },
      { label: "Abandoned", count: 36 },
      { label: "Declined", count: 9 },
    ],
  },
  November: {
    metrics: [
      { label: "Approval rate", value: "96.1%", comparison: "November" },
      { label: "Volume", value: "$19,500", comparison: "November" },
      { label: "Completed charges", value: "348", comparison: "November" },
    ],
    countries: [
      { label: "Belgium", count: 7300 },
      { label: "France", count: 6800 },
      { label: "Germany", count: 5400 },
    ],
    outcomes: [
      { label: "Captured", count: 348 },
      { label: "Abandoned", count: 39 },
      { label: "Declined", count: 14 },
    ],
  },
}
export default function Fixture() {
  const [period, setPeriod] = useState("December")
  return (
    <Composition
      period={{
        title: "Reporting period",
        children: (
          <Choice
            label="Reporting period"
            options={["December", "November"]}
            value={period}
            onChange={setPeriod}
          />
        ),
      }}
      metrics={{ metrics: months[period].metrics }}
      countries={{
        title: "Payment volume by market",
        items: months[period].countries,
      }}
      funnel={{ title: "Checkout outcomes", items: months[period].outcomes }}
    />
  )
}
