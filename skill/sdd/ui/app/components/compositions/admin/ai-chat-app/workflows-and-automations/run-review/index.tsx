"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { Grid } from "@/components/layout"
import { ArtifactPane } from "@/components/blocks/admin/shared/artifact-pane"
import { RunStatus } from "@/components/blocks/admin/shared/run-and-approval-status"
export function Composition({
  results,
  decision,
}: {
  results: ComponentProps<typeof ArtifactPane>
  decision: ComponentProps<typeof RunStatus>
}) {
  return (
    <AdminComposition id="ai-chat-app/workflows-and-automations/run-review">
      <Grid columns="two">
        <ArtifactPane {...results} />
        <RunStatus {...decision} />
      </Grid>
    </AdminComposition>
  )
}
