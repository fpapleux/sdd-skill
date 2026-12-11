"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { RecordCollection } from "@/components/compositions/admin/record-regions"
export function Composition({
  tasks,
}: {
  tasks: ComponentProps<typeof RecordCollection>
}) {
  return (
    <AdminComposition id="original/users-and-tasks/task-table">
      <RecordCollection {...tasks} />
    </AdminComposition>
  )
}
