"use client"
import { Composition } from "./index"
import { useState } from "react"
import { Choice } from "@/components/blocks/admin/surfaces"
import { useReviewPreview } from "@/components/compositions/admin/workspace-preview"
export default function Fixture() {
  const [selected, select] = useState("Overview")
  const docs: Record<string, string> = {
    Overview: "The studio maintains one editorial notebook.",
    "Source policy": "Every published claim links to a reviewed source.",
    "Editorial handoff": "Assign a reviewer before publishing.",
  }
  const text = docs[selected]
  const review = useReviewPreview()
  return (
    <Composition
      document={{
        title: "Editorial agreement",
        children: (
          <>
            <Choice
              label="Section"
              options={["Overview", "Source policy", "Editorial handoff"]}
              value={selected}
              onChange={select}
            />
            <article>{text}</article>
          </>
        ),
      }}
      review={{ title: "Editorial review", ...review(selected) }}
    />
  )
}
