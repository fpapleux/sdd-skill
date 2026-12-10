"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { Stack } from "@/components/layout"
import { Panel } from "@/components/blocks/admin/surfaces"
import { StatusRecoveryCard } from "@/components/blocks/admin/shared/status-and-recovery-card"
export function Composition({
  example,
  recovery,
}: {
  example: ComponentProps<typeof Panel>
  recovery: ComponentProps<typeof StatusRecoveryCard>
}) {
  return (
    <AdminComposition id="pages/errors/service-failure-or-maintenance">
      <Stack>
        <Panel {...example} />
        <StatusRecoveryCard {...recovery} />
      </Stack>
    </AdminComposition>
  )
}
