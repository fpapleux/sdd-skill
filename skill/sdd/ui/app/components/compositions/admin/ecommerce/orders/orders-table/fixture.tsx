"use client"
import { Composition } from "./index"
import {
  orders,
  stages,
} from "@/components/compositions/admin/ecommerce/commerce-data"
import Link from "next/link"
import { useState } from "react"
import { Badge } from "@/components/ui/badge"
import { useRouter } from "next/navigation"
import { RowActions } from "@/components/blocks/admin/shared/record-row-actions"

import { money } from "@/components/blocks/admin/ecommerce/records"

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
  const [asc, setAsc] = useState(false)
  const router = useRouter()
  const sorted = [...rows].sort((a, b) =>
    asc ? a.total - b.total : b.total - a.total
  )
  return (
    <Composition
      controls={{
        stages: ["All", ...stages],
        stage: stage,
        onStage: setStage,
        query: query,
        onQuery: setQuery,
        filter: filter,
        options: ["All", "Online", "Retail"],
        onFilter: setFilter,
        date: date,
        onDate: setDate,
        count: rows.length,
      }}
      results={{
        rows: sorted,
        rowKey: (o) => o.id,
        columns: [
          {
            key: "id",
            header: "Order",
            cell: (o) => <Link href={o.href}>{o.id}</Link>,
          },
          { key: "customer", header: "Customer" },
          {
            key: "stage",
            header: "Stage",
            cell: (o) => <Badge variant="outline">{o.stage}</Badge>,
          },
          {
            key: "total",
            header: "Total",
            onSort: () => setAsc(!asc),
            sortDirection: asc ? "ascending" : "descending",
            cell: (o) => money(o.total),
          },
          {
            key: "actions",
            header: "Actions",
            cell: (o) => (
              <RowActions
                label={"Actions for " + o.id}
                actions={[
                  {
                    name: "Track fulfillment",
                    run: () =>
                      router.push(
                        "/gallery/admin/ecommerce/orders/fulfillment-tracking?record=" +
                          o.id
                      ),
                  },
                ]}
              />
            ),
          },
        ],
      }}
    />
  )
}
