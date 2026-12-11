import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/project-management/issues/activity-led/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Activity-led"
      description="Follow changes to PM-41 in time order and add investigation notes."
    >
      <GalleryStates subject="issues records">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
