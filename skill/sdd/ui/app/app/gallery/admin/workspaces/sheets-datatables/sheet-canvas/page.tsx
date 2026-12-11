import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/workspaces/sheets-datatables/sheet-canvas/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Sheet canvas"
      description="Explore workbook values alongside a linked chart and formatting tools."
    >
      <GalleryStates subject="sheet canvas">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
