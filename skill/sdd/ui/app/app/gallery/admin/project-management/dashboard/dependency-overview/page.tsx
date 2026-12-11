import { DashboardPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/project-management/dashboard/dependency-overview/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DashboardPage
      title="Dependency overview"
      description="Trace the critical path and inspect work that needs attention."
    >
      <GalleryStates subject="dashboard records">
        <Fixture />
      </GalleryStates>
    </DashboardPage>
  )
}
