import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/workspaces/design-illustration/layered-image-or-illustration-editor/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Layered image or illustration editor"
      description="Edit a layered illustration with tools beside the canvas and appearance inspector."
    >
      <GalleryStates subject="layered image or illustration editor">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
