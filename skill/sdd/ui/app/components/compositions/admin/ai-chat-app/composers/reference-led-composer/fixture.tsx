"use client"
import { Composition } from "./index"
import { useState } from "react"
import { Choice } from "@/components/blocks/admin/surfaces"
import { useChatPreview } from "@/components/compositions/admin/ai-preview"
export default function Fixture() {
  const [selected, select] = useState("Field notes")
  const chat = useChatPreview(
    "Choose a reference and ask a question.",
    selected
  )

  return (
    <Composition
      reference={{
        title: "Reference material",
        children: (
          <>
            <Choice
              label="Reference"
              options={["Field notes", "Interview summary"]}
              value={selected}
              onChange={select}
            />
            <p>
              {selected === "Field notes"
                ? "Participants found the handoff unclear."
                : "Editors requested a sign-off step."}
            </p>
          </>
        ),
      }}
      prompt={{ title: "Ask about the source", ...chat.composer }}
      receipt={{ title: "Conversation", messages: chat.messages }}
    />
  )
}
