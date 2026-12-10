"use client"

import { useState } from "react"
import { Button } from "@/components/ui/button"
import { DataTable, type Column } from "@/components/patterns"

export function ResultsTable<T>({
  rows,
  columns,
  rowKey,
  pageSize = 5,
  paginate = true,
}: {
  rows: T[]
  columns: Column<T>[]
  rowKey: (r: T) => string
  pageSize?: number
  paginate?: boolean
}) {
  const [page, setPage] = useState(0)
  const last = Math.max(0, Math.ceil(rows.length / pageSize) - 1)
  const active = Math.min(page, last)
  return (
    <div data-block="shared/results-table" className="grid gap-3">
      <DataTable
        rows={
          paginate
            ? rows.slice(active * pageSize, (active + 1) * pageSize)
            : rows
        }
        columns={columns}
        rowKey={rowKey}
        empty={{ title: "No matching records" }}
      />
      {paginate && rows.length > 0 && (
        <div className="flex items-center justify-end gap-3 text-xs">
          <Button
            variant="outline"
            size="sm"
            disabled={!active}
            onClick={() => setPage(active - 1)}
          >
            Previous
          </Button>
          Page {active + 1} of {last + 1}
          <Button
            variant="outline"
            size="sm"
            disabled={active === last}
            onClick={() => setPage(active + 1)}
          >
            Next page
          </Button>
        </div>
      )}
    </div>
  )
}
