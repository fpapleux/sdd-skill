"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { TaskCollection } from "@/components/compositions/admin/todo-regions"
export function Composition({
  collection,
}: {
  collection: ComponentProps<typeof TaskCollection>
}) {
  return (
    <AdminComposition id="todo/tasks/task-collection">
      <TaskCollection {...collection} />
    </AdminComposition>
  )
}
