"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { Grid, Stack } from "@/components/layout"
import { SheetWorkspace } from "@/components/blocks/admin/shared/sheet-workspace"
import { Breakdown } from "@/components/blocks/admin/shared/breakdown-card"
import { WorkspaceRibbon } from "@/components/blocks/admin/shared/workspace-toolbar-or-ribbon"
export function Composition({
  sheet,
  chart,
  formatting,
}: {
  sheet: ComponentProps<typeof SheetWorkspace>
  chart: ComponentProps<typeof Breakdown>
  formatting: ComponentProps<typeof WorkspaceRibbon>
}) {
  return (
    <AdminComposition id="workspaces/sheets-datatables/sheet-canvas">
      <Grid columns="two">
        <SheetWorkspace {...sheet} />
        <Stack>
          <Breakdown {...chart} />
          <WorkspaceRibbon {...formatting} />
        </Stack>
      </Grid>
    </AdminComposition>
  )
}
