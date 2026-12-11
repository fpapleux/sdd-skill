"use client"
import { Composition } from "./index"
import { useState } from "react"
import { Button } from "@/components/ui/button"
import { Choice } from "@/components/blocks/admin/surfaces"
export default function Fixture() {
  const [trigger, setTrigger] = useState("New document")
  const [action, setAction] = useState("Request review")
  const [saved, save] = useState("")

  return (
    <Composition
      trigger={{
        title: "Trigger",
        children: (
          <Choice
            label="Start when"
            options={["New document", "Document revised"]}
            value={trigger}
            onChange={setTrigger}
          />
        ),
      }}
      action={{
        title: "Action",
        children: (
          <Choice
            label="Then"
            options={["Request review", "Create summary"]}
            value={action}
            onChange={setAction}
          />
        ),
      }}
      save={{
        title: "Configuration",
        children: (
          <>
            <Button onClick={() => save(trigger + " → " + action)}>
              Save configuration
            </Button>
            <p role="status">{saved}</p>
          </>
        ),
      }}
    />
  )
}
