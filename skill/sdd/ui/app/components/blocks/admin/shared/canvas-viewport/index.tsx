"use client"

import { useState, type ReactNode } from "react"
import { Button } from "@/components/ui/button"
import { Panel } from "@/components/blocks/admin/surfaces"
export function CanvasViewport({
  title,
  children,
}: {
  title: string
  children: ReactNode
}) {
  const [zoom, change] = useState(100)
  return (
    <Panel id="shared/canvas-viewport" title={title}>
      <div className="overflow-auto rounded-lg border-(length:--border-width) bg-muted/(--opacity-40)">
        <div
          style={{
            width: zoom + "%",
            minHeight: (220 * zoom) / 100,
            fontSize: zoom + "%",
          }}
          className="relative grid content-center gap-2 p-4"
        >
          {children}
        </div>
      </div>
      <div className="flex items-center justify-center gap-2">
        <Button
          size="sm"
          variant="outline"
          disabled={zoom <= 50}
          onClick={() => change(zoom - 25)}
        >
          Zoom out
        </Button>
        <output>{zoom}%</output>
        <Button
          size="sm"
          variant="outline"
          disabled={zoom >= 200}
          onClick={() => change(zoom + 25)}
        >
          Zoom in
        </Button>
      </div>
    </Panel>
  )
}
