"use client"

import { type ComponentProps } from "react"
import { Panel } from "@/components/blocks/admin/surfaces"
import { EventTimeline } from "@/components/blocks/admin/shared/event-timeline"
export function ShipmentTimeline({
  events,
}: ComponentProps<typeof EventTimeline>) {
  return (
    <Panel
      id="ecommerce/shipments/shipment-activity-timeline"
      title="Tracking history"
    >
      <EventTimeline events={events} />
    </Panel>
  )
}
