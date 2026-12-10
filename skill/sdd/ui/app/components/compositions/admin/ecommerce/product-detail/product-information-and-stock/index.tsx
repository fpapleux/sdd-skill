import type { ReactNode } from "react"
import {
  AdminComposition,
  AdminDataSlot,
  AdminStateFeedback,
} from "@/components/compositions/admin/composition"
import { Grid, Stack } from "@/components/layout"
import { Card, CardHeader, CardContent, CardTitle } from "@/components/ui/card"
import { Skeleton } from "@/components/ui/skeleton"
import { ProductDetailTabs } from "@/components/blocks/admin/ecommerce/products/product-detail-tabs"
function InformationState() {
  return (
    <Card>
      <CardContent>
        <AdminStateFeedback />
      </CardContent>
    </Card>
  )
}
export function Composition({
  media,
  information,
  stockSummary,
  locations,
  activity,
}: {
  media: ReactNode
  information: ReactNode
  stockSummary: ReactNode
  locations: ReactNode
  activity: ReactNode
}) {
  return (
    <AdminComposition
      stateSlots
      id="ecommerce/product-detail/product-information-and-stock"
    >
      <ProductDetailTabs
        panels={[
          {
            label: "General information",
            content: (
              <Grid columns="main-aside">
                <Stack>
                  <AdminDataSlot
                    placeholder={<Skeleton className="aspect-video w-full" />}
                  >
                    {media}
                  </AdminDataSlot>
                  <AdminDataSlot placeholder={<InformationState />}>
                    {information}
                  </AdminDataSlot>
                </Stack>
                <Card>
                  <CardHeader>
                    <CardTitle>Stock by location</CardTitle>
                  </CardHeader>
                  <CardContent>
                    <Stack>
                      <Card>
                        <CardContent>
                          <AdminDataSlot>{stockSummary}</AdminDataSlot>
                        </CardContent>
                      </Card>
                      <AdminDataSlot>{locations}</AdminDataSlot>
                    </Stack>
                  </CardContent>
                </Card>
              </Grid>
            ),
          },
          {
            label: "Activity",
            content: (
              <AdminDataSlot placeholder={<InformationState />}>
                {activity}
              </AdminDataSlot>
            ),
          },
        ]}
      />
    </AdminComposition>
  )
}
