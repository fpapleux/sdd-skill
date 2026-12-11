"use client"

import { useState } from "react"
import { Button } from "@/components/ui/button"
import { Panel } from "@/components/blocks/admin/surfaces"
export type Dependency = {
  id: string
  label: string
  requires: string[]
  critical: boolean
}
export function DependencyMap({
  nodes,
  title,
}: {
  nodes: Dependency[]
  title: string
}) {
  const [selected, select] = useState(nodes[0]?.id),
    [critical, filter] = useState(false),
    [zoom, setZoom] = useState(1)
  const visible = nodes.filter((n) => !critical || n.critical),
    active = visible.find((n) => n.id === selected) ?? visible[0]
  const point = (i: number) => ({ x: 100 + i * 160, y: i % 2 ? 100 : 45 })
  return (
    <Panel id="shared/dependency-map" title={title}>
      <div className="flex flex-wrap gap-2">
        <Button
          variant="outline"
          aria-pressed={critical}
          onClick={() => filter(!critical)}
        >
          Critical path
        </Button>
        <Button variant="outline" onClick={() => setZoom(zoom === 1 ? 1.3 : 1)}>
          {zoom === 1 ? "Zoom in" : "Reset zoom"}
        </Button>
      </div>
      <div className="overflow-x-auto rounded-md border-(length:--border-width) bg-muted/(--opacity-30)">
        <div
          className="relative h-40"
          style={{ width: Math.max(300, visible.length * 165) * zoom }}
        >
          <svg
            aria-hidden="true"
            className="absolute inset-0 h-full w-full"
            viewBox={"0 0 " + Math.max(300, visible.length * 165) + " 160"}
            preserveAspectRatio="none"
          >
            {visible.flatMap((n, i) =>
              n.requires.map((id) => {
                const j = visible.findIndex((x) => x.id === id)
                if (j < 0) return null
                const a = point(j),
                  b = point(i)
                return (
                  <line
                    key={id + n.id}
                    x1={a.x}
                    y1={a.y}
                    x2={b.x}
                    y2={b.y}
                    stroke="var(--primary)"
                    strokeWidth="var(--chart-line-width)"
                  />
                )
              })
            )}
          </svg>
          {visible.map((n, i) => (
            <Button
              key={n.id}
              size="sm"
              variant={active?.id === n.id ? "default" : "outline"}
              className="absolute -translate-x-1/2 -translate-y-1/2"
              style={{ left: point(i).x * zoom, top: point(i).y }}
              onClick={() => select(n.id)}
            >
              {n.label}
            </Button>
          ))}
        </div>
      </div>
      {active && (
        <p aria-live="polite" className="text-sm">
          {active.label} ·{" "}
          {active.requires.length
            ? "Requires " +
              active.requires
                .map((id) => nodes.find((n) => n.id === id)?.label ?? id)
                .join(", ")
            : "No prerequisites"}
        </p>
      )}
    </Panel>
  )
}
