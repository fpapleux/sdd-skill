"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { ScheduleWorkspace } from "@/components/blocks/admin/shared/calendar-or-timeline-workspace"
export function Composition({
  calendar,
}: {
  calendar: ComponentProps<typeof ScheduleWorkspace>
}) {
  return (
    <AdminComposition id="project-management/issues/calendar">
      <ScheduleWorkspace {...calendar} />
    </AdminComposition>
  )
}
