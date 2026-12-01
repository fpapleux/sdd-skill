import * as React from "react"

export const gaps = {
  none: "gap-0",
  sm: "gap-(--gap-sm)",
  md: "gap-(--gap-md)",
  lg: "gap-(--gap-lg)",
} as const

export type Gap = keyof typeof gaps

const directions = {
  column: "flex-col",
  row: "flex-row flex-wrap",
} as const

const aligns = {
  stretch: "items-stretch",
  start: "items-start",
  center: "items-center",
  end: "items-end",
  baseline: "items-baseline",
} as const

const justifies = {
  start: "justify-start",
  center: "justify-center",
  end: "justify-end",
  between: "justify-between",
} as const

/**
 * Puts children in a column (default) or a wrapping row with a named gap.
 */
export function Stack({
  direction = "column",
  gap = "md",
  align = "stretch",
  justify = "start",
  children,
}: {
  direction?: keyof typeof directions
  gap?: Gap
  align?: keyof typeof aligns
  justify?: keyof typeof justifies
  children: React.ReactNode
}) {
  return (
    <div
      data-slot="stack"
      className={`flex min-w-0 ${directions[direction]} ${gaps[gap]} ${aligns[align]} ${justifies[justify]}`}
    >
      {children}
    </div>
  )
}
