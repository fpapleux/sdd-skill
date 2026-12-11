"use client"
import { Composition } from "./index"
import { useRunPreview } from "@/components/compositions/admin/ai-preview"
export default function Fixture() {
  const run = useRunPreview()

  return (
    <Composition
      activity={{
        title: "Agent activity",
        steps: run.steps,
        selected: run.selected,
        onSelect: run.select,
        onDecide: run.approve,
      }}
      trace={run.trace}
      timeline={{
        events: [
          {
            id: run.selected,
            title: run.trace.step,
            context: run.trace.result,
            iso: "2026-12-10T09:30:00Z",
            time: "09:30 UTC",
          },
        ],
      }}
    />
  )
}
