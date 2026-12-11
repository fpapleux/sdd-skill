"use client"
import { Composition } from "./index"
import { useState } from "react"
import { Input } from "@/components/ui/input"
export default function Fixture() {
  const [heading, setHeading] = useState("Field notebook")

  return (
    <Composition
      preview={{
        title: "Mobile preview",
        children: (
          <div className="mx-auto grid min-h-64 w-48 content-start gap-4 rounded-2xl border-(length:--border-heavy) p-4">
            <small>Studio reader</small>
            <strong>{heading}</strong>
            <p>Three observations from the latest handoff.</p>
          </div>
        ),
      }}
      controls={{
        title: "Copy controls",
        children: (
          <Input
            aria-label="Headline"
            value={heading}
            onChange={(e) => setHeading(e.target.value)}
          />
        ),
      }}
    />
  )
}
