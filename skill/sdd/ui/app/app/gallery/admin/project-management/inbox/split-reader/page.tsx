import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/project-management/inbox/split-reader/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Split reader"
      description="Read and triage messages while keeping the inbox visible."
    >
      <GalleryStates subject="inbox records">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
