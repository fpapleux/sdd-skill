"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { AssetLibrary } from "@/components/blocks/admin/shared/asset-library-and-preview"
export function Composition({
  library,
}: {
  library: ComponentProps<typeof AssetLibrary>
}) {
  return (
    <AdminComposition id="ai-chat-app/documents-and-research/library">
      <AssetLibrary {...library} />
    </AdminComposition>
  )
}
