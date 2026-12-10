import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/workspaces/design-illustration/canvas-or-whiteboard/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Canvas or whiteboard"
      description="Place and name notes on an open board with drawing and zoom controls."
    >
      <GalleryStates subject="canvas or whiteboard">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
