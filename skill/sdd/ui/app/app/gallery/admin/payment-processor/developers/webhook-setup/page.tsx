import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/payment-processor/developers/webhook-setup/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Webhook setup"
      description="Inspect test endpoints and choose their subscribed payment events."
    >
      <GalleryStates subject="developers records">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
