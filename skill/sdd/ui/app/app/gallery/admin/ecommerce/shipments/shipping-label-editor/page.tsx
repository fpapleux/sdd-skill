import { FormPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/ecommerce/shipments/shipping-label-editor/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default async function Page({
  searchParams,
}: {
  searchParams: Promise<{ record?: string }>
}) {
  const { record } = await searchParams
  return (
    <FormPage title="Shipping label">
      <GalleryStates subject="shipments">
        <Fixture record={record} />
      </GalleryStates>
    </FormPage>
  )
}
