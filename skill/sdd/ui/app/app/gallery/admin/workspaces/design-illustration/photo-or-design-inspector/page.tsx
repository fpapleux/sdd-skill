import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/workspaces/design-illustration/photo-or-design-inspector/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Photo or design inspector"
      description="Apply tonal presets and exposure adjustments beside the visible preview."
    >
      <GalleryStates subject="photo or design inspector">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
