import { ListPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/project-management/teams-and-members/team-directory/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <ListPage
      title="Team directory"
      description="Select a team to read its roster and each member’s assignment."
    >
      <GalleryStates subject="teams and members records">
        <Fixture />
      </GalleryStates>
    </ListPage>
  )
}
