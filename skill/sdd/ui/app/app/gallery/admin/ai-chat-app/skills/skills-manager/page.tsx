import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/ai-chat-app/skills/skills-manager/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Skills manager"
      description="Manage installed skills and recent additions."
    >
      <GalleryStates subject="skills manager">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
