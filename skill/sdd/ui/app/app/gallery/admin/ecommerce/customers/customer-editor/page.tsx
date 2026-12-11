import { FormPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/ecommerce/customers/customer-editor/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default async function Page({
  searchParams,
}: {
  searchParams: Promise<{ record?: string }>
}) {
  const { record } = await searchParams
  return (
    <FormPage title="Edit customer">
      <GalleryStates subject="customers">
        <Fixture record={record} />
      </GalleryStates>
    </FormPage>
  )
}
