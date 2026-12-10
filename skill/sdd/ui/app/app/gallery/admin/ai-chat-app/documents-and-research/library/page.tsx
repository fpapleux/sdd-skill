import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/ai-chat-app/documents-and-research/library/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Library"
      description="Search the document library and read the selected item."
    >
      <GalleryStates subject="library">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
