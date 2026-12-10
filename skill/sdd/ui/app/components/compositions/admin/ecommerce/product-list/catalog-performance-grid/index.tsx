import type { ReactNode } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { Grid } from "@/components/layout"
export function Composition({
  kpis,
  filters,
  cards,
}: {
  kpis: ReactNode
  filters: ReactNode
  cards: ReactNode
}) {
  return (
    <AdminComposition id="ecommerce/product-list/catalog-performance-grid">
      {kpis}
      {filters}
      <Grid columns="cards">{cards}</Grid>
    </AdminComposition>
  )
}
