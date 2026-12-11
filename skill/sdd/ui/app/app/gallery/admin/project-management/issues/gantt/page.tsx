import { ListPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/project-management/issues/gantt/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <ListPage
      title="Gantt"
      description="Compare issue schedules and inspect their dependencies."
    >
      <GalleryStates subject="issues records">
        <Fixture />
      </GalleryStates>
    </ListPage>
  )
}
