import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/workspaces/documents-notes/presentation-studio/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Presentation studio"
      description="Format slides above thumbnails, stage and editable speaker notes."
    >
      <GalleryStates subject="presentation studio">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
