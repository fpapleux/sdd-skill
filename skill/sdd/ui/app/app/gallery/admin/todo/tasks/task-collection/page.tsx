import { ListPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/todo/tasks/task-collection/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <ListPage
      title="Task collection"
      description="Organize personal tasks by due date, importance and completion."
    >
      <GalleryStates subject="task collection">
        <Fixture />
      </GalleryStates>
    </ListPage>
  )
}
