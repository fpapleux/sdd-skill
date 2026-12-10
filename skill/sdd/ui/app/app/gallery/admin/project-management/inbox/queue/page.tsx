import { ListPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/project-management/inbox/queue/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <ListPage
      title="Queue"
      description="Triage incoming project notifications by sender and unread state."
    >
      <GalleryStates subject="inbox records">
        <Fixture />
      </GalleryStates>
    </ListPage>
  )
}
