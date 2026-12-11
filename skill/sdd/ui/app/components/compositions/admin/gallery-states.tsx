"use client"

import { useState, type ReactNode } from "react"
import { Button } from "@/components/ui/button"
import { Choice } from "@/components/blocks/admin/surfaces"
import { AdminViewState } from "@/components/compositions/admin/composition"

export function GalleryStates({
  children,
  subject,
}: {
  children: ReactNode
  subject: string
}) {
  const [state, setState] = useState<"ready" | "loading" | "empty" | "error">(
    "ready"
  )
  return (
    <div className="grid gap-4">
      <div className="max-w-40">
        <Choice
          label="Preview state"
          options={["ready", "loading", "empty", "error"]}
          value={state}
          onChange={(v) => setState(v as typeof state)}
        />
      </div>
      <AdminViewState
        status={state}
        empty={{
          title: "No " + subject,
          description: "There are no records to show.",
        }}
        error={{
          description: "Could not load " + subject + ".",
          action: <Button onClick={() => setState("ready")}>Try again</Button>,
        }}
      >
        {children}
      </AdminViewState>
    </div>
  )
}
