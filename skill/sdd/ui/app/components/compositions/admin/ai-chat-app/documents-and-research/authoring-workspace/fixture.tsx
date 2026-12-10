"use client"
import { Composition } from "./index"
import { useState } from "react"
import { Textarea } from "@/components/ui/textarea"
import { useChatPreview } from "@/components/compositions/admin/ai-preview"
import { revisions } from "@/components/compositions/admin/ai-preview"
export default function Fixture() {
  const [current, setCurrent] = useState(revisions[0].before)
  const restore = (name: string) =>
    setCurrent(revisions.find((v) => v.name === name)!.after)
  const chat = useChatPreview("What would you like to work on?", "Field notes")

  return (
    <Composition
      editor={{
        title: "Document editor",
        children: (
          <label className="grid gap-2 text-sm">
            Draft text
            <Textarea
              value={current}
              onChange={(e) => setCurrent(e.target.value)}
            />
          </label>
        ),
      }}
      revisions={{
        title: "Version history",
        versions: revisions,
        onRestore: restore,
      }}
      transcript={{ title: "Conversation", messages: chat.messages }}
      prompt={{ title: "Discuss draft", ...chat.composer }}
    />
  )
}
