import { DashboardPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/project-management/dashboard/program-overview/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DashboardPage
      title="Program overview"
      description="See how dated work aligns with the current project milestone."
    >
      <GalleryStates subject="dashboard records">
        <Fixture />
      </GalleryStates>
    </DashboardPage>
  )
}
