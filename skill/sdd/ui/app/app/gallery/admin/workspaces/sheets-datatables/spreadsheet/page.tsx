import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/workspaces/sheets-datatables/spreadsheet/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Spreadsheet"
      description="Edit workbook data from the ribbon, cell bar and sheet tabs."
    >
      <GalleryStates subject="spreadsheet">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
