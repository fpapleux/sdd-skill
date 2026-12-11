import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/ai-chat-app/applications/inspection-or-copilot/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Inspection or copilot"
      description="Inspect a customer record beside contextual observations."
    >
      <GalleryStates subject="inspection or copilot">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
