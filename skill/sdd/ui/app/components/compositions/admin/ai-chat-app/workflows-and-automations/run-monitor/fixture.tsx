"use client"
import { Composition } from "./index"
import { useRunPreview } from "@/components/compositions/admin/ai-preview"
export default function Fixture() {
  const run = useRunPreview()

  return (
    <Composition
      stages={{
        title: "Execution stages",
        steps: run.steps,
        selected: run.selected,
        onSelect: run.select,
        onDecide: run.approve,
      }}
      trace={run.trace}
    />
  )
}
