"use client"
import { Composition } from "./index"
import { useState } from "react"
import { Button } from "@/components/ui/button"
import { Panel } from "@/components/blocks/admin/surfaces"

export default function Fixture() {
  const [messages, setMessages] = useState([
      {
        id: "1",
        name: "Pilot review",
        status: "Unread",
        facts: [
          ["From", "Ana Reed"],
          ["Time", "10:20"],
        ],
        description: "Please check the pilot handoff before the planning call.",
      },
      {
        id: "2",
        name: "New field notes",
        status: "Unread",
        facts: [
          ["From", "Nora Vale"],
          ["Time", "09:15"],
        ],
        description: "The visit notes are ready for synthesis.",
      },
      {
        id: "3",
        name: "Intake update",
        status: "Read",
        facts: [
          ["From", "Ivo Chen"],
          ["Time", "Yesterday"],
        ],
        description: "The revised intake map is ready for review.",
      },
    ]),
    [selected, setSelected] = useState("0")
  const active = messages[Number(selected)]
  return (
    <Composition
      inbox={{
        title: "Inbox",
        items: messages.map((m, i) => ({
          id: String(i),
          label: m.name,
          summary: m.status + " · " + m.facts[0][1],
        })),
        selected,
        onSelect: setSelected,
        children: (
          <Panel title={active.name} description={active.facts[0][1]}>
            <p>{active.description}</p>
            <Button
              onClick={() =>
                setMessages(
                  messages.map((m) =>
                    m.id === active.id
                      ? {
                          ...m,
                          status: m.status === "Read" ? "Unread" : "Read",
                        }
                      : m
                  )
                )
              }
            >
              {active.status === "Read" ? "Mark unread" : "Mark read"}
            </Button>
          </Panel>
        ),
      }}
    />
  )
}
