import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/ecommerce/orders/fulfillment-tracking/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
import Link from "next/link"
import { Button } from "@/components/ui/button"
import { orders } from "@/components/compositions/admin/ecommerce/commerce-data"
import { Badge } from "@/components/ui/badge"
import { RecordHeader } from "@/components/blocks/admin/shared/record-detail-header"
export default async function Page({
  searchParams,
}: {
  searchParams: Promise<{ record?: string }>
}) {
  const { record } = await searchParams
  const item = orders.find((r) => r.id === record) ?? orders[0]
  return (
    <DetailPage
      title="Fulfillment tracking"
      header={
        <RecordHeader
          title={item.id}
          description="Fulfillment tracking"
          badge={<Badge>{item.stage}</Badge>}
          breadcrumbs={[
            { title: "Admin gallery", href: "/gallery/admin" },
            { title: "Fulfillment tracking" },
          ]}
          actions={
            <Button
              nativeButton={false}
              render={
                <Link
                  href={
                    "/gallery/admin/ecommerce/orders/order-editor?record=" +
                    item.id
                  }
                />
              }
            >
              Create order
            </Button>
          }
        />
      }
    >
      <GalleryStates subject="orders">
        <Fixture record={record} />
      </GalleryStates>
    </DetailPage>
  )
}
