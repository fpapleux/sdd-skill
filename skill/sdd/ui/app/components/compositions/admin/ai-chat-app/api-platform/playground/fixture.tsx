"use client"
import { Composition } from "./index"
import { useChatPreview } from "@/components/compositions/admin/ai-preview"
export default function Fixture() {
  const chat = useChatPreview("What would you like to work on?", "Field notes")

  return (
    <Composition
      input={{ title: "Playground input", ...chat.composer }}
      output={{
        title: "Output preview",
        views: [
          { label: "Receipt", content: chat.messages.at(-1)?.text },
          {
            label: "Input",
            content: chat.messages.at(-2)?.text ?? "Awaiting input",
          },
        ],
      }}
    />
  )
}
