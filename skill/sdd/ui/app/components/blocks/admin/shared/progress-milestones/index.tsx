"use client"

import { Badge } from "@/components/ui/badge"
import { Progress } from "@/components/ui/progress"

export function Milestones({
  stages,
  current,
}: {
  stages: string[]
  current: number
}) {
  return (
    <div data-block="shared/progress-milestones" className="grid gap-4">
      <Progress
        aria-label="Stage progress"
        value={stages.length > 1 ? (100 * current) / (stages.length - 1) : 100}
      />
      <ol className="flex flex-wrap justify-between gap-2">
        {stages.map((s, i) => (
          <li key={s} aria-current={i === current ? "step" : undefined}>
            <Badge variant={i === current ? "default" : "outline"}>
              {i < current ? "✓ " : ""}
              {s}
            </Badge>
          </li>
        ))}
      </ol>
    </div>
  )
}
