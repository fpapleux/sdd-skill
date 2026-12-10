"use client"
import { Composition } from "./index"
import { useState } from "react"
export default function Fixture() {
  const [message, save] = useState("")
  return (
    <Composition
      editor={{
        onSave: (t) =>
          save(
            "Saved " +
              t.title +
              " with " +
              t.subtasks.length +
              " subtasks, due " +
              t.due
          ),
      }}
      feedback={{
        title: "Save status",
        children: <span role="status">{message || "Draft"}</span>,
      }}
    />
  )
}
