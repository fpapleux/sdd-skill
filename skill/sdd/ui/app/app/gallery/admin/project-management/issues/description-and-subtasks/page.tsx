import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/project-management/issues/description-and-subtasks/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Description and subtasks"
      description="Read the issue brief, complete subtasks and discuss the result."
    >
      <GalleryStates subject="issues records">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
