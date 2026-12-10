"use client"
import { Composition } from "./index"
import { useState } from "react"

export default function Fixture() {
  const [steps, setSteps] = useState<
      {
        id: string
        name: string
        status: string
        result: string
        decision?: string
      }[]
    >([
      {
        id: "received",
        name: "Receive payment",
        status: "Complete",
        result: "Payment instruction accepted.",
      },
      {
        id: "review",
        name: "Review authorization",
        status: "Pending",
        result: "A simulated approval is required before settlement.",
        decision: "Approve test payment",
      },
      {
        id: "settle",
        name: "Settle funds",
        status: "Waiting",
        result: "Settlement waits for authorization.",
      },
    ]),
    [selected, setSelected] = useState("review")
  const active = steps.find((s) => s.id === selected)!
  return (
    <Composition
      workflow={{
        title: "Payment stages",
        steps,
        selected,
        onSelect: setSelected,
        onDecide: () =>
          setSteps(
            steps.map((s) =>
              s.id === "review"
                ? {
                    ...s,
                    status: "Complete",
                    result: "Test authorization approved.",
                    decision: undefined,
                  }
                : s.id === "settle"
                  ? {
                      ...s,
                      status: "Queued",
                      result: "Settlement is queued for the next cycle.",
                    }
                  : s
            )
          ),
      }}
      context={{
        title: "Event context",
        facts: [
          ["Stage", active.name],
          ["State", active.status],
          ["Result", active.result],
          ["Reference", "PAY-108"],
        ],
      }}
    />
  )
}
