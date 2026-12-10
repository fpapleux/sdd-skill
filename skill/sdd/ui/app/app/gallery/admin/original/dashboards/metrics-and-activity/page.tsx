import { DashboardPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/original/dashboards/metrics-and-activity/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DashboardPage
      title="Metrics and activity"
      description="Track team volume and inspect recent work."
    >
      <GalleryStates subject="metrics and activity">
        <Fixture />
      </GalleryStates>
    </DashboardPage>
  )
}
