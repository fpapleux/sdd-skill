"use client"

import type { ComponentProps } from "react"
import { Grid } from "@/components/layout"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { DetailNavigation } from "@/components/blocks/admin/shared/detail-navigation"
import { CustomerDetails } from "@/components/blocks/admin/ecommerce/customers/customer-details-panel"
export function Composition({
  history,
  account,
}: {
  history: ComponentProps<typeof DetailNavigation>
  account: ComponentProps<typeof CustomerDetails>
}) {
  return (
    <AdminComposition id="ecommerce/customers/customer-record">
      <Grid columns="main-aside">
        <DetailNavigation {...history} />
        <CustomerDetails {...account} />
      </Grid>
    </AdminComposition>
  )
}
