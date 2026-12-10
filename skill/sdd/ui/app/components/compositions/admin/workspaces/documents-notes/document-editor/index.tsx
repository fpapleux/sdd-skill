"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { Grid, Stack } from "@/components/layout"
import { WorkspaceRibbon } from "@/components/blocks/admin/shared/workspace-toolbar-or-ribbon"
import { ObjectNavigator } from "@/components/blocks/admin/shared/page-layer-or-object-navigator"
import { Panel } from "@/components/blocks/admin/surfaces"
export function Composition({
  tools,
  outline,
  document,
}: {
  tools: ComponentProps<typeof WorkspaceRibbon>
  outline: ComponentProps<typeof ObjectNavigator>
  document: ComponentProps<typeof Panel>
}) {
  return (
    <AdminComposition id="workspaces/documents-notes/document-editor">
      <Stack>
        <WorkspaceRibbon {...tools} />
        <Grid columns="aside-main">
          <ObjectNavigator {...outline} />
          <Panel {...document} />
        </Grid>
      </Stack>
    </AdminComposition>
  )
}
