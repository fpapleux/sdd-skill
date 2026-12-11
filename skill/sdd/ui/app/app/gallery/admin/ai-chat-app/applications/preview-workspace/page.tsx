import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/ai-chat-app/applications/preview-workspace/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Preview workspace"
      description="Preview mobile content beside its copy controls."
    >
      <GalleryStates subject="preview workspace">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
