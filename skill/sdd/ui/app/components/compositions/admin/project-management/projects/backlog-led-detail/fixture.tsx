"use client"
import { Composition } from "./index"
import { usePreviewNotes } from "@/components/compositions/admin/preview-notes"

export default function Fixture() {
  return (
    <Composition
      backlog={{
        title: "Field atlas backlog",
        identityLabel: "Issue",
        records: [
          {
            id: "1",
            name: "PM-41 · Review field notes",
            status: "Review",
            facts: [
              ["Owner", "Nora Vale"],
              ["Due", "10 Dec"],
              ["Priority", "High"],
            ],
            description:
              "Summarize the three site visits and share findings with design.",
          },
          {
            id: "2",
            name: "PM-42 · Map intake flow",
            status: "In progress",
            facts: [
              ["Owner", "Ivo Chen"],
              ["Due", "11 Dec"],
              ["Priority", "High"],
            ],
            description: "Outline the intake path before handoff.",
          },
          {
            id: "3",
            name: "PM-43 · Pilot onboarding",
            status: "Planned",
            facts: [
              ["Owner", "Ana Reed"],
              ["Due", "15 Dec"],
              ["Priority", "Normal"],
            ],
            description: "Run the revised intake with two pilot teams.",
          },
        ],
        mode: "table",
        filterDate: false,
      }}
      contributors={{
        title: "Contributors",
        facts: [
          ["Research lead", "Nora Vale"],
          ["Producer", "Ana Reed"],
        ],
      }}
      time={{
        label: "Tracked effort",
        value: "18 h",
        comparison: "this sprint",
        series: [3, 2, 6, 4, 3],
      }}
      notes={usePreviewNotes([])}
    />
  )
}
