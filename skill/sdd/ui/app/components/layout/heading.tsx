import * as React from "react"

const levels = {
  display: {
    tag: "h1",
    className: "text-(length:--type-display) leading-tight tracking-tight",
  },
  title: {
    tag: "h1",
    className: "text-(length:--type-title) leading-tight tracking-tight",
  },
  heading: {
    tag: "h2",
    className: "text-(length:--type-heading) leading-snug",
  },
  subheading: {
    tag: "h3",
    className: "text-(length:--type-subheading) leading-snug",
  },
} as const

export type HeadingLevel = keyof typeof levels

/**
 * A heading at a named step. The step sets size and the default tag:
 * display and title are h1, heading is h2, subheading is h3. Use `as` only to
 * keep the document outline right.
 */
export function Heading({
  level = "heading",
  as,
  children,
}: {
  level?: HeadingLevel
  as?: "h1" | "h2" | "h3" | "h4"
  children: React.ReactNode
}) {
  const Tag = as ?? levels[level].tag
  return (
    <Tag
      data-slot="heading"
      data-level={level}
      className={`font-heading [font-weight:var(--heading-weight)] [text-align:var(--heading-alignment)] text-balance text-foreground ${levels[level].className}`}
    >
      {children}
    </Tag>
  )
}
