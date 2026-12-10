"use client"
import { Composition } from "./index"
import { useRunPreview } from "@/components/compositions/admin/ai-preview"
export default function Fixture() {
  const run = useRunPreview()

  return (
    <Composition
      results={{
        title: "Agent results",
        views: [
          {
            label: "Draft",
            content: "Two source references support the editorial handoff.",
          },
          {
            label: "Citations",
            content: "Field notes §2 · Interview summary §4",
          },
        ],
      }}
      decision={{
        title: "Run decision",
        steps: run.steps,
        selected: run.selected,
        onSelect: run.select,
        onDecide: run.approve,
      }}
    />
  )
}
