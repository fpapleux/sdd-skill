import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/ai-chat-app/conversations/execution-conversation/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Execution conversation"
      description="Review tool results and approvals inline before queuing a follow-up."
    >
      <GalleryStates subject="execution conversation">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
