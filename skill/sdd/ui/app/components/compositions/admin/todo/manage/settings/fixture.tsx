"use client"
import { Composition } from "./index"
import { useState } from "react"
export default function Fixture() {
  const [items, setItems] = useState([
    {
      id: "0",
      label: "Due reminders",
      help: "Notify me when a task is due.",
      enabled: true,
    },
    {
      id: "1",
      label: "Show completed tasks",
      help: "Include completed items in my default list.",
      enabled: false,
    },
  ])
  const [message, save] = useState("")
  return (
    <Composition
      preferences={{
        title: "Task preferences",
        preferences: items,
        onChange: (id, value) =>
          setItems(
            items.map((i) => (i.id === id ? { ...i, enabled: value } : i))
          ),
        onSave: () => save("Preferences saved"),
        feedback: message,
      }}
    />
  )
}
