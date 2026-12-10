import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/ai-chat-app/agents/agent-workspace/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Agent workspace"
      description="Review an agent’s availability, configuration and recent activity."
    >
      <GalleryStates subject="agent workspace">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
