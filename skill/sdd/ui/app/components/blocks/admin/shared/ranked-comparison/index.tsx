"use client"

import { Badge } from "@/components/ui/badge"
import { Panel } from "@/components/blocks/admin/surfaces"

export function Ranked({
  title,
  items,
}: {
  title: string
  items: { label: string; count: number }[]
}) {
  return (
    <Panel id="shared/ranked-comparison" title={title}>
      <ol className="grid gap-3">
        {[...items]
          .sort((a, b) => b.count - a.count)
          .map((v, i) => (
            <li
              key={v.label}
              className="flex items-center justify-between border-b-(length:--border-width) pb-2 text-sm"
            >
              <span>
                {i + 1}. {v.label}
              </span>
              <Badge variant="secondary">
                {v.count.toLocaleString("en-US")}
              </Badge>
            </li>
          ))}
      </ol>
    </Panel>
  )
}
