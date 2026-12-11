import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/workspaces/documents-notes/document-review/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Document review"
      description="Review a document passage and record a decision beside it."
    >
      <GalleryStates subject="document review">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
