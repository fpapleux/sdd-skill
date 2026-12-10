"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { Panel } from "@/components/blocks/admin/surfaces"
export function Composition({
  trigger,
  action,
  save,
}: {
  trigger: ComponentProps<typeof Panel>
  action: ComponentProps<typeof Panel>
  save: ComponentProps<typeof Panel>
}) {
  return (
    <AdminComposition id="ai-chat-app/workflows-and-automations/configuration-form">
      <Panel {...trigger} />
      <Panel {...action} />
      <Panel {...save} />
    </AdminComposition>
  )
}
