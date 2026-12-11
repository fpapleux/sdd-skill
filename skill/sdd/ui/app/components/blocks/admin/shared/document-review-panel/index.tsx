"use client"

import { useState } from "react"
import { Panel } from "@/components/blocks/admin/surfaces"
import { Input } from "@/components/ui/input"
import { Button } from "@/components/ui/button"
export function DocumentReview({
  title,
  subject,
  comments,
  onComment,
  approved,
  onApprove,
}: {
  title: string
  subject: string
  comments: string[]
  onComment: (v: string) => void
  approved: boolean
  onApprove: () => void
}) {
  const [draft, change] = useState("")
  return (
    <Panel
      id="shared/document-review-panel"
      title={title}
      description={subject}
    >
      {comments.map((c, i) => (
        <p key={i} className="rounded border-(length:--border-width) p-2 text-sm">
          {c}
        </p>
      ))}
      <label className="grid gap-1 text-sm">
        Review comment
        <Input value={draft} onChange={(e) => change(e.target.value)} />
      </label>
      <Button
        variant="outline"
        disabled={!draft.trim()}
        onClick={() => {
          onComment(draft.trim())
          change("")
        }}
      >
        Add comment
      </Button>
      <Button disabled={approved} onClick={onApprove}>
        {approved ? "Approved" : "Approve selection"}
      </Button>
    </Panel>
  )
}
