import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/workspaces/3d-materials/terrain-editing/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Terrain editing"
      description="Choose a terrain layer and apply terrain tools beside the viewport."
    >
      <GalleryStates subject="terrain editing">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
