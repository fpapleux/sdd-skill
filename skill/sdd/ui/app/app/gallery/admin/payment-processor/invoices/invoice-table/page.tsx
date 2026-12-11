import { ListPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/payment-processor/invoices/invoice-table/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <ListPage
      title="Invoice table"
      description="Scan invoice numbers, customer balances, due dates and payment status."
    >
      <GalleryStates subject="invoices records">
        <Fixture />
      </GalleryStates>
    </ListPage>
  )
}
