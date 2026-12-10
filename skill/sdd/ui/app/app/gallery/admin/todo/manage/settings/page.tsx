import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/todo/manage/settings/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="settings"
      description="Choose reminder and task display preferences."
    >
      <GalleryStates subject="settings">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
