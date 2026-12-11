import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/payment-processor/customers/client-portfolio/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Client portfolio"
      description="Review client engagements with their billing terms and project payments."
    >
      <GalleryStates subject="customers records">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
