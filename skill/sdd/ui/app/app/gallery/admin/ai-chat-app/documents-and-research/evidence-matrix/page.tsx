import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/ai-chat-app/documents-and-research/evidence-matrix/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Evidence matrix"
      description="Compare claims against multiple sources and open a citation."
    >
      <GalleryStates subject="evidence matrix">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
