import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/ai-chat-app/agents/agent-editor/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Agent editor"
      description="Edit agent instructions, integrations and skills beside a test surface."
    >
      <GalleryStates subject="agent editor">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
