import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/workspaces/documents-notes/notebook-and-knowledge-workspace/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Notebook and knowledge workspace"
      description="Navigate a notebook beside its writing surface and linked pages."
    >
      <GalleryStates subject="notebook and knowledge workspace">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
