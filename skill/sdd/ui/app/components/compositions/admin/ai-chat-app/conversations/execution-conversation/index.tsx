"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { MessageThread } from "@/components/blocks/admin/shared/message-thread"
import { RunStatus } from "@/components/blocks/admin/shared/run-and-approval-status"
import { TracePanel } from "@/components/blocks/admin/shared/tool-result-or-trace-panel"
import { Composer } from "@/components/blocks/admin/shared/composer"
export function Composition({
  transcript,
  stages,
  result,
  followUp,
}: {
  transcript: ComponentProps<typeof MessageThread>
  stages: ComponentProps<typeof RunStatus>
  result: ComponentProps<typeof TracePanel>
  followUp: ComponentProps<typeof Composer>
}) {
  return (
    <AdminComposition id="ai-chat-app/conversations/execution-conversation">
      <MessageThread {...transcript} />
      <RunStatus {...stages} />
      <TracePanel {...result} />
      <Composer {...followUp} />
    </AdminComposition>
  )
}
