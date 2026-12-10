"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { MessageThread } from "@/components/blocks/admin/shared/message-thread"
import { Composer } from "@/components/blocks/admin/shared/composer"
export function Composition({
  transcript,
  followUp,
}: {
  transcript: ComponentProps<typeof MessageThread>
  followUp: ComponentProps<typeof Composer>
}) {
  return (
    <AdminComposition id="ai-chat-app/conversations/conversation">
      <MessageThread {...transcript} />
      <Composer {...followUp} />
    </AdminComposition>
  )
}
