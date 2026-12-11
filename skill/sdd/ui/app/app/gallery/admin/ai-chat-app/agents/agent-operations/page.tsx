import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/ai-chat-app/agents/agent-operations/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Agent operations"
      description="Inspect execution activity, its selected trace and event timeline."
    >
      <GalleryStates subject="agent operations">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
