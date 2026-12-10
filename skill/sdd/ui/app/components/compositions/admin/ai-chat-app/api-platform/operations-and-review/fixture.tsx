"use client"
import { Composition } from "./index"
import { useState } from "react"
import { Facts } from "@/components/blocks/admin/surfaces"
import { Panel } from "@/components/blocks/admin/surfaces"
export default function Fixture() {
  const [selected, select] = useState("REQ-128")

  return (
    <Composition
      requests={{
        title: "Requests",
        items: [
          { id: "REQ-128", name: "REQ-128", category: "Completed" },
          { id: "REQ-129", name: "REQ-129", category: "Needs review" },
        ],
        selected,
        onSelect: select,
        preview: (
          <Panel title={selected}>
            <Facts
              items={[
                [
                  "Status",
                  selected === "REQ-128" ? "Completed" : "Needs review",
                ],
                ["Model", "Studio small"],
              ]}
            />
            <details>
              <summary>Request payload</summary>
              <code>
                {JSON.stringify({ request: selected, mode: "draft" })}
              </code>
            </details>
          </Panel>
        ),
      }}
    />
  )
}
