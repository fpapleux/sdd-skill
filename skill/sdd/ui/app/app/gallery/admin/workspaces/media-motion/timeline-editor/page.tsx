import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/workspaces/media-motion/timeline-editor/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Timeline editor"
      description="Edit media selections above the timeline with nearby clip properties."
    >
      <GalleryStates subject="timeline editor">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
