import { ListPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/project-management/issues/kanban/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <ListPage
      title="Kanban"
      description="Move issues through delivery stages and monitor board health."
    >
      <GalleryStates subject="issues records">
        <Fixture />
      </GalleryStates>
    </ListPage>
  )
}
