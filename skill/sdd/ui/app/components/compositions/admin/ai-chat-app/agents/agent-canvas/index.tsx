"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { Grid } from "@/components/layout"
import { Panel } from "@/components/blocks/admin/surfaces"
export function Composition({
  canvas,
  inspector,
}: {
  canvas: ComponentProps<typeof Panel>
  inspector: ComponentProps<typeof Panel>
}) {
  return (
    <AdminComposition id="ai-chat-app/agents/agent-canvas">
      <Grid columns="main-aside">
        <Panel {...canvas} />
        <Panel {...inspector} />
      </Grid>
    </AdminComposition>
  )
}
