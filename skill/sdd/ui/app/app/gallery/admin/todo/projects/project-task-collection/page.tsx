import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/todo/projects/project-task-collection/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Project task collection"
      description="Review the editorial project and complete its active tasks."
    >
      <GalleryStates subject="project task collection">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
