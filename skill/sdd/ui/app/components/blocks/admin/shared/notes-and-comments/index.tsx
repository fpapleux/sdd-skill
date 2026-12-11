"use client"

import { useState, type ComponentProps } from "react"
import { Button } from "@/components/ui/button"
import { Textarea } from "@/components/ui/textarea"
import { Panel } from "@/components/blocks/admin/surfaces"
import { EventTimeline } from "@/components/blocks/admin/shared/event-timeline"

export function Notes({
  notes,
  onPost,
}: {
  notes: ComponentProps<typeof EventTimeline>["events"]
  onPost: (text: string) => void
}) {
  const [draft, setDraft] = useState("")
  return (
    <Panel id="shared/notes-and-comments" title="Internal notes">
      <EventTimeline events={notes} />
      <label className="grid gap-2 text-sm">
        New note
        <Textarea value={draft} onChange={(e) => setDraft(e.target.value)} />
      </label>
      <Button
        disabled={!draft.trim()}
        onClick={() => {
          onPost(draft.trim())
          setDraft("")
        }}
      >
        Post note
      </Button>
    </Panel>
  )
}
