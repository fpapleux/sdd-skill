import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/ai-chat-app/documents-and-research/research-brief/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Research brief"
      description="Write a research brief beside its ordered plan."
    >
      <GalleryStates subject="research brief">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
