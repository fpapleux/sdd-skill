import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/workspaces/documents-notes/document-editor/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Document editor"
      description="Write a document with its editing ribbon and section outline."
    >
      <GalleryStates subject="document editor">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
