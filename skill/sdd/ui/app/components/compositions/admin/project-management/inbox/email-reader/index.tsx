"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { FactPanel } from "@/components/compositions/admin/record-regions"
import { MessageThread } from "@/components/blocks/admin/shared/message-thread"
export function Composition({
  header,
  thread,
}: {
  header: ComponentProps<typeof FactPanel>
  thread: ComponentProps<typeof MessageThread>
}) {
  return (
    <AdminComposition id="project-management/inbox/email-reader">
      <FactPanel {...header} />
      <MessageThread {...thread} />
    </AdminComposition>
  )
}
