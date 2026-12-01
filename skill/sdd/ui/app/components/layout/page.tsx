import * as React from "react"

const widths = {
  narrow: "max-w-(--page-narrow)",
  default: "max-w-(--page-default)",
  wide: "max-w-(--page-wide)",
} as const

export type PageWidth = keyof typeof widths

/**
 * The outer frame of every page: centered, with the theme's gutters and a
 * named width. Only templates use it; pages use a template.
 */
export function Page({
  width = "default",
  children,
}: {
  width?: PageWidth
  children: React.ReactNode
}) {
  return (
    <main
      data-slot="page"
      data-width={width}
      className={`mx-auto flex w-full flex-col gap-(--section-gap) px-(--page-gutter) py-(--page-block) sm:px-(--page-gutter-wide) ${widths[width]}`}
    >
      {children}
    </main>
  )
}
