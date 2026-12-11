"use client"
import { Composition } from "./index"
import { useState } from "react"
import { Textarea } from "@/components/ui/textarea"
import { Panel } from "@/components/blocks/admin/surfaces"
import { useChatPreview } from "@/components/compositions/admin/ai-preview"
import { Preference } from "@/components/compositions/admin/ai-preview"
export default function Fixture() {
  const [instruction, setInstruction] = useState("Summarize the source notes.")
  const chat = useChatPreview("Test configuration locally.", instruction)

  return (
    <Composition
      settings={{
        sections: [
          {
            label: "Instructions",
            content: (
              <Panel title="Agent instruction">
                <label className="grid gap-2 text-sm">
                  Instruction
                  <Textarea
                    value={instruction}
                    onChange={(e) => setInstruction(e.target.value)}
                  />
                </label>
              </Panel>
            ),
          },
          {
            label: "Integrations",
            content: (
              <Panel title="Sources">
                <Preference label="Connect source notebook" />
              </Panel>
            ),
          },
          {
            label: "Skills",
            content: (
              <Panel title="Installed skill">
                <Preference label="Enable citation audit" />
              </Panel>
            ),
          },
        ],
      }}
      test={{ title: "Test agent", ...chat.composer }}
      output={{ title: "Test transcript", messages: chat.messages }}
    />
  )
}
