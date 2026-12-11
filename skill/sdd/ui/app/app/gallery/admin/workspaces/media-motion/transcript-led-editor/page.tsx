import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/workspaces/media-motion/transcript-led-editor/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Transcript-led editor"
      description="Edit spoken passages alongside playback and their timed cues."
    >
      <GalleryStates subject="transcript-led editor">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
