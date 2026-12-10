import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/todo/manage/trash/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="trash"
      description="Restore locally deleted tasks before permanent removal."
    >
      <GalleryStates subject="trash">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
