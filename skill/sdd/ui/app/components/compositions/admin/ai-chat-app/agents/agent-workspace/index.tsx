"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { Panel } from "@/components/blocks/admin/surfaces"
import { DetailNavigation } from "@/components/blocks/admin/shared/detail-navigation"
export function Composition({
  identity,
  settings,
  activity,
}: {
  identity: ComponentProps<typeof Panel>
  settings: ComponentProps<typeof DetailNavigation>
  activity: ComponentProps<typeof Panel>
}) {
  return (
    <AdminComposition id="ai-chat-app/agents/agent-workspace">
      <Panel {...identity} />
      <DetailNavigation {...settings} />
      <Panel {...activity} />
    </AdminComposition>
  )
}
