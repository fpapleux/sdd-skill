"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { RecoverableTasks } from "@/components/compositions/admin/todo-regions"
export function Composition({
  trash,
}: {
  trash: ComponentProps<typeof RecoverableTasks>
}) {
  return (
    <AdminComposition id="todo/manage/trash">
      <RecoverableTasks {...trash} />
    </AdminComposition>
  )
}
