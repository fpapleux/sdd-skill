"use client"
import { Composition } from "./index"
import { useState } from "react"
import { Input } from "@/components/ui/input"
import { Facts } from "@/components/blocks/admin/surfaces"
import { Panel } from "@/components/blocks/admin/surfaces"
import { Preference } from "@/components/compositions/admin/ai-preview"
export default function Fixture() {
  const [project, setProject] = useState("Editorial studio")

  return (
    <Composition
      settings={{
        sections: [
          {
            label: "Project",
            content: (
              <Panel title="Project name">
                <Input
                  aria-label="Project name"
                  value={project}
                  onChange={(e) => setProject(e.target.value)}
                />
              </Panel>
            ),
          },
          {
            label: "Organization",
            content: (
              <Panel title="Organization">
                <Facts
                  items={[
                    ["Team", "Studio operations"],
                    ["Role", "Editor"],
                  ]}
                />
              </Panel>
            ),
          },
          {
            label: "Credentials",
            content: (
              <Panel title="Project credential">
                <Facts
                  items={[
                    ["Key", "•••• 0418"],
                    ["Scope", "Preview"],
                  ]}
                />
              </Panel>
            ),
          },
          {
            label: "Integrations",
            content: (
              <Panel title="Source notebook">
                <Preference label="Enable notebook context" />
              </Panel>
            ),
          },
        ],
      }}
    />
  )
}
