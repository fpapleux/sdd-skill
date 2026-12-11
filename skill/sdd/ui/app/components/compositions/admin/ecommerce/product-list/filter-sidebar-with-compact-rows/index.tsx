import type { ReactNode } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { Grid, Stack } from "@/components/layout"
export function Composition({
  filters,
  count,
  rows,
}: {
  filters: ReactNode
  count: ReactNode
  rows: ReactNode
}) {
  return (
    <AdminComposition id="ecommerce/product-list/filter-sidebar-with-compact-rows">
      <Grid columns="aside-main">
        {filters}
        <Stack>
          {count}
          {rows}
        </Stack>
      </Grid>
    </AdminComposition>
  )
}
