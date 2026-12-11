import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/ai-chat-app/conversations/conversation/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Conversation"
      description="Continue a transcript with a follow-up prompt."
    >
      <GalleryStates subject="conversation">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
