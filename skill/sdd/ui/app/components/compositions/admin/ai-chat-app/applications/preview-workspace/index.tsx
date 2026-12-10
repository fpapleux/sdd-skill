"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { Grid } from "@/components/layout"
import { Panel } from "@/components/blocks/admin/surfaces"
export function Composition({
  preview,
  controls,
}: {
  preview: ComponentProps<typeof Panel>
  controls: ComponentProps<typeof Panel>
}) {
  return (
    <AdminComposition id="ai-chat-app/applications/preview-workspace">
      <Grid columns="main-aside">
        <Panel {...preview} />
        <Panel {...controls} />
      </Grid>
    </AdminComposition>
  )
}
