import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/project-management/projects/schedule-led-detail/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Schedule-led detail"
      description="Plan the Field atlas schedule alongside status, contributors and notes."
    >
      <GalleryStates subject="projects records">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
