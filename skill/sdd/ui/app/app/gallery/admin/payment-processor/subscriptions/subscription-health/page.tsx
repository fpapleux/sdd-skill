import { DashboardPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/payment-processor/subscriptions/subscription-health/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DashboardPage
      title="Subscription health"
      description="Spot past-due subscriptions and inspect upcoming renewals."
    >
      <GalleryStates subject="subscriptions records">
        <Fixture />
      </GalleryStates>
    </DashboardPage>
  )
}
