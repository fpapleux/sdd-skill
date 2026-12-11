import { DashboardPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/developers/dev-tools/usage-overview/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DashboardPage
      title="Usage overview"
      description="Review API traffic and endpoint usage for a selected period."
    >
      <GalleryStates subject="usage overview">
        <Fixture />
      </GalleryStates>
    </DashboardPage>
  )
}
