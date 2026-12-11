import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/todo/manage/notification-center/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="notification center"
      description="Filter task notifications and clear unread messages."
    >
      <GalleryStates subject="notification center">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
