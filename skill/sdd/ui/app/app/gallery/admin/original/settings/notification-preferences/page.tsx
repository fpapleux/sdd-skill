import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/original/settings/notification-preferences/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Notification preferences"
      description="Manage workspace notification channels."
    >
      <GalleryStates subject="notification preferences">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
