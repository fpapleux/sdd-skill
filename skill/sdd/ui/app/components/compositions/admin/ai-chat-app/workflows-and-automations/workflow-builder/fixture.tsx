"use client"
import { Composition } from "./index"
import { useState } from "react"
import { Textarea } from "@/components/ui/textarea"
import { Choice } from "@/components/blocks/admin/surfaces"
export default function Fixture() {
  const [selected, select] = useState("Collect sources")
  const [instructions, update] = useState<Record<string, string>>({})
  return (
    <Composition
      steps={{
        title: "Workflow steps",
        children: (
          <Choice
            label="Step"
            options={["Collect sources", "Draft response", "Editorial review"]}
            value={selected}
            onChange={select}
          />
        ),
      }}
      configuration={{
        title: "Step configuration",
        children: (
          <>
            <strong>{selected}</strong>
            <label className="grid gap-2 text-sm">
              Instruction
              <Textarea
                value={instructions[selected] ?? selected}
                onChange={(e) =>
                  update({ ...instructions, [selected]: e.target.value })
                }
              />
            </label>
          </>
        ),
      }}
    />
  )
}
