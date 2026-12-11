import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/workspaces/sheets-datatables/data-workspace/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Data workspace"
      description="Switch a record collection between table, board and roadmap views."
    >
      <GalleryStates subject="data workspace">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
