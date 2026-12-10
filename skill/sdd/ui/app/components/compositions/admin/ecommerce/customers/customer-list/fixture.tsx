"use client"
import { Composition } from "./index"
import { customers } from "@/components/compositions/admin/ecommerce/commerce-data"
import { useState } from "react"
import { Grid } from "@/components/layout"

import { money } from "@/components/blocks/admin/ecommerce/records"

import { CustomerSummary } from "@/components/blocks/admin/ecommerce/customers/customer-summary-card"
export default function Fixture() {
  const [query, setQuery] = useState("")
  const [stage, setStage] = useState("All")
  const [filter, setFilter] = useState("All")
  const [date, setDate] = useState("")
  const rows = customers.filter(
    (c) =>
      (stage === "All" || stage === c.segment) &&
      (filter === "All" ||
        (filter === "$1,000+" ? c.spend >= 1000 : c.spend < 1000)) &&
      c.latest >= date &&
      (c.name + " " + c.email).toLowerCase().includes(query.toLowerCase())
  )
  return (
    <Composition
      metrics={{
        metrics: [
          {
            label: "Accounts",
            value: String(customers.length),
            comparison: "Active in March",
          },
          {
            label: "Studio accounts",
            value: "2",
            comparison: "Two of three accounts",
          },
          {
            label: "Lifetime sales",
            value: money(customers.reduce((s, c) => s + c.spend, 0)),
            comparison: "All active accounts",
          },
        ],
      }}
      controls={{
        stages: ["All", "Studio", "Retail"],
        stage: stage,
        onStage: setStage,
        query: query,
        onQuery: setQuery,
        filter: filter,
        options: ["All", "Under $1,000", "$1,000+"],
        onFilter: setFilter,
        date: date,
        onDate: setDate,
        count: rows.length,
      }}
      cards={
        <Grid columns="three">
          {rows.map((c) => (
            <CustomerSummary key={c.id} customer={c} />
          ))}
          {!rows.length && <p>No matching customers</p>}
        </Grid>
      }
    />
  )
}
