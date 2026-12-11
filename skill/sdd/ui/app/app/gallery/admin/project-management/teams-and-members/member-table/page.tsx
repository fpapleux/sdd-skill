import { ListPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/project-management/teams-and-members/member-table/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <ListPage
      title="Member table"
      description="Filter and compare member assignments in a compact directory."
    >
      <GalleryStates subject="teams and members records">
        <Fixture />
      </GalleryStates>
    </ListPage>
  )
}
