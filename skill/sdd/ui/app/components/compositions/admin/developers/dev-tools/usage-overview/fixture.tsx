"use client"
import { Composition } from "./index"
import { useState } from "react"
import { Choice } from "@/components/blocks/admin/surfaces"
export default function Fixture() {
  const [period, setPeriod] = useState("Last 7 days")
  const month = period === "Last 30 days"
  return (
    <Composition
      period={{
        title: "Reporting window",
        children: (
          <Choice
            label="Usage period"
            value={period}
            onChange={setPeriod}
            options={["Last 7 days", "Last 30 days"]}
          />
        ),
      }}
      metrics={{
        metrics: [
          {
            label: "Requests",
            value: month ? "42,300" : "9,240",
            comparison: "Across endpoints",
          },
          {
            label: "Success rate",
            value: month ? "99.4%" : "99.7%",
            comparison: "Completed requests",
          },
          {
            label: "Median latency",
            value: month ? "128 ms" : "121 ms",
            comparison: "All routes",
          },
        ],
      }}
      breakdown={{
        title: "Requests by endpoint",
        items: [
          { label: "Documents", count: month ? 31500 : 7090 },
          { label: "Reviews", count: month ? 10800 : 2150 },
        ],
      }}
    />
  )
}
