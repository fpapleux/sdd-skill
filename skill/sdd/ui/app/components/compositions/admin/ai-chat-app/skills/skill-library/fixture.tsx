"use client"
import { Composition } from "./index"
import { useState } from "react"
import { Facts } from "@/components/blocks/admin/surfaces"
import { Panel } from "@/components/blocks/admin/surfaces"
export default function Fixture() {
  const [selected, select] = useState("Citation audit")

  return (
    <Composition
      skills={{
        title: "Skills",
        items: [
          { id: "Citation audit", name: "Citation audit", category: "Review" },
          { id: "Brief builder", name: "Brief builder", category: "Authoring" },
        ],
        selected,
        onSelect: select,
        preview: (
          <Panel title={selected}>
            <Facts
              items={[
                ["Team", "Editorial"],
                ["Version", "1.2"],
              ]}
            />
            <p>
              {selected === "Citation audit"
                ? "Check each claim against its source passage."
                : "Organize the question, evidence and next step."}
            </p>
          </Panel>
        ),
      }}
    />
  )
}
