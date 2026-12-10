import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/ai-chat-app/applications/generation-pipeline/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Generation pipeline"
      description="Review generation input, execution stages and selectable output drafts."
    >
      <GalleryStates subject="generation pipeline">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
