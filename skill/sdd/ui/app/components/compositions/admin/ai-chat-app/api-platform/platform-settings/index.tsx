"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { DetailNavigation } from "@/components/blocks/admin/shared/detail-navigation"
export function Composition({
  settings,
}: {
  settings: ComponentProps<typeof DetailNavigation>
}) {
  return (
    <AdminComposition id="ai-chat-app/api-platform/platform-settings">
      <DetailNavigation {...settings} />
    </AdminComposition>
  )
}
