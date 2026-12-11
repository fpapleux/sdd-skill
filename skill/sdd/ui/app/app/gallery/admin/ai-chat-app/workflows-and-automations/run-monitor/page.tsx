import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/ai-chat-app/workflows-and-automations/run-monitor/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Run monitor"
      description="Monitor execution stages alongside the selected trace."
    >
      <GalleryStates subject="run monitor">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
