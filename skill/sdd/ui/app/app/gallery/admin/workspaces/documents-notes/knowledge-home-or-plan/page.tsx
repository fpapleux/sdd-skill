import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/workspaces/documents-notes/knowledge-home-or-plan/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Knowledge home or plan"
      description="Open recent knowledge plans and track their milestones."
    >
      <GalleryStates subject="knowledge home or plan">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
