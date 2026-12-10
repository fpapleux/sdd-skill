"use client"

import { Badge } from "@/components/ui/badge"
import { Panel, Facts } from "@/components/blocks/admin/surfaces"
import { type Customer } from "@/components/blocks/admin/ecommerce/records"

export function CustomerDetails({ customer: c }: { customer: Customer }) {
  return (
    <div
      data-block="ecommerce/customers/customer-details-panel"
      className="grid gap-4"
    >
      <Panel title="Account" description={c.id}>
        <Badge>{c.segment}</Badge>
      </Panel>
      <Panel title="Contact">
        <Facts
          items={[
            ["Email", c.email],
            ["Phone", c.phone],
          ]}
        />
      </Panel>
      <Panel title="Shipping">
        <p>{c.address}</p>
      </Panel>
    </div>
  )
}
