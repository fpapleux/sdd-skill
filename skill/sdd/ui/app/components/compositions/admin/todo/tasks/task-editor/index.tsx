"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { Stack } from "@/components/layout"
import { TaskEditor } from "@/components/compositions/admin/todo-regions"
import { Panel } from "@/components/blocks/admin/surfaces"
export function Composition({
  editor,
  feedback,
}: {
  editor: ComponentProps<typeof TaskEditor>
  feedback: ComponentProps<typeof Panel>
}) {
  return (
    <AdminComposition id="todo/tasks/task-editor">
      <Stack>
        <TaskEditor {...editor} />
        <Panel {...feedback} />
      </Stack>
    </AdminComposition>
  )
}
