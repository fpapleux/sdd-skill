import { ListPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/project-management/projects/portfolio-list/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <ListPage
      title="Portfolio list"
      description="Browse project ownership, target dates and delivery progress."
    >
      <GalleryStates subject="projects records">
        <Fixture />
      </GalleryStates>
    </ListPage>
  )
}
