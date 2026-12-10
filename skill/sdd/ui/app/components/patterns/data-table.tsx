import * as React from "react"

import { Skeleton } from "@/components/ui/skeleton"
import {
  Table,
  TableBody,
  TableCaption,
  TableCell,
  TableHead,
  TableHeader,
  TableRow,
} from "@/components/ui/table"

import { DataState, type EmptyState, type ErrorState } from "./data-state"

export type Column<T> = {
  /** A unique key; also the row field shown when there is no `cell`. */
  key: string
  header: string
  onSort?: () => void
  sortDirection?: "ascending" | "descending" | "none"
  cell?: (row: T) => React.ReactNode
  align?: "start" | "end"
}

/**
 * The one way to show tabular data. Columns are declared, rows are data; it
 * renders the loading, empty and error states through DataState.
 */
export function DataTable<T>({
  columns,
  rows,
  rowKey,
  status,
  empty,
  error,
  caption,
}: {
  columns: Column<T>[]
  rows: T[]
  rowKey: (row: T) => string
  /** Defaults to "ready", or "empty" when there are no rows. */
  status?: "loading" | "error" | "ready"
  empty: EmptyState
  error?: ErrorState
  caption?: string
}) {
  const resolved =
    status === "loading" || status === "error"
      ? status
      : rows.length === 0
        ? "empty"
        : "ready"
  const align = (column: Column<T>) =>
    column.align === "end" ? "text-right" : undefined

  return (
    <DataState
      status={resolved}
      empty={empty}
      error={error}
      loading={
        <Table>
          <TableHeader>
            <TableRow>
              {columns.map((column) => (
                <TableHead key={column.key}>{column.header}</TableHead>
              ))}
            </TableRow>
          </TableHeader>
          <TableBody>
            {[0, 1, 2].map((index) => (
              <TableRow key={index}>
                {columns.map((column) => (
                  <TableCell key={column.key}>
                    <Skeleton className="h-4 w-full" />
                  </TableCell>
                ))}
              </TableRow>
            ))}
          </TableBody>
        </Table>
      }
    >
      <Table>
        {caption ? <TableCaption>{caption}</TableCaption> : null}
        <TableHeader>
          <TableRow>
            {columns.map((column) => (
              <TableHead
                key={column.key}
                className={align(column)}
                aria-sort={column.sortDirection}
              >
                {column.onSort ? (
                  <button
                    type="button"
                    className="inline-flex items-center gap-1 font-medium"
                    onClick={column.onSort}
                  >
                    {column.header}
                    <span aria-hidden="true">
                      {column.sortDirection === "descending"
                        ? "↓"
                        : column.sortDirection === "ascending"
                          ? "↑"
                          : "↕"}
                    </span>
                  </button>
                ) : (
                  column.header
                )}
              </TableHead>
            ))}
          </TableRow>
        </TableHeader>
        <TableBody>
          {rows.map((row) => (
            <TableRow key={rowKey(row)}>
              {columns.map((column) => (
                <TableCell key={column.key} className={align(column)}>
                  {column.cell
                    ? column.cell(row)
                    : String(
                        (row as Record<string, unknown>)[column.key] ?? ""
                      )}
                </TableCell>
              ))}
            </TableRow>
          ))}
        </TableBody>
      </Table>
    </DataState>
  )
}
