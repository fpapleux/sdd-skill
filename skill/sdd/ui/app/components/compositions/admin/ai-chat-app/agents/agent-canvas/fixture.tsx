"use client"
import { Composition } from "./index"
import { useState } from "react"
import { Button } from "@/components/ui/button"
import { Input } from "@/components/ui/input"
export default function Fixture() {
  const [selected, select] = useState("Editorial agent")
  const [notes, update] = useState<Record<string, string>>({})
  return (
    <Composition
      canvas={{
        title: "Agent relationships",
        children: (
          <div className="flex min-h-40 flex-wrap items-center justify-center gap-2">
            {["Notebook", "Editorial agent", "Draft"].map((n, i) => (
              <span key={n}>
                {i > 0 && <span aria-hidden="true"> → </span>}
                <Button
                  aria-pressed={selected === n}
                  variant={selected === n ? "default" : "outline"}
                  onClick={() => select(n)}
                >
                  {n}
                </Button>
              </span>
            ))}
          </div>
        ),
      }}
      inspector={{
        title: "Node inspector",
        children: (
          <>
            <strong>{selected}</strong>
            <Input
              aria-label="Node note"
              value={notes[selected] ?? ""}
              onChange={(e) => update({ ...notes, [selected]: e.target.value })}
            />
          </>
        ),
      }}
    />
  )
}
