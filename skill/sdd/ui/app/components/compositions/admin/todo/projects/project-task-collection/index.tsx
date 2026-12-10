"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { Stack } from "@/components/layout"
import { FactPanel } from "@/components/compositions/admin/record-regions"
import { TaskCollection } from "@/components/compositions/admin/todo-regions"
export function Composition({
  project,
  collection,
}: {
  project: ComponentProps<typeof FactPanel>
  collection: ComponentProps<typeof TaskCollection>
}) {
  return (
    <AdminComposition id="todo/projects/project-task-collection">
      <Stack>
        <FactPanel {...project} />
        <TaskCollection {...collection} />
      </Stack>
    </AdminComposition>
  )
}
