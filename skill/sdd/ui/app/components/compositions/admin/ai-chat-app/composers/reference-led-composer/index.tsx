"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { Grid, Stack } from "@/components/layout"
import { Panel } from "@/components/blocks/admin/surfaces"
import { Composer } from "@/components/blocks/admin/shared/composer"
import { MessageThread } from "@/components/blocks/admin/shared/message-thread"
export function Composition({
  reference,
  prompt,
  receipt,
}: {
  reference: ComponentProps<typeof Panel>
  prompt: ComponentProps<typeof Composer>
  receipt: ComponentProps<typeof MessageThread>
}) {
  return (
    <AdminComposition id="ai-chat-app/composers/reference-led-composer">
      <Grid columns="aside-main">
        <Panel {...reference} />
        <Stack>
          <Composer {...prompt} />
          <MessageThread {...receipt} />
        </Stack>
      </Grid>
    </AdminComposition>
  )
}
