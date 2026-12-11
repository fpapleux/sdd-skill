import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/developers/dev-tools/event-and-log-explorer/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Event and log explorer"
      description="Filter developer events and inspect selected event details."
    >
      <GalleryStates subject="event and log explorer">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
