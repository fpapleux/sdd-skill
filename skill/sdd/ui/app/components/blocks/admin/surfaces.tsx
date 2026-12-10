"use client"

import { type ReactNode } from "react"
import {
  Card,
  CardHeader,
  CardTitle,
  CardDescription,
  CardContent,
  CardAction,
} from "@/components/ui/card"

export function Panel({
  title,
  description,
  action,
  children,
  id,
}: {
  title: string
  description?: string
  action?: ReactNode
  children: ReactNode
  id?: string
}) {
  return (
    <Card data-block={id} className="min-w-0">
      <CardHeader>
        <CardTitle>{title}</CardTitle>
        {description && <CardDescription>{description}</CardDescription>}
        {action && <CardAction>{action}</CardAction>}
      </CardHeader>
      <CardContent className="grid min-w-0 gap-4">{children}</CardContent>
    </Card>
  )
}
export function Choice({
  label,
  options,
  value,
  onChange,
}: {
  label: string
  options: string[]
  value: string
  onChange: (v: string) => void
}) {
  return (
    <label className="grid gap-1 text-xs text-muted-foreground">
      {label}
      <select
        aria-label={label}
        className="h-8 rounded-md border-(length:--border-width) bg-background px-2 text-sm text-foreground"
        value={value}
        onChange={(e) => onChange(e.target.value)}
      >
        {options.map((x) => (
          <option key={x}>{x}</option>
        ))}
      </select>
    </label>
  )
}
export function Facts({ items }: { items: [string, ReactNode][] }) {
  return (
    <dl className="grid gap-3">
      {items.map(([label, value]) => (
        <div
          key={label}
          className="flex flex-wrap justify-between gap-2 border-b-(length:--border-width) pb-2 text-sm"
        >
          <dt className="text-muted-foreground">{label}</dt>
          <dd className="font-medium">{value}</dd>
        </div>
      ))}
    </dl>
  )
}
export function LocalTime({ iso, label }: { iso: string; label: string }) {
  return (
    <time dateTime={iso} className="text-xs text-muted-foreground tabular-nums">
      {label}
    </time>
  )
}
