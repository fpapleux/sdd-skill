"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { Grid, Stack } from "@/components/layout"
import { WorkspaceRibbon } from "@/components/blocks/admin/shared/workspace-toolbar-or-ribbon"
import { ObjectNavigator } from "@/components/blocks/admin/shared/page-layer-or-object-navigator"
import { CanvasViewport } from "@/components/blocks/admin/shared/canvas-viewport"
import { SelectionInspector } from "@/components/blocks/admin/shared/selection-inspector"
export function Composition({
  tools,
  navigation,
  viewport,
  properties,
}: {
  tools: ComponentProps<typeof WorkspaceRibbon>
  navigation: ComponentProps<typeof ObjectNavigator>
  viewport: ComponentProps<typeof CanvasViewport>
  properties: ComponentProps<typeof SelectionInspector>
}) {
  return (
    <AdminComposition id="workspaces/design-illustration/layered-image-or-illustration-editor">
      <Grid columns="aside-main">
        <Stack>
          <WorkspaceRibbon {...tools} />
          <ObjectNavigator {...navigation} />
        </Stack>
        <Grid columns="main-aside">
          <CanvasViewport {...viewport} />
          <SelectionInspector {...properties} />
        </Grid>
      </Grid>
    </AdminComposition>
  )
}
