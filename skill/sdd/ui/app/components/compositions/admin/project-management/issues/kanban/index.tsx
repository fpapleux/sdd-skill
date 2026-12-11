"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { FormSection } from "@/components/blocks/admin/shared/form-section-card"
import { HealthPanel } from "@/components/blocks/admin/shared/activity-and-health-panel"
export function Composition({
  board,
  health,
}: {
  board: ComponentProps<typeof FormSection>
  health: ComponentProps<typeof HealthPanel>
}) {
  return (
    <AdminComposition id="project-management/issues/kanban">
      <FormSection {...board} />
      <HealthPanel {...health} />
    </AdminComposition>
  )
}
