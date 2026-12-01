import * as React from "react"

import { gaps, type Gap } from "./stack"

const columnSets = {
  two: "grid-cols-1 sm:grid-cols-2",
  three: "grid-cols-1 sm:grid-cols-2 lg:grid-cols-3",
  four: "grid-cols-1 sm:grid-cols-2 lg:grid-cols-4",
  "main-aside": "grid-cols-1 lg:grid-cols-[minmax(0,1fr)_20rem]",
  "aside-main": "grid-cols-1 lg:grid-cols-[16rem_minmax(0,1fr)]",
  cards: "grid-cols-[repeat(auto-fill,minmax(16rem,1fr))]",
} as const

export type GridColumns = keyof typeof columnSets

/**
 * Lays children out in named, responsive column sets. Every set collapses to
 * one column on small screens.
 */
export function Grid({
  columns = "two",
  gap = "md",
  children,
}: {
  columns?: GridColumns
  gap?: Gap
  children: React.ReactNode
}) {
  return (
    <div
      data-slot="grid"
      data-columns={columns}
      className={`grid min-w-0 ${columnSets[columns]} ${gaps[gap]}`}
    >
      {children}
    </div>
  )
}
