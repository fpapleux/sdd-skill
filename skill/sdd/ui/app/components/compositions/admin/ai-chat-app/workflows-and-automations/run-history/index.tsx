"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { DetailNavigation } from "@/components/blocks/admin/shared/detail-navigation"
export function Composition({
  history,
}: {
  history: ComponentProps<typeof DetailNavigation>
}) {
  return (
    <AdminComposition id="ai-chat-app/workflows-and-automations/run-history">
      <DetailNavigation {...history} />
    </AdminComposition>
  )
}
