"use client"
import { Composition } from "./index"
import { useState } from "react"
import { Button } from "@/components/ui/button"
export default function Fixture() {
  const [items, setItems] = useState(["Question", "Evidence"])
  const [selected, select] = useState("Question")

  return (
    <Composition
      toolbar={{
        title: "Board tools",
        groups: [{ name: "Create", tools: ["Add note", "Add text"] }],
        onTool: (t) => {
          const name =
            (t === "Add note" ? "Note " : "Text ") + (items.length + 1)
          setItems([...items, name])
          select(name)
        },
      }}
      canvas={{
        title: "Research board",
        children: (
          <div className="flex min-h-44 flex-wrap items-center justify-center gap-3">
            {items.map((n, i) => (
              <Button
                key={n}
                style={{ transform: "rotate(" + (i % 2 ? 3 : -3) + "deg)" }}
                variant={selected === n ? "secondary" : "outline"}
                aria-pressed={selected === n}
                onClick={() => select(n)}
              >
                {n}
              </Button>
            ))}
          </div>
        ),
      }}
    />
  )
}
