import { ListPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/project-management/issues/issue-list-or-spreadsheet/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <ListPage
      title="Issue list or spreadsheet"
      description="Scan issue fields, sort by due date and inspect ownership."
    >
      <GalleryStates subject="issues records">
        <Fixture />
      </GalleryStates>
    </ListPage>
  )
}
