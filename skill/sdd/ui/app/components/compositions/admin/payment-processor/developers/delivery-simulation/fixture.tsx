"use client"
import { Composition } from "./index"
import { useState } from "react"
import { Button } from "@/components/ui/button"
import { Choice } from "@/components/blocks/admin/surfaces"
import { Stack } from "@/components/layout"
import type { CatalogRecord } from "@/components/compositions/admin/record-regions"
export default function Fixture() {
  const [kind, setKind] = useState("payment.captured"),
    [response, setResponse] = useState("200 OK"),
    [runs, setRuns] = useState<CatalogRecord[]>([])
  return (
    <Composition
      config={{
        title: "Run configuration",
        children: (
          <Stack>
            <Choice
              label="Event type"
              options={["payment.captured", "invoice.overdue"]}
              value={kind}
              onChange={setKind}
            />
            <Choice
              label="Simulated response"
              options={["200 OK", "503 Unavailable"]}
              value={response}
              onChange={setResponse}
            />
            <Button
              onClick={() =>
                setRuns([
                  {
                    id: String(runs.length + 1),
                    name: "SIM-" + (runs.length + 1),
                    status: response.startsWith("200") ? "Delivered" : "Failed",
                    facts: [
                      ["Event", kind],
                      ["Response", response],
                    ],
                    description: "Local simulation for " + kind,
                  },
                  ...runs,
                ])
              }
            >
              Run simulation
            </Button>
          </Stack>
        ),
      }}
      results={{
        title: "Delivery attempts",
        identityLabel: "Run",
        records: runs,
      }}
    />
  )
}
