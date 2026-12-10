"use client"

import { Badge } from "@/components/ui/badge"
import { Panel, Facts } from "@/components/blocks/admin/surfaces"
import { type Order, money } from "@/components/blocks/admin/ecommerce/records"

export function OrderSummary({
  order,
  settlement,
}: {
  order: Order
  settlement: string
}) {
  return (
    <Panel
      id="ecommerce/orders/order-detail-summary"
      title={order.id}
      description={order.source + " order"}
    >
      <Facts
        items={[
          [
            "Placed",
            <time key="date" dateTime={order.date}>
              {order.date}
            </time>,
          ],
          ["Fulfillment", <Badge key="stage">{order.stage}</Badge>],
          ["Settlement", settlement],
          ["Order total", money(order.total)],
        ]}
      />
    </Panel>
  )
}
