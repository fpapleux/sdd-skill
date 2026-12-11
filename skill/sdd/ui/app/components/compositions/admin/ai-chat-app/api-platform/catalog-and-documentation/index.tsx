"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { Stack } from "@/components/layout"
import { Panel } from "@/components/blocks/admin/surfaces"
import { DetailNavigation } from "@/components/blocks/admin/shared/detail-navigation"
export function Composition({
  models,
  documentation,
}: {
  models: ComponentProps<typeof Panel>
  documentation: ComponentProps<typeof DetailNavigation>
}) {
  return (
    <AdminComposition id="ai-chat-app/api-platform/catalog-and-documentation">
      <Stack>
        <Panel {...models} />
        <DetailNavigation {...documentation} />
      </Stack>
    </AdminComposition>
  )
}
