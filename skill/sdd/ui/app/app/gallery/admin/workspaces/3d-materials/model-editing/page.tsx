import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/workspaces/3d-materials/model-editing/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Model editing"
      description="Edit a model with object navigation, central viewport and transform inspector."
    >
      <GalleryStates subject="model editing">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
