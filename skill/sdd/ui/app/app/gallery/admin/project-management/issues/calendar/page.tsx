import { ListPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/project-management/issues/calendar/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <ListPage
      title="Calendar"
      description="Find scheduled issues by date across a working week."
    >
      <GalleryStates subject="issues records">
        <Fixture />
      </GalleryStates>
    </ListPage>
  )
}
