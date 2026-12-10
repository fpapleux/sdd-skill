"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { Grid, Stack } from "@/components/layout"
import { ObjectNavigator } from "@/components/blocks/admin/shared/page-layer-or-object-navigator"
import { Panel } from "@/components/blocks/admin/surfaces"
export function Composition({
  pages,
  document,
  links,
}: {
  pages: ComponentProps<typeof ObjectNavigator>
  document: ComponentProps<typeof Panel>
  links: ComponentProps<typeof Panel>
}) {
  return (
    <AdminComposition id="workspaces/documents-notes/notebook-and-knowledge-workspace">
      <Grid columns="aside-main">
        <ObjectNavigator {...pages} />
        <Stack>
          <Panel {...document} />
          <Panel {...links} />
        </Stack>
      </Grid>
    </AdminComposition>
  )
}
