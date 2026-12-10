"use client"
import { Composition } from "./index"
import { useState } from "react"
import { Panel } from "@/components/blocks/admin/surfaces"
import { useChatPreview } from "@/components/compositions/admin/ai-preview"
import { useRunPreview } from "@/components/compositions/admin/ai-preview"
export default function Fixture() {
  const chat = useChatPreview("What would you like to work on?", "Field notes")
  const run = useRunPreview()
  const [selected, select] = useState("Brief outline")

  return (
    <Composition
      prompt={{ title: "Pipeline input", ...chat.composer }}
      stages={{
        title: "Pipeline stages",
        steps: run.steps,
        selected: run.selected,
        onSelect: run.select,
        onDecide: run.approve,
      }}
      outputs={{
        title: "Output drafts",
        items: [
          { id: "Brief outline", name: "Brief outline", category: "Outline" },
          {
            id: "Editorial summary",
            name: "Editorial summary",
            category: "Summary",
          },
        ],
        selected,
        onSelect: select,
        preview: (
          <Panel title={selected}>
            <p>
              {selected === "Brief outline"
                ? "1. Scope · 2. Evidence · 3. Decision"
                : "The next handoff needs editorial review."}
            </p>
            <small>{chat.messages.at(-1)?.text}</small>
          </Panel>
        ),
      }}
    />
  )
}
