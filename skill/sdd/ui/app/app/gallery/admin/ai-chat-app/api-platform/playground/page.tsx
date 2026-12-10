import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/ai-chat-app/api-platform/playground/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Playground"
      description="Try a configured input beside the local output preview."
    >
      <GalleryStates subject="playground">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
