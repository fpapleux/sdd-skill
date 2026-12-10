"use client"

import type { ReactNode } from "react"
import { Button } from "@/components/ui/button"
import { Panel } from "@/components/blocks/admin/surfaces"
export function SelectionPanes({
  title,
  items,
  selected,
  onSelect,
  children,
}: {
  title: string
  items: { id: string; label: string; summary: string }[]
  selected: string
  onSelect: (id: string) => void
  children: ReactNode
}) {
  return (
    <section
      data-block="shared/selection-and-detail-panes"
      className="grid min-w-0 items-start gap-4 md:grid-cols-[minmax(12rem,1fr)_minmax(0,2fr)]"
    >
      <Panel title={title}>
        {items.map((i) => (
          <Button
            key={i.id}
            type="button"
            aria-pressed={selected === i.id}
            variant={selected === i.id ? "secondary" : "ghost"}
            className="h-auto w-full flex-col items-start py-3 text-left whitespace-normal"
            onClick={() => onSelect(i.id)}
          >
            {i.label}
            <span className="text-xs text-muted-foreground">{i.summary}</span>
          </Button>
        ))}
      </Panel>
      <div aria-live="polite" className="min-w-0">
        {children}
      </div>
    </section>
  )
}
