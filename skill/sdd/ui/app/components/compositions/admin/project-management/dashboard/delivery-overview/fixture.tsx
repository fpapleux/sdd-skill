"use client"
import { Composition } from "./index"

export default function Fixture() {
  return (
    <Composition
      sprint={{
        title: "Sprint health",
        status: "On track",
        events: [
          {
            title: "Field review complete",
            time: "09:20",
            detail: "All three field visits have written summaries.",
          },
          {
            title: "Pilot requires intake map",
            time: "11:30",
            detail: "Ivo is scheduled to deliver the map on 11 December.",
          },
        ],
      }}
      budget={{
        label: "Budget available",
        value: "$12,400",
        comparison: "of $40,000 allocation",
        series: [28, 26, 21, 17, 12],
      }}
      milestones={{
        stages: ["Discovery", "Mapping", "Pilot", "Release"],
        current: 1,
      }}
      currentWork={{
        title: "Current work",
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
    />
  )
}
