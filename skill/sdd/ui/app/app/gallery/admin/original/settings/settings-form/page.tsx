import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/original/settings/settings-form/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Settings form"
      description="Manage workspace identity and locale from a named settings section."
    >
      <GalleryStates subject="settings form">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
