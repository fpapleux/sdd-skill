import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/workspaces/media-motion/review-workspace/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Review workspace"
      description="Review the active clip beside comments and approval with timeline context below."
    >
      <GalleryStates subject="review workspace">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
