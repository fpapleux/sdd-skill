"use client"
import Link from "next/link"
import { Button } from "@/components/ui/button"
export function StatusRecoveryCard({
  code,
  title,
  description,
  action,
  feedback,
}: {
  code: 401 | 403 | 404 | 500 | 503
  title: string
  description: string
  action: { label: string; href: string } | { label: string; run: () => void }
  feedback?: string
}) {
  return (
    <div
      data-block="shared/status-and-recovery-card"
      className="grid justify-items-center gap-3 py-6 text-center"
    >
      <span className="font-mono text-4xl font-semibold">{code}</span>
      <h2 className="text-xl font-medium">{title}</h2>
      <p className="text-sm text-muted-foreground">{description}</p>
      {"href" in action ? (
        <Link
          className="rounded-md bg-primary px-4 py-2 text-sm text-primary-foreground"
          href={action.href}
        >
          {action.label}
        </Link>
      ) : (
        <Button onClick={action.run}>{action.label}</Button>
      )}
      {feedback && <p role="status">{feedback}</p>}
    </div>
  )
}
