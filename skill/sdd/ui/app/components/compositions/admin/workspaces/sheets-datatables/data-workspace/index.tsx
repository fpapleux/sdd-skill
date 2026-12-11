"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { Stack } from "@/components/layout"
import { Panel } from "@/components/blocks/admin/surfaces"
export function Composition({
  controls,
  records,
}: {
  controls: ComponentProps<typeof Panel>
  records: ComponentProps<typeof Panel>
}) {
  return (
    <AdminComposition id="workspaces/sheets-datatables/data-workspace">
      <Stack>
        <Panel {...controls} />
        <Panel {...records} />
      </Stack>
    </AdminComposition>
  )
}
