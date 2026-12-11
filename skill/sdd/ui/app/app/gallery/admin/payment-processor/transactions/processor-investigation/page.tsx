import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/payment-processor/transactions/processor-investigation/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Processor investigation"
      description="Investigate a captured charge using processor context, risk evidence and notes."
    >
      <GalleryStates subject="transactions records">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
