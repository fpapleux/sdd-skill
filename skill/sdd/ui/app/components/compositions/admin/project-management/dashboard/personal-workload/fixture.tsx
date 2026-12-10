"use client"
import { Composition } from "./index"
import { useState } from "react"
import { Button } from "@/components/ui/button"
import { Choice } from "@/components/blocks/admin/surfaces"
import { Stack } from "@/components/layout"

export default function Fixture() {
  const names = [
    "PM-41 · Review field notes",
    "PM-42 · Map intake flow",
    "PM-43 · Pilot onboarding",
  ]
  const [issue, setIssue] = useState(names[0]),
    [start, setStart] = useState<{ at: number; issue: string } | null>(null),
    [elapsed, setElapsed] = useState<Record<string, number>>({})
  return (
    <Composition
      status={{
        title: "Issue status",
        items: [
          { label: "Planned", count: 3 },
          { label: "In progress", count: 2 },
          { label: "Review", count: 1 },
        ],
      }}
      hours={{
        label: "Logged time",
        value: "24 h",
        comparison: "this week",
        series: [4, 6, 3, 7, 4],
      }}
      tracker={{
        title: "Time tracker",
        children: (
          <Stack>
            <Choice
              label="Track issue"
              options={names}
              value={issue}
              onChange={setIssue}
            />
            <p role="status">
              {start === null
                ? "Logged " +
                  Math.round((elapsed[issue] ?? 0) / 1000) +
                  " seconds"
                : "Tracking " + start.issue}
            </p>
            <Button
              onClick={() => {
                if (start === null) setStart({ at: Date.now(), issue })
                else {
                  const duration = Date.now() - start.at
                  setElapsed((previous) => ({
                    ...previous,
                    [start.issue]: (previous[start.issue] ?? 0) + duration,
                  }))
                  setIssue(start.issue)
                  setStart(null)
                }
              }}
            >
              {start === null ? "Start timer" : "Stop timer"}
            </Button>
          </Stack>
        ),
      }}
      issues={{
        title: "Assigned issues",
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
