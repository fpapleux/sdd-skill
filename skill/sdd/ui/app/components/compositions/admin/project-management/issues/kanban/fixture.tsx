"use client"
import { Composition } from "./index"
import { useState } from "react"
import { Choice } from "@/components/blocks/admin/surfaces"
import { StageBoard } from "@/components/blocks/admin/shared/stage-board"
import { Panel } from "@/components/blocks/admin/surfaces"

export default function Fixture() {
  const [rows, setRows] = useState([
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
  ])
  const stages = ["Planned", "In progress", "Review"]
  return (
    <Composition
      board={{
        title: "Issue board",
        children: (
          <StageBoard
            stages={stages}
            rows={rows}
            keyOf={(i) => i.id}
            stageOf={(i) => i.status}
            renderCard={(i) => (
              <Panel title={i.name} description={i.facts[0][1]}>
                <Choice
                  label={"Stage for " + i.name}
                  options={stages}
                  value={i.status}
                  onChange={(status) =>
                    setRows(
                      rows.map((r) => (r.id === i.id ? { ...r, status } : r))
                    )
                  }
                />
              </Panel>
            )}
          />
        ),
      }}
      health={{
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
    />
  )
}
