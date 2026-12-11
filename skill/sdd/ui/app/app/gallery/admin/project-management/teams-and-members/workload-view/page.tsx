import { DashboardPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/project-management/teams-and-members/workload-view/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DashboardPage
      title="Workload view"
      description="Compare team capacity with assigned tasks for each member."
    >
      <GalleryStates subject="teams and members records">
        <Fixture />
      </GalleryStates>
    </DashboardPage>
  )
}
