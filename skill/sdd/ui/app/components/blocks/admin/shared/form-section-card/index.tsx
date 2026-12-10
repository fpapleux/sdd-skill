"use client"

import { type ReactNode } from "react"
import { Panel } from "@/components/blocks/admin/surfaces"

export function FormSection({
  title,
  description,
  children,
}: {
  title: string
  description?: string
  children: ReactNode
}) {
  return (
    <Panel
      id="shared/form-section-card"
      title={title}
      description={description}
    >
      {children}
    </Panel>
  )
}
