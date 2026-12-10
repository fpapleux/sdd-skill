import { DashboardPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/project-management/dashboard/personal-workload/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DashboardPage
      title="Personal workload"
      description="Review assigned issues and track time against your current work."
    >
      <GalleryStates subject="dashboard records">
        <Fixture />
      </GalleryStates>
    </DashboardPage>
  )
}
