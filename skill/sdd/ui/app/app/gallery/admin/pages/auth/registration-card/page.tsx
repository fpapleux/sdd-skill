import { AuthPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/pages/auth/registration-card/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <AuthPage
      title="Registration card"
      description="Create a workspace account with a display name, email and password."
    >
      <GalleryStates subject="registration card">
        <Fixture />
      </GalleryStates>
    </AuthPage>
  )
}
