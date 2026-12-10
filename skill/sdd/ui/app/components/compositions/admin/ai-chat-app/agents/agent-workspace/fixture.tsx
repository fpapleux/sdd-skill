"use client"
import { Composition } from "./index"
import { useState } from "react"
import { Choice } from "@/components/blocks/admin/surfaces"
import { Facts } from "@/components/blocks/admin/surfaces"
import { Panel } from "@/components/blocks/admin/surfaces"
import { Preference } from "@/components/compositions/admin/ai-preview"
export default function Fixture() {
  const [selected, select] = useState("Available")

  return (
    <Composition
      identity={{
        title: "Editorial assistant",
        children: (
          <Choice
            label="Availability"
            options={["Available", "Paused"]}
            value={selected}
            onChange={select}
          />
        ),
      }}
      settings={{
        sections: [
          {
            label: "Configuration",
            content: (
              <Panel title="Instructions">
                <p>Verify source passages before drafting.</p>
              </Panel>
            ),
          },
          {
            label: "Skills",
            content: (
              <Panel title="Citation audit">
                <Preference label="Enable citation audit" />
              </Panel>
            ),
          },
        ],
      }}
      activity={{
        title: "Recent activity",
        children: (
          <Facts
            items={[
              ["09:30", "2 references indexed"],
              ["09:32", "Draft ready for review"],
            ]}
          />
        ),
      }}
    />
  )
}
