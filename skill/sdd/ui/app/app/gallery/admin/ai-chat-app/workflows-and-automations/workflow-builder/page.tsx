import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/ai-chat-app/workflows-and-automations/workflow-builder/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Workflow builder"
      description="Configure a workflow step while its ordered workspace stays visible."
    >
      <GalleryStates subject="workflow builder">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
