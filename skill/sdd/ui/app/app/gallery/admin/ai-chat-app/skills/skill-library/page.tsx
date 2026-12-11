import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/ai-chat-app/skills/skill-library/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Skill library"
      description="Find a skill and read its metadata and instructions."
    >
      <GalleryStates subject="skill library">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
