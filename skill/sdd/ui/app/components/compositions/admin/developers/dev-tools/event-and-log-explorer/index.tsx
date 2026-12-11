"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { Grid, Stack } from "@/components/layout"
import { FilterSidebar } from "@/components/blocks/admin/shared/filter-sidebar"
import { EventTable } from "@/components/compositions/admin/developer-regions"
import { FactPanel } from "@/components/compositions/admin/record-regions"
export function Composition({
  filters,
  events,
  details,
}: {
  filters: ComponentProps<typeof FilterSidebar>
  events: ComponentProps<typeof EventTable>
  details: ComponentProps<typeof FactPanel>
}) {
  return (
    <AdminComposition id="developers/dev-tools/event-and-log-explorer">
      <Grid columns="aside-main">
        <FilterSidebar {...filters} />
        <Stack>
          <EventTable {...events} />
          <FactPanel {...details} />
        </Stack>
      </Grid>
    </AdminComposition>
  )
}
