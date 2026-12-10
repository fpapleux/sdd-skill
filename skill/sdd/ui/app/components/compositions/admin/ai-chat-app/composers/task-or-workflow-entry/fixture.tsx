"use client"
import { Composition } from "./index"
import { useState } from "react"
import { Button } from "@/components/ui/button"
import { Choice } from "@/components/blocks/admin/surfaces"
import { useChatPreview } from "@/components/compositions/admin/ai-preview"
export default function Fixture() {
  const [selected, select] = useState("Summarize")
  const chat = useChatPreview("What would you like to work on?", "Field notes")

  return (
    <Composition
      mode={{
        title: "Task mode",
        children: (
          <>
            <Choice
              label="Mode"
              options={["Summarize", "Plan"]}
              value={selected}
              onChange={select}
            />
            <Button
              variant="outline"
              onClick={() =>
                chat.composer.onDraft(
                  selected === "Plan"
                    ? "Plan the editorial handoff"
                    : "Summarize the field notes"
                )
              }
            >
              Use starter
            </Button>
          </>
        ),
      }}
      prompt={{ title: "Task prompt", ...chat.composer }}
      transcript={{ title: "Conversation", messages: chat.messages }}
    />
  )
}
