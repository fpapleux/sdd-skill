import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/ai-chat-app/agents/agent-canvas/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Agent canvas"
      description="Explore the agent relationship graph and edit its selected node."
    >
      <GalleryStates subject="agent canvas">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
