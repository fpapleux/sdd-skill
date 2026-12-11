"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { RunStatus } from "@/components/blocks/admin/shared/run-and-approval-status"
import { FactPanel } from "@/components/compositions/admin/record-regions"
import { Grid } from "@/components/layout"
export function Composition({
  workflow,
  context,
}: {
  workflow: ComponentProps<typeof RunStatus>
  context: ComponentProps<typeof FactPanel>
}) {
  return (
    <AdminComposition id="payment-processor/developers/payment-workflow">
      <Grid columns="main-aside">
        <RunStatus {...workflow} />
        <FactPanel {...context} />
      </Grid>
    </AdminComposition>
  )
}
