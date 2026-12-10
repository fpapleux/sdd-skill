"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { AssetLibrary } from "@/components/blocks/admin/shared/asset-library-and-preview"
export function Composition({
  skills,
}: {
  skills: ComponentProps<typeof AssetLibrary>
}) {
  return (
    <AdminComposition id="ai-chat-app/skills/skill-library">
      <AssetLibrary {...skills} />
    </AdminComposition>
  )
}
