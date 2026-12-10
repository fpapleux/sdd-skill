import type { ReactNode } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { Grid, Stack } from "@/components/layout"
import { ProductDetailTabs } from "@/components/blocks/admin/ecommerce/products/product-detail-tabs"
export function Composition({
  media,
  stockMetrics,
  variantLineup,
  activity,
}: {
  media: ReactNode
  stockMetrics: ReactNode
  variantLineup: ReactNode
  activity: ReactNode
}) {
  return (
    <AdminComposition id="ecommerce/product-detail/variant-focused-overview">
      <ProductDetailTabs
        panels={[
          {
            label: "Variant overview",
            content: (
              <Grid columns="two">
                {media}
                <Stack>
                  {stockMetrics}
                  {variantLineup}
                </Stack>
              </Grid>
            ),
          },
          { label: "Activity", content: activity },
        ]}
      />
    </AdminComposition>
  )
}
