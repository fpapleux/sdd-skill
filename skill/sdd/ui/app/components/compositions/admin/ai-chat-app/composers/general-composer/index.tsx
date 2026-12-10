"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { Stack } from "@/components/layout"
import { Composer } from "@/components/blocks/admin/shared/composer"
import { MessageThread } from "@/components/blocks/admin/shared/message-thread"
export function Composition({
  prompt,
  receipt,
}: {
  prompt: ComponentProps<typeof Composer>
  receipt: ComponentProps<typeof MessageThread>
}) {
  return (
    <AdminComposition id="ai-chat-app/composers/general-composer">
      <Stack>
        <Composer {...prompt} />
        <MessageThread {...receipt} />
      </Stack>
    </AdminComposition>
  )
}
