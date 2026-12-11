"use client"
import { Composition } from "./index"
import { useState } from "react"
export default function Fixture() {
  const [items, setItems] = useState([
    {
      id: "due",
      title: "Outline due today",
      context: "Editorial launch · Review outline",
      read: false,
    },
    {
      id: "sent",
      title: "Brief completed",
      context: "Editorial launch · Send brief",
      read: true,
    },
  ])
  return (
    <Composition
      messages={{
        items,
        onRead: (id) =>
          setItems(items.map((i) => (i.id === id ? { ...i, read: true } : i))),
      }}
    />
  )
}
