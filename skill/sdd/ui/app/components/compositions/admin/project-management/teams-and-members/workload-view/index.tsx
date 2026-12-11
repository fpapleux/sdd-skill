"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { KpiStrip } from "@/components/blocks/admin/shared/kpi-strip"
import { SelectionPanes } from "@/components/blocks/admin/shared/selection-and-detail-panes"
export function Composition({
  capacity,
  assignments,
}: {
  capacity: ComponentProps<typeof KpiStrip>
  assignments: ComponentProps<typeof SelectionPanes>
}) {
  return (
    <AdminComposition id="project-management/teams-and-members/workload-view">
      <KpiStrip {...capacity} />
      <SelectionPanes {...assignments} />
    </AdminComposition>
  )
}
