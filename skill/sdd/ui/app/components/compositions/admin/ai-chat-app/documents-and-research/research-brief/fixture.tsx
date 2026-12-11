"use client"
import { Composition } from "./index"
import { useState } from "react"
import { Button } from "@/components/ui/button"
import { Input } from "@/components/ui/input"
import { Textarea } from "@/components/ui/textarea"
export default function Fixture() {
  const [brief, setBrief] = useState("How do editors verify a handoff?")
  const [items, setItems] = useState([
    "Interview editors",
    "Compare handoff notes",
  ])
  const [item, setItem] = useState("")

  return (
    <Composition
      brief={{
        title: "Brief",
        children: (
          <label className="grid gap-2 text-sm">
            Research question
            <Textarea
              value={brief}
              onChange={(e) => setBrief(e.target.value)}
            />
          </label>
        ),
      }}
      plan={{
        title: "Ordered plan",
        children: (
          <>
            <ol className="list-inside list-decimal">
              {items.map((s, i) => (
                <li key={i}>{s}</li>
              ))}
            </ol>
            <Input
              aria-label="Plan step"
              value={item}
              onChange={(e) => setItem(e.target.value)}
            />
            <Button
              disabled={!item.trim()}
              onClick={() => {
                setItems([...items, item.trim()])
                setItem("")
              }}
            >
              Add step
            </Button>
          </>
        ),
      }}
    />
  )
}
