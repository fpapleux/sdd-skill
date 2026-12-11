"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { PreferenceGroup } from "@/components/blocks/admin/settings/preference-group"
export function Composition({
  preferences,
}: {
  preferences: ComponentProps<typeof PreferenceGroup>
}) {
  return (
    <AdminComposition id="todo/manage/settings">
      <PreferenceGroup {...preferences} />
    </AdminComposition>
  )
}
