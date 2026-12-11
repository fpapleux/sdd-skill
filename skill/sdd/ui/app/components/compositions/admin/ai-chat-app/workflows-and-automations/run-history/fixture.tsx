"use client"
import { Composition } from "./index"
import { Panel } from "@/components/blocks/admin/surfaces"
export default function Fixture() {
  return (
    <Composition
      history={{
        sections: [
          {
            label: "Completed",
            content: (
              <Panel title="Run 104">
                <details>
                  <summary>Run 104 · Completed</summary>
                  <p>09:31 · Editor approved the output.</p>
                </details>
              </Panel>
            ),
          },
          {
            label: "Pending",
            content: (
              <Panel title="Run 105">
                <details>
                  <summary>Run 105 · Pending</summary>
                  <p>10:15 · Waiting for editorial review.</p>
                </details>
              </Panel>
            ),
          },
        ],
      }}
    />
  )
}
