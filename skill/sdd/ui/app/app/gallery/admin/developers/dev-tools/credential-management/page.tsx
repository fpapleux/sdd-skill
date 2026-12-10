import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/developers/dev-tools/credential-management/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Credential management"
      description="Manage API versions and masked keys for an environment."
    >
      <GalleryStates subject="credential management">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
