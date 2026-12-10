"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { EventTimeline } from "@/components/blocks/admin/shared/event-timeline"
export function Composition({
  history,
}: {
  history: ComponentProps<typeof EventTimeline>
}) {
  return (
    <AdminComposition id="todo/manage/activity-timeline">
      <EventTimeline {...history} />
    </AdminComposition>
  )
}
