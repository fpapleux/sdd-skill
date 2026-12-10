import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/ai-chat-app/workflows-and-automations/run-review/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Run review"
      description="Review agent output and make the editorial decision for a run."
    >
      <GalleryStates subject="run review">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
