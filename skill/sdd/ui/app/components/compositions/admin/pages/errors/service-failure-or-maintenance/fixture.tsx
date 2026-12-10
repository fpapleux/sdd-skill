"use client"
import { Composition } from "./index"
import { useState } from "react"
import { Choice } from "@/components/blocks/admin/surfaces"
export default function Fixture() {
  const [message, feedback] = useState("")
  const states = {
    "500": {
      code: 500,
      title: "Service error",
      description: "The request could not be completed.",
      action: {
        label: "Retry request",
        run: () => feedback("Request retried locally."),
      },
    },
    "503": {
      code: 503,
      title: "Scheduled maintenance",
      description: "The workspace is undergoing scheduled maintenance.",
      action: {
        label: "Check status",
        run: () => feedback("Maintenance update requested."),
      },
    },
  } as const
  const [code, select] = useState<keyof typeof states>("500")
  return (
    <Composition
      example={{
        title: "Example response",
        children: (
          <Choice
            label="Service status"
            options={["500", "503"]}
            value={code}
            onChange={(v) => {
              select(v as keyof typeof states)
              feedback("")
            }}
          />
        ),
      }}
      recovery={{ ...states[code], feedback: message }}
    />
  )
}
