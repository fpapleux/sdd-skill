"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { FactPanel } from "@/components/compositions/admin/record-regions"
import { HealthPanel } from "@/components/blocks/admin/shared/activity-and-health-panel"
import { FormSection } from "@/components/blocks/admin/shared/form-section-card"
import { Grid, Stack } from "@/components/layout"
export function Composition({
  sender,
  recipient,
  checks,
  trace,
}: {
  sender: ComponentProps<typeof FactPanel>
  recipient: ComponentProps<typeof FactPanel>
  checks: ComponentProps<typeof HealthPanel>
  trace: ComponentProps<typeof FormSection>
}) {
  return (
    <AdminComposition id="payment-processor/transactions/transfer-trace">
      <Stack>
        <Grid columns="two">
          <FactPanel {...sender} />
          <FactPanel {...recipient} />
        </Grid>
        <Grid columns="two">
          <FormSection {...trace} />
          <HealthPanel {...checks} />
        </Grid>
      </Stack>
    </AdminComposition>
  )
}
