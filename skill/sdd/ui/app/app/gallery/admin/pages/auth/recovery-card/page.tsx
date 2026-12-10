import { AuthPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/pages/auth/recovery-card/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <AuthPage
      title="Recovery card"
      description="Enter the email address associated with your account to request recovery."
    >
      <GalleryStates subject="recovery card">
        <Fixture />
      </GalleryStates>
    </AuthPage>
  )
}
