import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/payment-processor/customers/enterprise-account/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Enterprise account"
      description="Review organization-wide billing and related cost centers."
    >
      <GalleryStates subject="customers records">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
