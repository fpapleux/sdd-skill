import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/ai-chat-app/composers/task-or-workflow-entry/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Task or workflow entry"
      description="Start from a task mode and editable starter prompt."
    >
      <GalleryStates subject="task or workflow entry">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
