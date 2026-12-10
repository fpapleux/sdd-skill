import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/workspaces/media-motion/audio-studio/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Audio studio"
      description="Mix source levels and inspect track timing with playback controls."
    >
      <GalleryStates subject="audio studio">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
