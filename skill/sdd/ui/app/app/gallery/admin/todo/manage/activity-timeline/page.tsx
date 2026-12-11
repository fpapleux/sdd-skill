import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/todo/manage/activity-timeline/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="activity timeline"
      description="Read task changes in chronological order."
    >
      <GalleryStates subject="activity timeline">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
