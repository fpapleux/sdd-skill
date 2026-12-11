import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/workspaces/3d-materials/scene-assembly/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Scene assembly"
      description="Arrange world assets around the viewport with material settings and an animation timeline."
    >
      <GalleryStates subject="scene assembly">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
