"use client"
import { Composition } from "./index"
import { useState } from "react"
export default function Fixture() {
  const [tasks, setTasks] = useState([
    {
      id: "outline",
      title: "Review outline",
      due: "2026-12-10",
      done: false,
      important: true,
      subtasks: [{ id: "refs", title: "Check references", done: false }],
    },
    {
      id: "brief",
      title: "Send brief",
      due: "2026-12-11",
      done: true,
      important: false,
      subtasks: [],
    },
  ])
  return (
    <Composition
      collection={{
        tasks,
        onChange: setTasks,
        today: "2026-12-10",
        week: "2026-12-07",
      }}
    />
  )
}
