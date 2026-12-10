import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/ecommerce/shipments/shipment-tracking-detail/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
import Link from "next/link"
import { Button } from "@/components/ui/button"
import { shipments } from "@/components/compositions/admin/ecommerce/commerce-data"
import { Badge } from "@/components/ui/badge"
import { RecordHeader } from "@/components/blocks/admin/shared/record-detail-header"
export default async function Page({
  searchParams,
}: {
  searchParams: Promise<{ record?: string }>
}) {
  const { record } = await searchParams
  const item = shipments.find((r) => r.id === record) ?? shipments[2]
  return (
    <DetailPage
      title="Shipment tracking"
      header={
        <RecordHeader
          title={item.id}
          description="Shipment tracking"
          badge={<Badge>{item.stage}</Badge>}
          breadcrumbs={[
            { title: "Admin gallery", href: "/gallery/admin" },
            { title: "Shipment tracking" },
          ]}
          actions={
            <Button
              nativeButton={false}
              render={
                <Link
                  href={
                    "/gallery/admin/ecommerce/shipments/shipping-label-editor?record=" +
                    item.id
                  }
                />
              }
            >
              Edit label
            </Button>
          }
        />
      }
    >
      <GalleryStates subject="shipments">
        <Fixture record={record} />
      </GalleryStates>
    </DetailPage>
  )
}
