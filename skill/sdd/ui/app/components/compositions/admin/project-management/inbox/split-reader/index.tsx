"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { SelectionPanes } from "@/components/blocks/admin/shared/selection-and-detail-panes"
export function Composition({
  inbox,
}: {
  inbox: ComponentProps<typeof SelectionPanes>
}) {
  return (
    <AdminComposition id="project-management/inbox/split-reader">
      <SelectionPanes {...inbox} />
    </AdminComposition>
  )
}
