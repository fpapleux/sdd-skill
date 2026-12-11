"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { Stack } from "@/components/layout"
import { WorkspaceRibbon } from "@/components/blocks/admin/shared/workspace-toolbar-or-ribbon"
import { SheetWorkspace } from "@/components/blocks/admin/shared/sheet-workspace"
export function Composition({
  ribbon,
  sheet,
}: {
  ribbon: ComponentProps<typeof WorkspaceRibbon>
  sheet: ComponentProps<typeof SheetWorkspace>
}) {
  return (
    <AdminComposition id="workspaces/sheets-datatables/spreadsheet">
      <Stack>
        <WorkspaceRibbon {...ribbon} />
        <SheetWorkspace {...sheet} />
      </Stack>
    </AdminComposition>
  )
}
