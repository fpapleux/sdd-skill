import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/ai-chat-app/composers/reference-led-composer/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Reference-led composer"
      description="Draft a prompt alongside selected research material."
    >
      <GalleryStates subject="reference-led composer">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
