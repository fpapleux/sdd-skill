import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/ai-chat-app/api-platform/usage-and-billing/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Usage and billing"
      description="Compare usage periods and inspect request activity and credits."
    >
      <GalleryStates subject="usage and billing">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
