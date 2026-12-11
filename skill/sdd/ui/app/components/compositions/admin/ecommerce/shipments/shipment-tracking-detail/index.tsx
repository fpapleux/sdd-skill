"use client"

import type { ComponentProps } from "react"
import { Grid } from "@/components/layout"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { TrackingSummary } from "@/components/blocks/admin/ecommerce/shipments/shipment-tracking-summary"
import { ShipmentProgress } from "@/components/blocks/admin/ecommerce/shipments/shipment-progress"
import { ShipmentTimeline } from "@/components/blocks/admin/ecommerce/shipments/shipment-activity-timeline"
export function Composition({
  tracking,
  progress,
  timeline,
}: {
  tracking: ComponentProps<typeof TrackingSummary>
  progress: ComponentProps<typeof ShipmentProgress>
  timeline: ComponentProps<typeof ShipmentTimeline>
}) {
  return (
    <AdminComposition id="ecommerce/shipments/shipment-tracking-detail">
      <Grid columns="two">
        <TrackingSummary {...tracking} />
        <ShipmentProgress {...progress} />
      </Grid>
      <ShipmentTimeline {...timeline} />
    </AdminComposition>
  )
}
