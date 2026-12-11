"use client"
import { Composition } from "./index"
import { useState } from "react"
import { Panel } from "@/components/blocks/admin/surfaces"
export default function Fixture() {
  const [selected, select] = useState("Field notes")
  const excerpt =
    selected === "Field notes"
      ? "Three participants requested a clearer handoff."
      : "Editors requested a sign-off step."
  return (
    <Composition
      library={{
        title: "Documents",
        items: [
          { id: "Field notes", name: "Field notes", category: "Research log" },
          {
            id: "Interview summary",
            name: "Interview summary",
            category: "Interview",
          },
        ],
        selected,
        onSelect: select,
        preview: (
          <Panel title={selected}>
            <p>{excerpt}</p>
          </Panel>
        ),
      }}
    />
  )
}
