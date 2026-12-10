import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/workspaces/design-illustration/interface-or-layout-editor/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Interface or layout editor"
      description="Select an artboard element and edit its layout properties beside the stage."
    >
      <GalleryStates subject="interface or layout editor">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
