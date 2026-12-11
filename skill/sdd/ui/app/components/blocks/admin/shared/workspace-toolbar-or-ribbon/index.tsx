"use client"

import { useState } from "react"
import { Panel } from "@/components/blocks/admin/surfaces"
import { Button } from "@/components/ui/button"
export function WorkspaceRibbon({
  title,
  groups,
  onTool,
  activeTool,
}: {
  title: string
  groups: { name: string; tools: string[] }[]
  onTool: (tool: string) => void
  activeTool?: string
}) {
  const [group, select] = useState(groups[0]?.name)
  const current = groups.find((g) => g.name === group) ?? groups[0]
  return (
    <Panel id="shared/workspace-toolbar-or-ribbon" title={title}>
      <div
        className="flex flex-wrap gap-2 border-b-(length:--border-width) pb-2"
        role="group"
        aria-label="Ribbon groups"
      >
        {groups.map((g) => (
          <Button
            variant={current === g ? "secondary" : "ghost"}
            size="sm"
            key={g.name}
            aria-pressed={current === g}
            onClick={() => select(g.name)}
          >
            {g.name}
          </Button>
        ))}
      </div>
      <div
        className="flex flex-wrap gap-2"
        role="group"
        aria-label={current?.name + " tools"}
      >
        {current?.tools.map((t) => (
          <Button
            size="sm"
            variant="outline"
            aria-pressed={
              activeTool === undefined ? undefined : activeTool === t
            }
            key={t}
            onClick={() => onTool(t)}
          >
            {t}
          </Button>
        ))}
      </div>
    </Panel>
  )
}
