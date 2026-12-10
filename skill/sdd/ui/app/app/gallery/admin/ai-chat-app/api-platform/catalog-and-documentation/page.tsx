import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/ai-chat-app/api-platform/catalog-and-documentation/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Catalog and documentation"
      description="Compare model capabilities and inspect the selected model reference."
    >
      <GalleryStates subject="catalog and documentation">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
