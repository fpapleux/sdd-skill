"use client"
import { Composition } from "./index"
import {
  orders,
  customers,
  shipments,
  stages,
} from "@/components/compositions/admin/ecommerce/commerce-data"

export default function Fixture({ record }: { record?: string }) {
  const order = orders.find((o) => o.id === record) ?? orders[0]
  const customer = customers.find((c) => c.id === order.customerId)!
  const shipment = shipments[orders.indexOf(order)]
  return (
    <Composition
      progress={{ stages: stages, current: stages.indexOf(order.stage) }}
      summary={{ order: order, settlement: "Paid" }}
      context={{ customer: customer, shipment: shipment }}
    />
  )
}
