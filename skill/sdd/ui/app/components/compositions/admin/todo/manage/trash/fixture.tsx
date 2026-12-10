"use client"
import { Composition } from "./index"
import { useState } from "react"
export default function Fixture() {
  const [items, setItems] = useState([
    {
      id: "notes",
      title: "Review meeting notes",
      removed: "Deleted yesterday",
    },
    { id: "proof", title: "Request proof", removed: "Deleted today" },
  ])
  return (
    <Composition
      trash={{
        items,
        onRestore: (id) => setItems(items.filter((i) => i.id !== id)),
      }}
    />
  )
}
