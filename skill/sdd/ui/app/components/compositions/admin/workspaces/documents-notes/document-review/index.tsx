"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { Grid } from "@/components/layout"
import { Panel } from "@/components/blocks/admin/surfaces"
import { DocumentReview } from "@/components/blocks/admin/shared/document-review-panel"
export function Composition({
  document,
  review,
}: {
  document: ComponentProps<typeof Panel>
  review: ComponentProps<typeof DocumentReview>
}) {
  return (
    <AdminComposition id="workspaces/documents-notes/document-review">
      <Grid columns="main-aside">
        <Panel {...document} />
        <DocumentReview {...review} />
      </Grid>
    </AdminComposition>
  )
}
