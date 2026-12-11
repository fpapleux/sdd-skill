"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { FactPanel } from "@/components/compositions/admin/record-regions"
import { FormSection } from "@/components/blocks/admin/shared/form-section-card"
import { EventTimeline } from "@/components/blocks/admin/shared/event-timeline"
import { Grid, Stack } from "@/components/layout"
export function Composition({
  balance,
  adjustment,
  activity,
}: {
  balance: ComponentProps<typeof FactPanel>
  adjustment: ComponentProps<typeof FormSection>
  activity: ComponentProps<typeof EventTimeline>
}) {
  return (
    <AdminComposition id="payment-processor/invoices/collections-workspace">
      <Grid columns="main-aside">
        <Stack>
          <FactPanel {...balance} />
          <EventTimeline {...activity} />
        </Stack>
        <FormSection {...adjustment} />
      </Grid>
    </AdminComposition>
  )
}
