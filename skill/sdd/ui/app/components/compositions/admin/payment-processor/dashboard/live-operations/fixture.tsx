"use client"
import { Composition } from "./index"
import { EventTimeline } from "@/components/blocks/admin/shared/event-timeline"

export default function Fixture() {
  return (
    <Composition
      events={{
        title: "Payment events",
        children: (
          <EventTimeline
            events={[
              {
                id: "0",
                title: "Payment captured",
                context: "Lantern Studio · TX-721 · $240.00",
                iso: "2026-12-10T10:24:00Z",
                time: "10:24 UTC",
              },
              {
                id: "1",
                title: "Transfer pending",
                context: "Cedar Assembly · TX-722 · $1,680.00",
                iso: "2026-12-10T10:08:00Z",
                time: "10:08 UTC",
              },
            ]}
          />
        ),
      }}
      health={{
        title: "Processor health",
        status: "Operational",
        events: [
          {
            title: "Card network",
            time: "10:25",
            detail: "Authorization median 185 ms.",
          },
          {
            title: "Transfer service",
            time: "10:23",
            detail: "All settlement queues healthy.",
          },
        ],
      }}
      risk={{
        title: "Risk exceptions",
        status: "1 review",
        events: [
          {
            title: "TX-723 · issuer decline",
            time: "10:01",
            detail: "Review the funding source before another capture attempt.",
          },
        ],
      }}
      routing={{
        title: "Routing context",
        facts: [
          ["Cards", "Primary US processor"],
          ["Bank transfers", "European clearing"],
          ["Fallback", "Enabled for timeout"],
        ],
      }}
    />
  )
}
