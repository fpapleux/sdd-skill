import { AuthPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/pages/auth/sign-in-card/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <AuthPage
      title="Sign-in card"
      description="Enter your email and password to access the workspace."
    >
      <GalleryStates subject="sign-in card">
        <Fixture />
      </GalleryStates>
    </AuthPage>
  )
}
