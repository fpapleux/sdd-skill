"use client"
import { Composition } from "./index"
import {
  metrics,
  stages,
  orders,
} from "@/components/compositions/admin/ecommerce/commerce-data"

export default function Fixture() {
  return (
    <Composition
      summary={{ metrics: metrics }}
      fulfillment={{
        title: "Fulfillment queues",
        items: stages.map((label) => ({
          label,
          count: orders.filter((o) => o.stage === label).length,
        })),
      }}
      orders={{ orders: orders }}
    />
  )
}
