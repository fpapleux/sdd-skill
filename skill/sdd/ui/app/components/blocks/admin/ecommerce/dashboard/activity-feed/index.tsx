"use client"

import { type ComponentProps } from "react"
import { Panel } from "@/components/blocks/admin/surfaces"
import { EventTimeline } from "@/components/blocks/admin/shared/event-timeline"
export function ActivityFeed({ events }: ComponentProps<typeof EventTimeline>) {
  return (
    <Panel id="ecommerce/dashboard/activity-feed" title="Store activity">
      <EventTimeline events={events} />
    </Panel>
  )
}
