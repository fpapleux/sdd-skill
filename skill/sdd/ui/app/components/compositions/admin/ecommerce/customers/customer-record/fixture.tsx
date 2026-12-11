"use client"
import { Composition } from "./index"
import {
  customers,
  orders,
} from "@/components/compositions/admin/ecommerce/commerce-data"
import { Panel } from "@/components/blocks/admin/surfaces"

import { ActivityFeed } from "@/components/blocks/admin/ecommerce/dashboard/activity-feed"
import { RecentOrders } from "@/components/blocks/admin/ecommerce/dashboard/recent-orders"

export default function Fixture({ record }: { record?: string }) {
  const customer = customers.find((c) => c.id === record) ?? customers[0]
  return (
    <Composition
      history={{
        sections: [
          {
            label: "Purchases",
            content: (
              <RecentOrders
                title="Purchases"
                orders={orders.filter((o) => o.customerId === customer.id)}
              />
            ),
          },
          {
            label: "Reviews",
            content: (
              <Panel title="Customer reviews">
                <p>★★★★★ · Field folio</p>
                <p>“Beautiful binding.”</p>
              </Panel>
            ),
          },
          {
            label: "Activity",
            content: (
              <ActivityFeed
                events={[
                  {
                    id: "visit",
                    title: "Order received",
                    context: customer.name,
                    time: customer.latest,
                    iso: customer.latest,
                  },
                ]}
              />
            ),
          },
        ],
      }}
      account={{ customer: customer }}
    />
  )
}
