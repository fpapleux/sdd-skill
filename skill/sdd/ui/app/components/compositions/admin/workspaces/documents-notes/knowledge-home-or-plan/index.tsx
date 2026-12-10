"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { Stack } from "@/components/layout"
import { Panel } from "@/components/blocks/admin/surfaces"
import { Milestones } from "@/components/blocks/admin/shared/progress-milestones"
export function Composition({
  recent,
  plan,
  milestones,
}: {
  recent: ComponentProps<typeof Panel>
  plan: ComponentProps<typeof Panel>
  milestones: ComponentProps<typeof Milestones>
}) {
  return (
    <AdminComposition id="workspaces/documents-notes/knowledge-home-or-plan">
      <Stack>
        <Panel {...recent} />
        <Panel {...plan} />
        <Milestones {...milestones} />
      </Stack>
    </AdminComposition>
  )
}
