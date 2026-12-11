"use client"
import { Composition } from "./index"
import { useChatPreview } from "@/components/compositions/admin/ai-preview"
import { useRunPreview } from "@/components/compositions/admin/ai-preview"
export default function Fixture() {
  const chat = useChatPreview("What would you like to work on?", "Field notes")
  const run = useRunPreview()

  return (
    <Composition
      transcript={{ title: "Conversation", messages: chat.messages }}
      stages={{
        title: "Execution stages",
        steps: run.steps,
        selected: run.selected,
        onSelect: run.select,
        onDecide: run.approve,
      }}
      result={run.trace}
      followUp={{ title: "Queue follow-up", ...chat.composer }}
    />
  )
}
