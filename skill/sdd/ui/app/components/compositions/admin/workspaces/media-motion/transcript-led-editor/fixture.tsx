"use client"
import { Composition } from "./index"
import { useState } from "react"
import { Button } from "@/components/ui/button"
import { Textarea } from "@/components/ui/textarea"
import { useObjects } from "@/components/compositions/admin/workspace-preview"
export default function Fixture() {
  const work = useObjects(
    ["Opening", "Interview", "Closing"],
    "Transcript",
    "Draft"
  )
  const [position, seek] = useState(0)
  const [copy, save] = useState<Record<string, string>>({
    Opening: "Welcome to the field studio.",
    Interview: "How did the handoff work?",
    Closing: "Thank you for the notes.",
  })
  return (
    <Composition
      transcript={{
        title: "Transcript",
        children: (
          <>
            {["Opening", "Interview", "Closing"].map((c, i) => (
              <Button
                key={c}
                variant={c === work.selected ? "secondary" : "outline"}
                onClick={() => {
                  work.select(c)
                  seek(i * 4)
                }}
              >
                {i * 4} s · {c}
              </Button>
            ))}
            <label className="grid gap-2 text-sm">
              Passage
              <Textarea
                value={copy[work.selected]}
                onChange={(e) =>
                  save({ ...copy, [work.selected]: e.target.value })
                }
              />
            </label>
          </>
        ),
      }}
      playback={{
        title: "Transcript playback",
        duration: 12,
        position,
        onSeek: seek,
        selected: work.selected,
        onSelect: work.select,
        tracks: [
          {
            name: "Sequence",
            clips: [
              { id: "Opening", name: "Opening", start: 0, end: 4 },
              { id: "Interview", name: "Interview", start: 4, end: 8 },
              { id: "Closing", name: "Closing", start: 8, end: 12 },
            ],
          },
          {
            name: "Markers",
            clips: [{ id: "Closing", name: "Review cue", start: 8, end: 12 }],
          },
        ],
      }}
    />
  )
}
