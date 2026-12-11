import { DashboardPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/payment-processor/invoices/invoice-overview/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DashboardPage
      title="Invoice overview"
      description="Review receivables and overdue exposure above the invoice register."
    >
      <GalleryStates subject="invoices records">
        <Fixture />
      </GalleryStates>
    </DashboardPage>
  )
}
