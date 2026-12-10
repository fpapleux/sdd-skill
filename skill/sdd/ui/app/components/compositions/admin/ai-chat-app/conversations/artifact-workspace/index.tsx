"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { Grid, Stack } from "@/components/layout"
import { MessageThread } from "@/components/blocks/admin/shared/message-thread"
import { Composer } from "@/components/blocks/admin/shared/composer"
import { ArtifactPane } from "@/components/blocks/admin/shared/artifact-pane"
export function Composition({
  transcript,
  followUp,
  artifact,
}: {
  transcript: ComponentProps<typeof MessageThread>
  followUp: ComponentProps<typeof Composer>
  artifact: ComponentProps<typeof ArtifactPane>
}) {
  return (
    <AdminComposition id="ai-chat-app/conversations/artifact-workspace">
      <Grid columns="two">
        <Stack>
          <MessageThread {...transcript} />
          <Composer {...followUp} />
        </Stack>
        <ArtifactPane {...artifact} />
      </Grid>
    </AdminComposition>
  )
}
