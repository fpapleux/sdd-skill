"use client"
import { Composition } from "./index"
import { useState } from "react"
export default function Fixture() {
  const [message, save] = useState("")
  return (
    <Composition
      access={{
        mode: "register",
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
          if (!String(data.get("displayName") ?? "").trim())
            errors.displayName = "Enter a display name"
          if (!data.get("password")) errors.password = "Enter your password"
          if (Object.keys(errors).length) {
            save("")
            return { errors }
          }
          save("Created local account for " + email)
          return { ok: true }
        },
      }}
    />
  )
}
