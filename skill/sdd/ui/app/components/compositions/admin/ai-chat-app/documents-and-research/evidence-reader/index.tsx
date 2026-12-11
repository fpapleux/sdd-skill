"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { Grid, Stack } from "@/components/layout"
import { MessageThread } from "@/components/blocks/admin/shared/message-thread"
import { Composer } from "@/components/blocks/admin/shared/composer"
import { Panel } from "@/components/blocks/admin/surfaces"
export function Composition({
  transcript,
  prompt,
  source,
}: {
  transcript: ComponentProps<typeof MessageThread>
  prompt: ComponentProps<typeof Composer>
  source: ComponentProps<typeof Panel>
}) {
  return (
    <AdminComposition id="ai-chat-app/documents-and-research/evidence-reader">
      <Grid columns="two">
        <Stack>
          <MessageThread {...transcript} />
          <Composer {...prompt} />
        </Stack>
        <Panel {...source} />
      </Grid>
    </AdminComposition>
  )
}
