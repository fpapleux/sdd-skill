import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/project-management/inbox/email-reader/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Email reader"
      description="Read the pilot review email and reply in its conversation thread."
    >
      <GalleryStates subject="inbox records">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
