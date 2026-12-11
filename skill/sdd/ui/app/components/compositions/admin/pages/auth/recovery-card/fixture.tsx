"use client"
import { Composition } from "./index"
import { useState } from "react"
export default function Fixture() {
  const [message, save] = useState("")
  return (
    <Composition
      access={{
        mode: "recover",
        feedback: message,
        links: [
          {
            label: "Return to sign in",
            href: "/gallery/admin/pages/auth/sign-in-card",
          },
        ],
        action: async (_, data) => {
          const email = String(data.get("email") ?? "").trim()
          const errors: Record<string, string> = {}
          if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email))
            errors.email = "Enter a valid email address"
          if (Object.keys(errors).length) {
            save("")
            return { errors }
          }
          save("Preview recovery request for " + email)
          return { ok: true }
        },
      }}
    />
  )
}
