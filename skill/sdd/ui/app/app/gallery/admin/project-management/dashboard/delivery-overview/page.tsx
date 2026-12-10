import { DashboardPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/project-management/dashboard/delivery-overview/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DashboardPage
      title="Delivery overview"
      description="Review sprint health, budget, milestones and current delivery work."
    >
      <GalleryStates subject="dashboard records">
        <Fixture />
      </GalleryStates>
    </DashboardPage>
  )
}
