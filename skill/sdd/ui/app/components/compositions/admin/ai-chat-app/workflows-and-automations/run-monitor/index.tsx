"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { Grid } from "@/components/layout"
import { RunStatus } from "@/components/blocks/admin/shared/run-and-approval-status"
import { TracePanel } from "@/components/blocks/admin/shared/tool-result-or-trace-panel"
export function Composition({
  stages,
  trace,
}: {
  stages: ComponentProps<typeof RunStatus>
  trace: ComponentProps<typeof TracePanel>
}) {
  return (
    <AdminComposition id="ai-chat-app/workflows-and-automations/run-monitor">
      <Grid columns="two">
        <RunStatus {...stages} />
        <TracePanel {...trace} />
      </Grid>
    </AdminComposition>
  )
}
