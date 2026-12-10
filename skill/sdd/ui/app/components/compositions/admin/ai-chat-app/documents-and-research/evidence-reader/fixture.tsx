"use client"
import { Composition } from "./index"
import { useState } from "react"
import { Choice } from "@/components/blocks/admin/surfaces"
import { useChatPreview } from "@/components/compositions/admin/ai-preview"
export default function Fixture() {
  const [selected, select] = useState("Field notes")
  const excerpt =
    selected === "Field notes"
      ? "Three participants requested a clearer handoff."
      : "Editors requested a sign-off step."
  const chat = useChatPreview("Which source should we review?", selected)

  return (
    <Composition
      transcript={{ title: "Conversation", messages: chat.messages }}
      prompt={{ title: "Ask about evidence", ...chat.composer }}
      source={{
        title: "Source and references",
        children: (
          <>
            <Choice
              label="Document"
              options={["Field notes", "Interview summary"]}
              value={selected}
              onChange={select}
            />
            <blockquote>{excerpt}</blockquote>
            <small>{selected} · §2</small>
          </>
        ),
      }}
    />
  )
}
