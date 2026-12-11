import * as React from "react"
import NextLink from "next/link"

const sizes = {
  sm: "text-(length:--type-sm)",
  md: "text-(length:--type-md)",
  lg: "text-(length:--type-lg)",
} as const

const tones = {
  default: "text-foreground",
  muted: "text-muted-foreground",
  destructive: "text-destructive",
} as const

const weights = {
  normal: "font-normal",
  medium: "font-medium",
  strong: "font-semibold",
} as const

export type TextSize = keyof typeof sizes
export type TextTone = keyof typeof tones

/**
 * Body text at a named size, tone and weight. A paragraph by default; use
 * `as="span"` inside other text.
 */
export function Text({
  size = "md",
  tone = "default",
  weight = "normal",
  as: Tag = "p",
  children,
}: {
  size?: TextSize
  tone?: TextTone
  weight?: keyof typeof weights
  as?: "p" | "span"
  children: React.ReactNode
}) {
  return (
    <Tag
      data-slot="text"
      className={`leading-relaxed text-pretty ${sizes[size]} ${tones[tone]} ${weights[weight]}`}
    >
      {children}
    </Tag>
  )
}

/**
 * A link inside text. For a link that looks like a button, use
 * `<Button render={<Link href="..." />} nativeButton={false}>`.
 */
export function TextLink({
  href,
  children,
}: {
  href: string
  children: React.ReactNode
}) {
  return (
    <NextLink
      href={href}
      data-slot="text-link"
      className="font-medium text-primary underline underline-offset-(--line-decoration-offset-4) hover:no-underline"
    >
      {children}
    </NextLink>
  )
}
