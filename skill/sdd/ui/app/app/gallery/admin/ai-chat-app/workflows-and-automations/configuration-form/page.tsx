import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/ai-chat-app/workflows-and-automations/configuration-form/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="configuration form"
      description="Set the trigger and action for an automation."
    >
      <GalleryStates subject="configuration form">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
