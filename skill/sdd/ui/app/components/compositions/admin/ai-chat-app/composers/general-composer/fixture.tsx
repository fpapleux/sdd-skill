"use client"
import { Composition } from "./index"
import { useChatPreview } from "@/components/compositions/admin/ai-preview"
export default function Fixture() {
  const chat = useChatPreview("What would you like to work on?", "Field notes")

  return (
    <Composition
      prompt={{ title: "Start a conversation", ...chat.composer }}
      receipt={{ title: "Conversation", messages: chat.messages }}
    />
  )
}
