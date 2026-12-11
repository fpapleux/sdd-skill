"use client"

import { useState, type ReactNode } from "react"
import { Panel, Choice } from "@/components/blocks/admin/surfaces"
import { Button } from "@/components/ui/button"
export function ArtifactPane({
  title,
  views,
}: {
  title: string
  views: { label: string; content: ReactNode }[]
}) {
  const [selected, select] = useState(views[0]?.label),
    [expand, setExpand] = useState(false)
  return (
    <Panel
      id="shared/artifact-pane"
      title={title}
      action={
        <Button
          variant="outline"
          aria-expanded={expand}
          onClick={() => setExpand(!expand)}
        >
          {expand ? "Compact" : "Expand"}
        </Button>
      }
    >
      <Choice
        label="Artifact view"
        options={views.map((v) => v.label)}
        value={selected ?? ""}
        onChange={select}
      />
      <div
        className={
          (expand ? "min-h-96" : "min-h-36") +
          " rounded-md border-(length:--border-width) bg-muted/(--opacity-30) p-4 break-words whitespace-pre-wrap"
        }
      >
        {(views.find((v) => v.label === selected) ?? views[0])?.content}
      </div>
    </Panel>
  )
}
