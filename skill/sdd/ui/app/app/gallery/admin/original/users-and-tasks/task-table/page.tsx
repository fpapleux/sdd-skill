import { ListPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/original/users-and-tasks/task-table/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <ListPage
      title="Task table"
      description="Compare assignments by status, priority and owner."
    >
      <GalleryStates subject="task table">
        <Fixture />
      </GalleryStates>
    </ListPage>
  )
}
