"use client"
import { Composition } from "./index"
import { useState } from "react"
import { useChatPreview } from "@/components/compositions/admin/ai-preview"
import { revisions } from "@/components/compositions/admin/ai-preview"
export default function Fixture() {
  const [current, setCurrent] = useState(revisions[0].before)
  const restore = (name: string) =>
    setCurrent(revisions.find((v) => v.name === name)!.after)
  const chat = useChatPreview("Review a revision before continuing.", current)

  return (
    <Composition
      draft={{
        title: "Current draft",
        views: [{ label: "Document", content: current }],
      }}
      revisions={{
        title: "Version history",
        versions: revisions,
        onRestore: restore,
      }}
      followUp={{ title: "Continue draft", ...chat.composer }}
      transcript={{ title: "Conversation", messages: chat.messages }}
    />
  )
}
