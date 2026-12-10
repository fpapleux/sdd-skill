import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/developers/dev-tools/webhook-management/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Webhook management"
      description="Inspect webhook endpoints, event subscriptions and delivery state."
    >
      <GalleryStates subject="webhook management">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
