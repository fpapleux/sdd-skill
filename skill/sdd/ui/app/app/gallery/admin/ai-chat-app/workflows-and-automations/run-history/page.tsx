import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/ai-chat-app/workflows-and-automations/run-history/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="run history"
      description="Review automation runs by status and read their event trails."
    >
      <GalleryStates subject="run history">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
