import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/ai-chat-app/api-platform/platform-settings/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Platform settings"
      description="Manage platform configuration by section."
    >
      <GalleryStates subject="platform settings">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
