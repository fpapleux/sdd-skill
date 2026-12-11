"use client"
import { Composition } from "./index"
import { useState } from "react"
import { Panel } from "@/components/blocks/admin/surfaces"
import { ModelTable } from "@/components/compositions/admin/ai-preview"
export default function Fixture() {
  const [selected, select] = useState("Studio small")

  return (
    <Composition
      models={{
        title: "Model comparison",
        children: <ModelTable selected={selected} onSelect={select} />,
      }}
      documentation={{
        sections: [
          {
            label: "Quick start",
            content: (
              <Panel title={selected}>
                <code>{'model: "' + selected + '"'}</code>
              </Panel>
            ),
          },
          {
            label: "Reference",
            content: (
              <Panel title={selected}>
                <p>
                  {selected === "Studio small"
                    ? "8k context for compact drafting tasks."
                    : "32k context for longer source synthesis."}
                </p>
              </Panel>
            ),
          },
        ],
      }}
    />
  )
}
