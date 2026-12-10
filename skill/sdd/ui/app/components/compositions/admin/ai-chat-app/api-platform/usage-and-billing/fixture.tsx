"use client"
import { Composition } from "./index"
import { useState } from "react"
import { Choice } from "@/components/blocks/admin/surfaces"
export default function Fixture() {
  const [selected, select] = useState("This week")

  return (
    <Composition
      period={{
        title: "Usage period",
        children: (
          <Choice
            label="Period"
            options={["This week", "Last week"]}
            value={selected}
            onChange={select}
          />
        ),
      }}
      metrics={{
        metrics: [
          {
            label: "Requests",
            value: selected === "This week" ? "1,420" : "1,080",
            comparison: "Selected period",
          },
          {
            label: "Credit spend",
            value: selected === "This week" ? "$28.40" : "$21.60",
            comparison: "Usage credits",
          },
        ],
      }}
      activity={{
        title: "Request activity",
        items: [
          { label: "Drafting", count: selected === "This week" ? 920 : 700 },
          { label: "Synthesis", count: selected === "This week" ? 500 : 380 },
        ],
      }}
    />
  )
}
