import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/ai-chat-app/documents-and-research/evidence-reader/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Evidence reader"
      description="Read source evidence alongside its conversation."
    >
      <GalleryStates subject="evidence reader">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
