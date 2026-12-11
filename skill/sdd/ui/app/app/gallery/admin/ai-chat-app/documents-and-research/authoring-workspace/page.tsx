import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/ai-chat-app/documents-and-research/authoring-workspace/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Authoring workspace"
      description="Write with conversation context and review draft versions."
    >
      <GalleryStates subject="authoring workspace">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
