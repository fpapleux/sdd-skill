"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { Grid } from "@/components/layout"
import { Panel } from "@/components/blocks/admin/surfaces"
export function Composition({
  record,
  observation,
}: {
  record: ComponentProps<typeof Panel>
  observation: ComponentProps<typeof Panel>
}) {
  return (
    <AdminComposition id="ai-chat-app/applications/inspection-or-copilot">
      <Grid columns="two">
        <Panel {...record} />
        <Panel {...observation} />
      </Grid>
    </AdminComposition>
  )
}
