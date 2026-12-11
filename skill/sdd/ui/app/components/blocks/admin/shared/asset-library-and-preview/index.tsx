"use client"

import { useState, type ReactNode } from "react"
import { Panel } from "@/components/blocks/admin/surfaces"
import { Input } from "@/components/ui/input"
import { Button } from "@/components/ui/button"
import { Grid } from "@/components/layout"
export function AssetLibrary({
  title,
  items,
  selected,
  onSelect,
  preview,
}: {
  title: string
  items: { id: string; name: string; category: string }[]
  selected: string
  onSelect: (id: string) => void
  preview: ReactNode
}) {
  const [query, search] = useState("")
  const visible = items.filter((i) =>
    (i.name + " " + i.category).toLowerCase().includes(query.toLowerCase())
  )
  return (
    <div data-block="shared/asset-library-and-preview">
      <Grid columns="aside-main">
        <Panel title={title}>
          <Input
            type="search"
            aria-label={"Search " + title}
            value={query}
            onChange={(e) => search(e.target.value)}
          />
          {visible.map((i) => (
            <Button
              key={i.id}
              className="h-auto flex-col items-start text-left whitespace-normal"
              variant={selected === i.id ? "secondary" : "ghost"}
              aria-pressed={selected === i.id}
              onClick={() => onSelect(i.id)}
            >
              {i.name}
              <small>{i.category}</small>
            </Button>
          ))}
          {!visible.length && <p>No matches</p>}
        </Panel>
        {preview}
      </Grid>
    </div>
  )
}
