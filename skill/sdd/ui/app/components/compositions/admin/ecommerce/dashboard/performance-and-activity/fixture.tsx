"use client"
import { Composition } from "./index"
import {
  stages,
  orders,
  events,
} from "@/components/compositions/admin/ecommerce/commerce-data"

export default function Fixture() {
  return (
    <Composition
      trend={{
        label: "Orders this week",
        value: "47",
        comparison: "+6 from last week",
        series: [5, 4, 8, 7, 5, 9, 9],
      }}
      pipeline={{
        title: "Order pipeline",
        items: stages.map((label) => ({
          label,
          count: orders.filter((o) => o.stage === label).length,
        })),
      }}
      transactions={{ title: "Transactions", orders: orders }}
      activity={{ events: events }}
    />
  )
}
