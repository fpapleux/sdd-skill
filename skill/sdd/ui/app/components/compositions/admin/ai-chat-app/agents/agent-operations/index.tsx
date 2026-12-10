"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { Grid, Stack } from "@/components/layout"
import { RunStatus } from "@/components/blocks/admin/shared/run-and-approval-status"
import { TracePanel } from "@/components/blocks/admin/shared/tool-result-or-trace-panel"
import { EventTimeline } from "@/components/blocks/admin/shared/event-timeline"
export function Composition({
  activity,
  trace,
  timeline,
}: {
  activity: ComponentProps<typeof RunStatus>
  trace: ComponentProps<typeof TracePanel>
  timeline: ComponentProps<typeof EventTimeline>
}) {
  return (
    <AdminComposition id="ai-chat-app/agents/agent-operations">
      <Grid columns="two">
        <RunStatus {...activity} />
        <Stack>
          <TracePanel {...trace} />
          <EventTimeline {...timeline} />
        </Stack>
      </Grid>
    </AdminComposition>
  )
}
