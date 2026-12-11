import type { ReactNode } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { Grid, Stack } from "@/components/layout"
export function Composition({
  identity,
  media,
  variants,
  pricing,
  settings,
}: {
  identity: ReactNode
  media: ReactNode
  variants: ReactNode
  pricing: ReactNode
  settings: ReactNode
}) {
  return (
    <AdminComposition id="ecommerce/product-edit/grouped-product-editor">
      <Grid columns="main-aside">
        <Stack>
          {identity}
          {media}
          {variants}
        </Stack>
        <Stack>
          {pricing}
          {settings}
        </Stack>
      </Grid>
    </AdminComposition>
  )
}
