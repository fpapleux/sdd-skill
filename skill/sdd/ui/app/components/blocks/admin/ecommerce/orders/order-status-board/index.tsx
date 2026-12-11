"use client"

import { useState } from "react"
import { RowActions } from "@/components/blocks/admin/shared/record-row-actions"
import { RecordCard } from "@/components/blocks/admin/shared/record-card"
import { StageBoard } from "@/components/blocks/admin/shared/stage-board"
import { type Order, money } from "@/components/blocks/admin/ecommerce/records"

export function OrderBoard({
  rows,
  stages,
  onMove,
}: {
  rows: Order[]
  stages: string[]
  onMove: (id: string, stage: string) => void
}) {
  const [ascending, setAscending] = useState<string[]>([])
  const ordered = [...rows].sort(
    (a, b) =>
      a.stage.localeCompare(b.stage) ||
      (ascending.includes(a.stage) ? a.total - b.total : b.total - a.total)
  )
  return (
    <div data-block="ecommerce/orders/order-status-board">
      <StageBoard
        rows={ordered}
        stages={stages}
        stageOf={(r) => r.stage}
        keyOf={(r) => r.id}
        action={(s) => (
          <RowActions
            label={"Actions for " + s}
            actions={[
              {
                name: ascending.includes(s)
                  ? "Highest total first"
                  : "Lowest total first",
                run: () =>
                  setAscending((v) =>
                    v.includes(s) ? v.filter((x) => x !== s) : [...v, s]
                  ),
              },
            ]}
          />
        )}
        renderCard={(r) => (
          <RecordCard
            name={r.id}
            href={r.href}
            status={r.stage}
            facts={[
              ["Customer", r.customer],
              ["Total", money(r.total)],
            ]}
            action={
              <RowActions
                label={"Move " + r.id}
                actions={stages
                  .filter((s) => s !== r.stage)
                  .map((s) => ({
                    name: "Move to " + s,
                    run: () => onMove(r.id, s),
                  }))}
              />
            }
          />
        )}
      />
    </div>
  )
}
