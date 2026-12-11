import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/ai-chat-app/composers/general-composer/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="General composer"
      description="Start a conversation with a model and optional context."
    >
      <GalleryStates subject="general composer">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
