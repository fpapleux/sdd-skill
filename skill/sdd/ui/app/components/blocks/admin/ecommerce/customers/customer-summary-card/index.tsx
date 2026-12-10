"use client"

import { RecordCard } from "@/components/blocks/admin/shared/record-card"
import {
  type Customer,
  money,
} from "@/components/blocks/admin/ecommerce/records"

export function CustomerSummary({ customer: c }: { customer: Customer }) {
  return (
    <div data-block="ecommerce/customers/customer-summary-card">
      <RecordCard
        name={c.name}
        href={c.href}
        status={c.segment}
        facts={[
          ["Contact", c.email],
          ["Orders", c.orders],
          ["Average order", money(c.orders ? c.spend / c.orders : 0)],
          ["Latest order", c.latest],
        ]}
      />
    </div>
  )
}
