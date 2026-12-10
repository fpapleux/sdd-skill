"use client"
import { Composition } from "./index"
import { useState } from "react"
import { Switch } from "@/components/ui/switch"
import { Choice } from "@/components/blocks/admin/surfaces"
import { DataView } from "@/components/compositions/admin/workspace-preview"
export default function Fixture() {
  const [view, setView] = useState("Table")
  const [filter, setFilter] = useState("All")
  const [owner, setOwner] = useState(true)

  return (
    <Composition
      controls={{
        title: "View controls",
        children: (
          <>
            <Choice
              label="View"
              options={["Table", "Board", "Roadmap"]}
              value={view}
              onChange={setView}
            />
            <Choice
              label="Stage"
              options={["All", "Draft", "Review"]}
              value={filter}
              onChange={setFilter}
            />
            <label className="flex items-center gap-2">
              <Switch checked={owner} onCheckedChange={setOwner} />
              Show owner
            </label>
          </>
        ),
      }}
      records={{
        title: "Production records",
        children: (
          <DataView
            view={view}
            records={[
              {
                name: "Interview log",
                owner: "Nora",
                stage: "Draft",
                due: "Dec 11",
              },
              {
                name: "Handoff checklist",
                owner: "Ivo",
                stage: "Review",
                due: "Dec 14",
              },
            ].filter((r) => filter === "All" || r.stage === filter)}
            showOwner={owner}
          />
        ),
      }}
    />
  )
}
