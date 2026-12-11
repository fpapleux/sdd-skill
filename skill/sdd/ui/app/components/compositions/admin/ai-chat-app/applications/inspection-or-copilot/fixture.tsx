"use client"
import { Composition } from "./index"
import { useState } from "react"
import { Button } from "@/components/ui/button"
import { Facts } from "@/components/blocks/admin/surfaces"
export default function Fixture() {
  const [done, setDone] = useState(false)

  return (
    <Composition
      record={{
        title: "Cedar Assembly",
        children: (
          <Facts
            items={[
              ["Account", "CA-104"],
              ["Plan", "Studio"],
              ["Renewal", "12 January"],
            ]}
          />
        ),
      }}
      observation={{
        title: "Copilot observation",
        children: (
          <>
            <p>The renewal contact needs confirmation.</p>
            <Button disabled={done} onClick={() => setDone(true)}>
              {done ? "Observation acknowledged" : "Acknowledge observation"}
            </Button>
          </>
        ),
      }}
    />
  )
}
