import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/project-management/projects/backlog-led-detail/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Backlog-led detail"
      description="Review Field atlas backlog, contributor allocations and time."
    >
      <GalleryStates subject="projects records">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
