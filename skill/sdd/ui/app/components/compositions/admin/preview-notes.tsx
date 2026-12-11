"use client"
import { useState } from "react"
import { Notes } from "@/components/blocks/admin/shared/notes-and-comments"
import type { TimelineEvent } from "@/components/blocks/admin/shared/event-timeline"
export function usePreviewNotes(initial: TimelineEvent[]) {
  const [notes, setNotes] = useState(initial)
  return {
    notes,
    onPost: (text: string) =>
      setNotes((old) => [
        ...old,
        {
          id: crypto.randomUUID(),
          title: text,
          context: "You",
          iso: new Date().toISOString(),
          time: "Just now",
        },
      ]),
  } satisfies React.ComponentProps<typeof Notes>
}
