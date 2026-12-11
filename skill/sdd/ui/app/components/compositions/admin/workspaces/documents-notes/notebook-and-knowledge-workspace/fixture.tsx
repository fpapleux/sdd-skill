"use client"
import { Composition } from "./index"
import { useState } from "react"
import { Button } from "@/components/ui/button"
import { Textarea } from "@/components/ui/textarea"
export default function Fixture() {
  const [selected, select] = useState("Overview")
  const [docs, save] = useState<Record<string, string>>({
    Overview: "The studio maintains one editorial notebook.",
    "Source policy": "Every published claim links to a reviewed source.",
    "Editorial handoff": "Assign a reviewer before publishing.",
  })
  const text = docs[selected]
  const update = (v: string) => save({ ...docs, [selected]: v })
  return (
    <Composition
      pages={{
        title: "Notebook",
        group: "Studio knowledge",
        items: ["Overview", "Source policy", "Editorial handoff"],
        selected,
        onSelect: select,
      }}
      document={{
        title: "Writing surface",
        children: (
          <>
            <strong>{selected}</strong>
            <label className="grid gap-2 text-sm">
              Page text
              <Textarea value={text} onChange={(e) => update(e.target.value)} />
            </label>
          </>
        ),
      }}
      links={{
        title: "Related page",
        children: (
          <Button
            variant="link"
            onClick={() =>
              select(
                selected === "Source policy"
                  ? "Editorial handoff"
                  : "Source policy"
              )
            }
          >
            {selected === "Source policy"
              ? "Editorial handoff"
              : "Source policy"}
          </Button>
        ),
      }}
    />
  )
}
