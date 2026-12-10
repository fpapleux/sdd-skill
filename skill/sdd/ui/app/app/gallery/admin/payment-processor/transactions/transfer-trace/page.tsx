import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/payment-processor/transactions/transfer-trace/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Transfer trace"
      description="Trace a bank transfer between accounts and inspect payload checks."
    >
      <GalleryStates subject="transactions records">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
