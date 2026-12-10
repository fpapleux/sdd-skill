"use client"
import { Composition } from "./index"
import { useState } from "react"
export default function Fixture() {
  const [slides, change] = useState([
    {
      id: "opening",
      title: "Editorial handoff",
      body: "One owner for every review.",
      notes: "Introduce the review process.",
    },
    {
      id: "sources",
      title: "Evidence first",
      body: "Link every claim to its source passage.",
      notes: "Show the source notebook.",
    },
  ])
  const [selected, select] = useState("opening")
  const [alignment, align] = useState<"left" | "center">("left")
  return (
    <Composition
      formatting={{
        title: "Slide formatting",
        groups: [{ name: "Paragraph", tools: ["Align left", "Align center"] }],
        onTool: (t) => align(t === "Align left" ? "left" : "center"),
      }}
      slides={{
        slides,
        selected,
        onSelect: select,
        alignment,
        onNotes: (id, notes) =>
          change(slides.map((s) => (s.id === id ? { ...s, notes } : s))),
      }}
    />
  )
}
