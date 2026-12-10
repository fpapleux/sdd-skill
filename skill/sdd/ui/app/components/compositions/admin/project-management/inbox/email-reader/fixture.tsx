"use client"
import { Composition } from "./index"
import { useState } from "react"

export default function Fixture() {
  const [messages, setMessages] = useState([
    {
      id: "first",
      author: "Ana Reed",
      time: "10 December · 10:20",
      text: "Please check the pilot handoff before the planning call. Can we confirm the intake owner?",
    },
  ])
  return (
    <Composition
      header={{
        title: "Pilot review",
        facts: [
          ["From", "Ana Reed · ana@example.test"],
          ["To", "Field systems"],
          ["Subject", "Pilot handoff review"],
        ],
      }}
      thread={{
        title: "Conversation",
        messages,
        onReply: (text) =>
          setMessages([
            ...messages,
            { id: crypto.randomUUID(), author: "You", time: "Just now", text },
          ]),
      }}
    />
  )
}
