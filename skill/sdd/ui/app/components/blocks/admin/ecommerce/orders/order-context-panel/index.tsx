"use client"
import Link from "next/link"
import { Panel, Facts } from "@/components/blocks/admin/surfaces"
import {
  type Customer,
  type Shipment,
} from "@/components/blocks/admin/ecommerce/records"

export function OrderContext({
  customer,
  shipment,
}: {
  customer: Customer
  shipment: Shipment
}) {
  return (
    <Panel id="ecommerce/orders/order-context-panel" title="Related records">
      <Facts
        items={[
          [
            "Customer",
            <Link key="customer" href={customer.href}>
              {customer.name}
            </Link>,
          ],
          [
            "Shipment",
            <Link key="shipment" href={shipment.href}>
              {shipment.id}
            </Link>,
          ],
          ["Ship to", customer.address],
        ]}
      />
    </Panel>
  )
}
