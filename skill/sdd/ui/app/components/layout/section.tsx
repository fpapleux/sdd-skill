import * as React from "react"

import { Heading } from "./heading"
import { Text } from "./text"

/**
 * A titled part of a page. Sections are spaced by the theme's section gap;
 * their content by the medium gap.
 */
export function Section({
  title,
  description,
  actions,
  children,
}: {
  title?: string
  description?: string
  actions?: React.ReactNode
  children: React.ReactNode
}) {
  const hasHeader = Boolean(title || description || actions)
  return (
    <section
      data-slot="section"
      className="flex min-w-0 flex-col gap-(--gap-md)"
    >
      {hasHeader ? (
        <div className="flex flex-wrap items-end justify-between gap-(--gap-md)">
          <div className="flex min-w-0 flex-col gap-(--gap-sm)">
            {title ? <Heading level="heading">{title}</Heading> : null}
            {description ? <Text tone="muted">{description}</Text> : null}
          </div>
          {actions ? (
            <div className="flex flex-wrap items-center gap-(--gap-sm)">
              {actions}
            </div>
          ) : null}
        </div>
      ) : null}
      {children}
    </section>
  )
}
