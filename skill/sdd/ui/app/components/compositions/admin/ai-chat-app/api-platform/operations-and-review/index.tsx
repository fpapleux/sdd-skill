"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { AssetLibrary } from "@/components/blocks/admin/shared/asset-library-and-preview"
export function Composition({
  requests,
}: {
  requests: ComponentProps<typeof AssetLibrary>
}) {
  return (
    <AdminComposition id="ai-chat-app/api-platform/operations-and-review">
      <AssetLibrary {...requests} />
    </AdminComposition>
  )
}
