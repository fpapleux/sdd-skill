"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { NotificationCenter } from "@/components/compositions/admin/todo-regions"
export function Composition({
  messages,
}: {
  messages: ComponentProps<typeof NotificationCenter>
}) {
  return (
    <AdminComposition id="todo/manage/notification-center">
      <NotificationCenter {...messages} />
    </AdminComposition>
  )
}
