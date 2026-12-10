import type { ReactNode } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { Grid } from "@/components/layout"
export function Composition({
  filters,
  cards,
}: {
  filters: ReactNode
  cards: ReactNode
}) {
  return (
    <AdminComposition id="ecommerce/product-list/inventory-card-grid">
      {filters}
      <Grid columns="cards">{cards}</Grid>
    </AdminComposition>
  )
}
