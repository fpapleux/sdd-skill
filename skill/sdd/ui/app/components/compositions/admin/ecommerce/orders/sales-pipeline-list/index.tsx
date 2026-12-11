"use client"

import type { ComponentProps } from "react"
import { Grid } from "@/components/layout"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { FilterSidebar } from "@/components/blocks/admin/shared/filter-sidebar"
import { Panel } from "@/components/blocks/admin/surfaces"
export function Composition({
  filters,
  records,
}: {
  filters: ComponentProps<typeof FilterSidebar>
  records: ComponentProps<typeof Panel>
}) {
  return (
    <AdminComposition id="ecommerce/orders/sales-pipeline-list">
      <Grid columns="aside-main">
        <FilterSidebar {...filters} />
        <Panel {...records} />
      </Grid>
    </AdminComposition>
  )
}
