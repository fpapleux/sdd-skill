"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { Grid } from "@/components/layout"
import { ObjectNavigator } from "@/components/blocks/admin/shared/page-layer-or-object-navigator"
import { CanvasViewport } from "@/components/blocks/admin/shared/canvas-viewport"
import { SelectionInspector } from "@/components/blocks/admin/shared/selection-inspector"
export function Composition({
  navigation,
  viewport,
  properties,
}: {
  navigation: ComponentProps<typeof ObjectNavigator>
  viewport: ComponentProps<typeof CanvasViewport>
  properties: ComponentProps<typeof SelectionInspector>
}) {
  return (
    <AdminComposition id="workspaces/design-illustration/interface-or-layout-editor">
      <Grid columns="aside-main">
        <ObjectNavigator {...navigation} />
        <Grid columns="main-aside">
          <CanvasViewport {...viewport} />
          <SelectionInspector {...properties} />
        </Grid>
      </Grid>
    </AdminComposition>
  )
}
