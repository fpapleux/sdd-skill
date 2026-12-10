"use client"
import { Composition } from "./index"
import { useChatPreview } from "@/components/compositions/admin/ai-preview"
export default function Fixture() {
  const chat = useChatPreview("What would you like to work on?", "Field notes")

  return (
    <Composition
      transcript={{ title: "Conversation", messages: chat.messages }}
      followUp={{ title: "Follow up", ...chat.composer }}
    />
  )
}
