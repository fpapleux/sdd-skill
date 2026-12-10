"use client"
import { Composition } from "./index"
import { useState } from "react"
import { RecordCollection } from "@/components/compositions/admin/record-regions"
import type { CatalogRecord } from "@/components/compositions/admin/record-regions"
const issues: CatalogRecord[] = [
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
]
export default function Fixture() {
  const [selected, setSelected] = useState("0")
  const names = ["Nora Vale", "Ivo Chen", "Ana Reed"]
  return (
    <Composition
      capacity={{
        metrics: [
          {
            label: "Allocated",
            value: "13 issues",
            comparison: "Across 3 members",
          },
          {
            label: "At capacity",
            value: "1 member",
            comparison: "Studio tools",
          },
          {
            label: "Available",
            value: "2 members",
            comparison: "Field systems",
          },
        ],
      }}
      assignments={{
        title: "Members",
        items: [
          { id: "0", label: "Nora Vale", summary: "3 issues" },
          { id: "1", label: "Ivo Chen", summary: "6 issues" },
          { id: "2", label: "Ana Reed", summary: "4 issues" },
        ],
        selected,
        onSelect: setSelected,
        children: (
          <RecordCollection
            title="Assigned work"
            identityLabel="Issue"
            records={issues.filter(
              (i) => i.facts[0][1] === names[Number(selected)]
            )}
          />
        ),
      }}
    />
  )
}
