"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { FactPanel } from "@/components/compositions/admin/record-regions"
import { HealthPanel } from "@/components/blocks/admin/shared/activity-and-health-panel"
import { Notes } from "@/components/blocks/admin/shared/notes-and-comments"
import { Grid, Stack } from "@/components/layout"
export function Composition({
  charge,
  processor,
  risk,
  notes,
}: {
  charge: ComponentProps<typeof FactPanel>
  processor: ComponentProps<typeof FactPanel>
  risk: ComponentProps<typeof HealthPanel>
  notes: ComponentProps<typeof Notes>
}) {
  return (
    <AdminComposition id="payment-processor/transactions/processor-investigation">
      <Grid columns="two">
        <Stack>
          <FactPanel {...charge} />
          <Notes {...notes} />
        </Stack>
        <Stack>
          <FactPanel {...processor} />
          <HealthPanel {...risk} />
        </Stack>
      </Grid>
    </AdminComposition>
  )
}
