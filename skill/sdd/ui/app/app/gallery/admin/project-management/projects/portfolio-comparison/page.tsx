import { ListPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/project-management/projects/portfolio-comparison/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <ListPage
      title="Portfolio comparison"
      description="Compare project delivery across compact rows."
    >
      <GalleryStates subject="projects records">
        <Fixture />
      </GalleryStates>
    </ListPage>
  )
}
