"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { FormSection } from "@/components/blocks/admin/shared/form-section-card"
import { HealthPanel } from "@/components/blocks/admin/shared/activity-and-health-panel"
import { FactPanel } from "@/components/compositions/admin/record-regions"
import { Grid, Stack } from "@/components/layout"
export function Composition({
  events,
  health,
  risk,
  routing,
}: {
  events: ComponentProps<typeof FormSection>
  health: ComponentProps<typeof HealthPanel>
  risk: ComponentProps<typeof HealthPanel>
  routing: ComponentProps<typeof FactPanel>
}) {
  return (
    <AdminComposition id="payment-processor/dashboard/live-operations">
      <Grid columns="main-aside">
        <Stack>
          <FormSection {...events} />
          <FactPanel {...routing} />
        </Stack>
        <Stack>
          <HealthPanel {...health} />
          <HealthPanel {...risk} />
        </Stack>
      </Grid>
    </AdminComposition>
  )
}
