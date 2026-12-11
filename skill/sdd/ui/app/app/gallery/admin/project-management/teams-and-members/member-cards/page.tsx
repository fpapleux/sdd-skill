import { ListPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/project-management/teams-and-members/member-cards/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <ListPage
      title="Member cards"
      description="Browse individual members by team, role and availability."
    >
      <GalleryStates subject="teams and members records">
        <Fixture />
      </GalleryStates>
    </ListPage>
  )
}
