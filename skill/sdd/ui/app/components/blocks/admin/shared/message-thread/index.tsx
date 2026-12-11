"use client"

import { useState, type ReactNode } from "react"
import { Panel } from "@/components/blocks/admin/surfaces"
import { Button } from "@/components/ui/button"
import { Textarea } from "@/components/ui/textarea"
export type Message = {
  id: string
  author: string
  time: string
  text: string
  attachments?: ReactNode
  action?: ReactNode
}
export function MessageThread({
  title,
  messages,
  onReply,
}: {
  title: string
  messages: Message[]
  onReply?: (text: string) => void
}) {
  const [draft, setDraft] = useState("")
  return (
    <Panel id="shared/message-thread" title={title}>
      {messages.map((m) => (
        <article key={m.id} className="grid gap-2 rounded-md border-(length:--border-width) p-4">
          <header className="flex flex-wrap items-baseline justify-between gap-2">
            <strong>{m.author}</strong>
            <span className="text-xs text-muted-foreground">{m.time}</span>
          </header>
          <p className="text-sm">{m.text}</p>
          {m.attachments}
          {m.action}
        </article>
      ))}
      {onReply && (
        <>
          <label className="grid gap-1 text-sm">
            Reply
            <Textarea
              value={draft}
              onChange={(e) => setDraft(e.target.value)}
            />
          </label>
          <Button
            disabled={!draft.trim()}
            onClick={() => {
              onReply(draft.trim())
              setDraft("")
            }}
          >
            Add reply
          </Button>
        </>
      )}
    </Panel>
  )
}
