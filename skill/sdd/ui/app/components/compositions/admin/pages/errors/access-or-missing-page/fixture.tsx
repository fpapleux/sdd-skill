"use client"
import { Composition } from "./index"
import { useState } from "react"
import { Choice } from "@/components/blocks/admin/surfaces"
export default function Fixture() {
  const states = {
    "401": {
      code: 401,
      title: "Sign-in required",
      description: "Sign in to open this workspace.",
      action: {
        label: "Sign in",
        href: "/gallery/admin/pages/auth/sign-in-card",
      },
    },
    "403": {
      code: 403,
      title: "Access restricted",
      description: "Your account does not have access to this page.",
      action: { label: "Return to gallery", href: "/gallery/admin" },
    },
    "404": {
      code: 404,
      title: "Page missing",
      description: "The requested page could not be found.",
      action: { label: "Return to gallery", href: "/gallery/admin" },
    },
  } as const
  const [code, select] = useState<keyof typeof states>("404")
  return (
    <Composition
      example={{
        title: "Example response",
        children: (
          <Choice
            label="Page status"
            options={["404", "401", "403"]}
            value={code}
            onChange={(v) => {
              select(v as keyof typeof states)
            }}
          />
        ),
      }}
      recovery={{ ...states[code] }}
    />
  )
}
