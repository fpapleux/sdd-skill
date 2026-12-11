"use client"

import { type ReactNode } from "react"
import { Button } from "@/components/ui/button"
import { Panel } from "@/components/blocks/admin/surfaces"

export function FilterSidebar({
  children,
  count,
  onReset,
}: {
  children: ReactNode
  count: number
  onReset: () => void
}) {
  return (
    <aside data-block="shared/filter-sidebar">
      <Panel title="Filters" description={count + " matching records"}>
        <div className="grid gap-4">{children}</div>
        <Button variant="outline" onClick={onReset}>
          Reset filters
        </Button>
      </Panel>
    </aside>
  )
}
