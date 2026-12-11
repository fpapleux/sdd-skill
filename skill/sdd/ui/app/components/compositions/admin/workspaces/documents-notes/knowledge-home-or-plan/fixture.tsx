"use client"
import { Composition } from "./index"
import { useState } from "react"
import { Button } from "@/components/ui/button"
export default function Fixture() {
  const [selected, select] = useState("Editorial handbook")
  const [progress, setProgress] = useState<Record<string, number>>({})
  const current = progress[selected] ?? 0
  return (
    <Composition
      recent={{
        title: "Recent plans",
        children: (
          <div className="grid gap-3 sm:grid-cols-2">
            {["Editorial handbook", "Release checklist"].map((s) => (
              <Button
                className="h-auto justify-start py-5"
                variant={selected === s ? "secondary" : "outline"}
                key={s}
                onClick={() => select(s)}
              >
                {s}
              </Button>
            ))}
          </div>
        ),
      }}
      plan={{
        title: "Plan detail",
        children: (
          <>
            <strong>{selected}</strong>
            <p>
              {selected === "Editorial handbook"
                ? "Related work: source review guide"
                : "Related work: publication approvals"}
            </p>
            <Button
              disabled={current >= 2}
              onClick={() =>
                setProgress({ ...progress, [selected]: current + 1 })
              }
            >
              Advance milestone
            </Button>
          </>
        ),
      }}
      milestones={{ stages: ["Outline", "Verify", "Publish"], current }}
    />
  )
}
