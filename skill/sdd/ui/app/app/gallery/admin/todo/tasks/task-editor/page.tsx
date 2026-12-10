import { FormPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/todo/tasks/task-editor/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <FormPage
      title="Task editor"
      description="Create a task with a due date and repeatable subtasks."
    >
      <GalleryStates subject="task editor">
        <Fixture />
      </GalleryStates>
    </FormPage>
  )
}
