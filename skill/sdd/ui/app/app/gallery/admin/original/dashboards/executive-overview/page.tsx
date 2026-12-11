import { DashboardPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/original/dashboards/executive-overview/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DashboardPage
      title="Executive overview"
      description="Review organizational performance and trends across teams."
    >
      <GalleryStates subject="executive overview">
        <Fixture />
      </GalleryStates>
    </DashboardPage>
  )
}
