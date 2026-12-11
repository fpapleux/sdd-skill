"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { Grid } from "@/components/layout"
import { Panel } from "@/components/blocks/admin/surfaces"
export function Composition({
  steps,
  configuration,
}: {
  steps: ComponentProps<typeof Panel>
  configuration: ComponentProps<typeof Panel>
}) {
  return (
    <AdminComposition id="ai-chat-app/workflows-and-automations/workflow-builder">
      <Grid columns="aside-main">
        <Panel {...steps} />
        <Panel {...configuration} />
      </Grid>
    </AdminComposition>
  )
}
