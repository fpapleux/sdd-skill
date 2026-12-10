import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/ecommerce/customers/customer-record/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
import Link from "next/link"
import { Button } from "@/components/ui/button"
import { customers } from "@/components/compositions/admin/ecommerce/commerce-data"
import { Badge } from "@/components/ui/badge"
import { RecordHeader } from "@/components/blocks/admin/shared/record-detail-header"
export default async function Page({
  searchParams,
}: {
  searchParams: Promise<{ record?: string }>
}) {
  const { record } = await searchParams
  const item = customers.find((r) => r.id === record) ?? customers[0]
  return (
    <DetailPage
      title="Customer record"
      header={
        <RecordHeader
          title={item.name}
          description="Customer record"
          badge={<Badge>{item.segment}</Badge>}
          breadcrumbs={[
            { title: "Admin gallery", href: "/gallery/admin" },
            { title: "Customer record" },
          ]}
          actions={
            <Button
              nativeButton={false}
              render={
                <Link
                  href={
                    "/gallery/admin/ecommerce/customers/customer-editor?record=" +
                    item.id
                  }
                />
              }
            >
              Edit customer
            </Button>
          }
        />
      }
    >
      <GalleryStates subject="customers">
        <Fixture record={record} />
      </GalleryStates>
    </DetailPage>
  )
}
