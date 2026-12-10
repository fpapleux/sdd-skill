"use client"
import { Composition } from "./index"

export default function Fixture() {
  return (
    <Composition
      matrix={{
        title: "Handoff evidence",
        sources: ["Field notes", "Interview summary"],
        claims: [
          {
            name: "Editorial review",
            findings: [
              {
                summary: "Observed",
                reference: "Field notes §2 · The editor reviewed the handoff.",
              },
              {
                summary: "Requested",
                reference:
                  "Interview §4 · Two editors requested a review step.",
              },
            ],
          },
          {
            name: "Source indexing",
            findings: [
              {
                summary: "Partial",
                reference: "Field notes §3 · One source lacked an index.",
              },
              {
                summary: "Confirmed",
                reference: "Interview §5 · Both editors maintain an index.",
              },
            ],
          },
        ],
      }}
    />
  )
}
