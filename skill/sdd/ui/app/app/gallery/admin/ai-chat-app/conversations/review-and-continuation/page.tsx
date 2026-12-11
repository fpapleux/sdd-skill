import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/ai-chat-app/conversations/review-and-continuation/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Review and continuation"
      description="Review versions at the affected draft and continue from the selected text."
    >
      <GalleryStates subject="review and continuation">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
