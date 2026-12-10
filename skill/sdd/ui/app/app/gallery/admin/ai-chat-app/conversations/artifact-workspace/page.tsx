import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/ai-chat-app/conversations/artifact-workspace/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Artifact workspace"
      description="Work on a document alongside the conversation."
    >
      <GalleryStates subject="artifact workspace">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
