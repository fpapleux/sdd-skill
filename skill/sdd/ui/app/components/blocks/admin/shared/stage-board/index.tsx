"use client"

import { type ReactNode } from "react"
import { Grid } from "@/components/layout"
import { Panel } from "@/components/blocks/admin/surfaces"

export function StageBoard<T>({
  stages,
  rows,
  stageOf,
  keyOf,
  renderCard,
  action,
}: {
  stages: string[]
  rows: T[]
  stageOf: (r: T) => string
  keyOf: (r: T) => string
  renderCard: (r: T) => ReactNode
  action?: (stage: string) => ReactNode
}) {
  return (
    <div data-block="shared/stage-board">
      <Grid columns="three">
        {stages.map((s) => {
          const group = rows.filter((r) => stageOf(r) === s)
          return (
            <Panel
              key={s}
              title={s}
              description={group.length + " records"}
              action={action?.(s)}
            >
              {group.map((r) => (
                <div key={keyOf(r)}>{renderCard(r)}</div>
              ))}
              {!group.length && (
                <p className="text-sm text-muted-foreground">
                  No records at this stage
                </p>
              )}
            </Panel>
          )
        })}
      </Grid>
    </div>
  )
}
