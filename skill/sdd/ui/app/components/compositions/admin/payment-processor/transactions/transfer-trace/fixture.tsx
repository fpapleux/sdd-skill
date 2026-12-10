"use client"
import { Composition } from "./index"
import { EventTimeline } from "@/components/blocks/admin/shared/event-timeline"

export default function Fixture() {
  return (
    <Composition
      sender={{
        title: "Sender",
        facts: [
          ["Account", "Cedar Assembly"],
          ["Account ending", "•• 6132"],
          ["Amount", "$1,680.00"],
        ],
      }}
      recipient={{
        title: "Recipient",
        facts: [
          ["Account", "Field office"],
          ["Account ending", "•• 8804"],
          ["Reference", "INV-2042"],
        ],
      }}
      checks={{
        title: "Payload checks",
        status: "Validated",
        events: [
          {
            title: "Reference present",
            time: "10:08",
            detail:
              "Invoice reference INV-2042 matches the outstanding charge.",
          },
          {
            title: "Destination verified",
            time: "10:08",
            detail:
              "The recipient account matches the registered settlement account.",
          },
        ],
      }}
      trace={{
        title: "Transfer events",
        children: (
          <EventTimeline
            events={[
              {
                id: "0",
                title: "Instruction received",
                context: "Bank transfer TX-722 accepted.",
                iso: "2026-12-10T10:07:00Z",
                time: "10:07 UTC",
              },
              {
                id: "1",
                title: "Settlement queued",
                context: "Awaiting the next clearing cycle.",
                iso: "2026-12-10T10:08:00Z",
                time: "10:08 UTC",
              },
            ]}
          />
        ),
      }}
    />
  )
}
