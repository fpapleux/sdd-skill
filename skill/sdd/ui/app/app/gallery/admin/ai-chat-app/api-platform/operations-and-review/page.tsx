import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/ai-chat-app/api-platform/operations-and-review/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Operations and review"
      description="Inspect a filtered request list and review its selected payload."
    >
      <GalleryStates subject="operations and review">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
