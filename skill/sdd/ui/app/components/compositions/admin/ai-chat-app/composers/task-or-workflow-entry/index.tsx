"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { Stack } from "@/components/layout"
import { Panel } from "@/components/blocks/admin/surfaces"
import { Composer } from "@/components/blocks/admin/shared/composer"
import { MessageThread } from "@/components/blocks/admin/shared/message-thread"
export function Composition({
  mode,
  prompt,
  transcript,
}: {
  mode: ComponentProps<typeof Panel>
  prompt: ComponentProps<typeof Composer>
  transcript: ComponentProps<typeof MessageThread>
}) {
  return (
    <AdminComposition id="ai-chat-app/composers/task-or-workflow-entry">
      <Stack>
        <Panel {...mode} />
        <Composer {...prompt} />
        <MessageThread {...transcript} />
      </Stack>
    </AdminComposition>
  )
}
