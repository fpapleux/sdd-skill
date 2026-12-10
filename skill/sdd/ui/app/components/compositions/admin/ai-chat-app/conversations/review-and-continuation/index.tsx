"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { Grid, Stack } from "@/components/layout"
import { ArtifactPane } from "@/components/blocks/admin/shared/artifact-pane"
import { VersionReview } from "@/components/blocks/admin/shared/version-and-change-review"
import { Composer } from "@/components/blocks/admin/shared/composer"
import { MessageThread } from "@/components/blocks/admin/shared/message-thread"
export function Composition({
  draft,
  revisions,
  followUp,
  transcript,
}: {
  draft: ComponentProps<typeof ArtifactPane>
  revisions: ComponentProps<typeof VersionReview>
  followUp: ComponentProps<typeof Composer>
  transcript: ComponentProps<typeof MessageThread>
}) {
  return (
    <AdminComposition id="ai-chat-app/conversations/review-and-continuation">
      <Stack>
        <Grid columns="two">
          <ArtifactPane {...draft} />
          <VersionReview {...revisions} />
        </Grid>
        <Composer {...followUp} />
        <MessageThread {...transcript} />
      </Stack>
    </AdminComposition>
  )
}
