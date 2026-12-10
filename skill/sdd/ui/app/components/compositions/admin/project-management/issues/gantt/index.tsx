"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { ScheduleWorkspace } from "@/components/blocks/admin/shared/calendar-or-timeline-workspace"
import { DependencyMap } from "@/components/blocks/admin/shared/dependency-map"
import { Stack } from "@/components/layout"
export function Composition({
  schedule,
  dependencies,
}: {
  schedule: ComponentProps<typeof ScheduleWorkspace>
  dependencies: ComponentProps<typeof DependencyMap>
}) {
  return (
    <AdminComposition id="project-management/issues/gantt">
      <Stack>
        <ScheduleWorkspace {...schedule} />
        <DependencyMap {...dependencies} />
      </Stack>
    </AdminComposition>
  )
}
