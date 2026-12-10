import { AuthPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/pages/errors/access-or-missing-page/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <AuthPage
      title="Access or missing page"
      description="Explain an access restriction or missing page and provide a route back."
    >
      <GalleryStates subject="access or missing page">
        <Fixture />
      </GalleryStates>
    </AuthPage>
  )
}
