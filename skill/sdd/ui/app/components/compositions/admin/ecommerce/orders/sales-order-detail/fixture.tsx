"use client"
import { Composition } from "./index"
import {
  orders,
  customers,
  shipments,
  orderLines,
} from "@/components/compositions/admin/ecommerce/commerce-data"
import { useState } from "react"
import { Facts } from "@/components/blocks/admin/surfaces"

export default function Fixture({ record }: { record?: string }) {
  const order = orders.find((o) => o.id === record) ?? orders[0]
  const customer = customers.find((c) => c.id === order.customerId)!
  const shipment = shipments[orders.indexOf(order)]
  const [notes, setNotes] = useState([
    {
      id: "n1",
      title: "Gift receipt requested",
      context: "Mara · Support",
      time: "16 Mar · 11:00 UTC",
      iso: "2026-03-16T11:00:00Z",
    },
  ])
  return (
    <Composition
      summary={{ order: order, settlement: "Paid" }}
      lines={{ lines: orderLines(order) }}
      context={{ customer: customer, shipment: shipment }}
      terms={{
        title: "Payment terms",
        children: (
          <>
            <Facts
              items={[
                ["Terms", "Due on receipt"],
                ["Currency", "USD"],
              ]}
            />
          </>
        ),
      }}
      notes={{
        notes: notes,
        onPost: (text) => {
          const date = new Date()
          setNotes((v) => [
            {
              id: crypto.randomUUID(),
              title: text,
              context: "Studio operator",
              time: date.toLocaleTimeString(),
              iso: date.toISOString(),
            },
            ...v,
          ])
        },
      }}
    />
  )
}
