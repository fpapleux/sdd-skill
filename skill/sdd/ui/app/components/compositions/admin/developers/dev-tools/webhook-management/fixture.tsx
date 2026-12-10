"use client"
import { Composition } from "./index"
import { useState } from "react"
import { Choice } from "@/components/blocks/admin/surfaces"
export default function Fixture() {
  const [endpoints, setEndpoints] = useState([
    {
      id: "editorial",
      name: "Editorial hook",
      url: "https://studio.example.test/events",
      event: "review.ready",
      enabled: true,
    },
    {
      id: "archive",
      name: "Archive hook",
      url: "https://archive.example.test/events",
      event: "export.done",
      enabled: false,
    },
  ])
  const [event, setEvent] = useState("All")
  return (
    <Composition
      events={{
        title: "Subscriptions",
        children: (
          <Choice
            label="Subscribed event"
            value={event}
            onChange={setEvent}
            options={["All", "review.ready", "export.done"]}
          />
        ),
      }}
      endpoints={{
        endpoints: endpoints.filter(
          (e) => event === "All" || e.event === event
        ),
        onToggle: (id) =>
          setEndpoints(
            endpoints.map((e) =>
              e.id === id ? { ...e, enabled: !e.enabled } : e
            )
          ),
      }}
    />
  )
}
