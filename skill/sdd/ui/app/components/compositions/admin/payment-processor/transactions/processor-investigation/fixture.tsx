"use client"
import { Composition } from "./index"
import { usePreviewNotes } from "@/components/compositions/admin/preview-notes"

export default function Fixture() {
  return (
    <Composition
      charge={{
        title: "TX-721 · Captured",
        facts: [
          ["Amount", "$240.00"],
          ["Customer", "Lantern Studio"],
          ["Reference", "INV-2041"],
        ],
      }}
      processor={{
        title: "Processor context",
        facts: [
          ["Network", "Card · 4242"],
          ["Authorization", "AUTH-381"],
          ["Settlement", "12 December"],
        ],
      }}
      risk={{
        title: "Risk checks",
        status: "Low risk",
        events: [
          {
            title: "Address match",
            time: "10:24",
            detail: "Billing postcode matches issuer record.",
          },
          {
            title: "Card verification",
            time: "10:24",
            detail: "Security code verified by the test processor.",
          },
        ],
      }}
      notes={usePreviewNotes([])}
    />
  )
}
