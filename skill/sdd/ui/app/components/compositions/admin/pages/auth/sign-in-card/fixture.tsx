"use client"
import { Composition } from "./index"
import { useState } from "react"
export default function Fixture() {
  const [message, save] = useState("")
  return (
    <Composition
      access={{
        mode: "sign-in",
        feedback: message,
        links: [
          {
            label: "Forgot password?",
            href: "/gallery/admin/pages/auth/recovery-card",
          },
          {
            label: "Create an account",
            href: "/gallery/admin/pages/auth/registration-card",
          },
        ],
        action: async (_, data) => {
          const email = String(data.get("email") ?? "").trim()
          const errors: Record<string, string> = {}
          if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email))
            errors.email = "Enter a valid email address"
          if (!data.get("password")) errors.password = "Enter your password"
          if (Object.keys(errors).length) {
            save("")
            return { errors }
          }
          save("Signed in locally as " + email)
          return { ok: true }
        },
      }}
    />
  )
}
