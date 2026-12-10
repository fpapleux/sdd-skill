"use client"
import Link from "next/link"
import { Panel } from "@/components/blocks/admin/surfaces"
export function SettingsNavigation({
  title,
  sections,
  selected,
}: {
  title: string
  sections: { label: string; href: string }[]
  selected: string
}) {
  return (
    <Panel id="settings/settings-navigation" title={title}>
      <nav aria-label={title} className="grid gap-1">
        {sections.map((s) => (
          <Link
            className="rounded px-3 py-2 text-sm aria-[current=page]:bg-muted aria-[current=page]:font-medium"
            key={s.href}
            href={s.href}
            aria-current={s.href === selected ? "page" : undefined}
          >
            {s.label}
          </Link>
        ))}
      </nav>
    </Panel>
  )
}
