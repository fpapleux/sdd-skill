import { AuthPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/pages/errors/service-failure-or-maintenance/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <AuthPage
      title="Service failure or maintenance"
      description="Review service interruptions and run the appropriate recovery action."
    >
      <GalleryStates subject="service failure or maintenance">
        <Fixture />
      </GalleryStates>
    </AuthPage>
  )
}
