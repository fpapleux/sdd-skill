"use client"
import Link from "next/link"
import { useState } from "react"
import { Badge } from "@/components/ui/badge"
import { Panel } from "@/components/blocks/admin/surfaces"
import { ListToolbar } from "@/components/blocks/admin/shared/list-toolbar"
import { ResultsTable } from "@/components/blocks/admin/shared/results-table"
import { type Order, money } from "@/components/blocks/admin/ecommerce/records"

export function RecentOrders({
  orders,
  title = "Recent orders",
}: {
  orders: Order[]
  title?: string
}) {
  const [q, setQ] = useState("")
  const matches = orders.filter((o) =>
    (o.id + " " + o.customer).toLowerCase().includes(q.toLowerCase())
  )
  return (
    <Panel id="ecommerce/dashboard/recent-orders" title={title}>
      <ListToolbar label="Find a transaction" query={q} onQuery={setQ} />
      <ResultsTable
        rows={matches}
        pageSize={3}
        rowKey={(o) => o.id}
        columns={[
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
            align: "end",
            cell: (o) => money(o.total),
          },
        ]}
      />
    </Panel>
  )
}
