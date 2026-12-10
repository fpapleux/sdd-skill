"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { Grid, Stack } from "@/components/layout"
import { Panel } from "@/components/blocks/admin/surfaces"
import { VersionReview } from "@/components/blocks/admin/shared/version-and-change-review"
import { MessageThread } from "@/components/blocks/admin/shared/message-thread"
import { Composer } from "@/components/blocks/admin/shared/composer"
export function Composition({
  editor,
  revisions,
  transcript,
  prompt,
}: {
  editor: ComponentProps<typeof Panel>
  revisions: ComponentProps<typeof VersionReview>
  transcript: ComponentProps<typeof MessageThread>
  prompt: ComponentProps<typeof Composer>
}) {
  return (
    <AdminComposition id="ai-chat-app/documents-and-research/authoring-workspace">
      <Grid columns="two">
        <Stack>
          <Panel {...editor} />
          <VersionReview {...revisions} />
        </Stack>
        <Stack>
          <MessageThread {...transcript} />
          <Composer {...prompt} />
        </Stack>
      </Grid>
    </AdminComposition>
  )
}
