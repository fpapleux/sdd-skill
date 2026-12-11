"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { SelectionPanes } from "@/components/blocks/admin/shared/selection-and-detail-panes"
export function Composition({
  directory,
}: {
  directory: ComponentProps<typeof SelectionPanes>
}) {
  return (
    <AdminComposition id="project-management/teams-and-members/team-directory">
      <SelectionPanes {...directory} />
    </AdminComposition>
  )
}
