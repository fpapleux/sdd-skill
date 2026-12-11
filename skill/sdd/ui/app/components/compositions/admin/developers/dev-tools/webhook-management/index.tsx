"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { Stack } from "@/components/layout"
import { Panel } from "@/components/blocks/admin/surfaces"
import { EndpointTable } from "@/components/compositions/admin/developer-regions"
export function Composition({
  events,
  endpoints,
}: {
  events: ComponentProps<typeof Panel>
  endpoints: ComponentProps<typeof EndpointTable>
}) {
  return (
    <AdminComposition id="developers/dev-tools/webhook-management">
      <Stack>
        <Panel {...events} />
        <EndpointTable {...endpoints} />
      </Stack>
    </AdminComposition>
  )
}
