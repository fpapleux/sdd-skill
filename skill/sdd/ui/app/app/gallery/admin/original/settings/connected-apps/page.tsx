import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/original/settings/connected-apps/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Connected apps"
      description="Review linked applications and change their connections."
    >
      <GalleryStates subject="connected apps">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
