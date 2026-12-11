"use client"
import { Composition } from "./index"
import {
  orders,
  stages,
} from "@/components/compositions/admin/ecommerce/commerce-data"
import Link from "next/link"
import { useState } from "react"
import { Badge } from "@/components/ui/badge"

import { money } from "@/components/blocks/admin/ecommerce/records"
import { OrderControls } from "@/components/blocks/admin/ecommerce/orders/order-list-controls"
export default function Fixture() {
  const [query, setQuery] = useState("")
  const [stage, setStage] = useState("All")
  const [filter, setFilter] = useState("All")
  const [date, setDate] = useState("")

  const rows = orders.filter(
    (o) =>
      (stage === "All" || o.stage === stage) &&
      (filter === "All" || o.source === filter) &&
      o.date >= date &&
      (o.id + " " + o.customer).toLowerCase().includes(query.toLowerCase())
  )
  return (
    <Composition
      filters={{
        count: rows.length,
        onReset: () => {
          setDate("")
          setFilter("All")
          setStage("All")
          setQuery("")
        },
        children: (
          <>
            <OrderControls
              stages={["All", ...stages]}
              stage={stage}
              onStage={setStage}
              query={query}
              onQuery={setQuery}
              filter={filter}
              options={["All", "Online", "Retail"]}
              onFilter={setFilter}
              date={date}
              onDate={setDate}
              count={rows.length}
            />
          </>
        ),
      }}
      records={{
        title: "Pipeline",
        description: rows.length + " results",
        children: (
          <>
            {rows.map((o) => (
              <div
                key={o.id}
                className="flex flex-wrap justify-between gap-2 border-b-(length:--border-width) py-2"
              >
                <div>
                  <Link href={o.href}>{o.id}</Link>
                  <p className="text-xs text-muted-foreground">
                    {o.customer} · {o.source}
                  </p>
                </div>
                <Badge variant="outline">{o.stage}</Badge>
                <strong>{money(o.total)}</strong>
              </div>
            ))}
            {!rows.length && <p>No matching orders</p>}
          </>
        ),
      }}
    />
  )
}
