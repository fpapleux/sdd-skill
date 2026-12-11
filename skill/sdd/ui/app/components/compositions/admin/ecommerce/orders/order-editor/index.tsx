"use client"

import type { ComponentProps } from "react"
import { Grid } from "@/components/layout"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { StepNavigation } from "@/components/blocks/admin/shared/step-navigation"
import { LineSummary } from "@/components/blocks/admin/ecommerce/orders/order-line-summary"
export function Composition({
  editor,
  summary,
}: {
  editor: ComponentProps<typeof StepNavigation>
  summary: ComponentProps<typeof LineSummary>
}) {
  return (
    <AdminComposition id="ecommerce/orders/order-editor">
      <Grid columns="main-aside">
        <StepNavigation {...editor} />
        <LineSummary {...summary} />
      </Grid>
    </AdminComposition>
  )
}
