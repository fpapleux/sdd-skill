"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { Grid, Stack } from "@/components/layout"
import { DetailNavigation } from "@/components/blocks/admin/shared/detail-navigation"
import { Composer } from "@/components/blocks/admin/shared/composer"
import { MessageThread } from "@/components/blocks/admin/shared/message-thread"
export function Composition({
  settings,
  test,
  output,
}: {
  settings: ComponentProps<typeof DetailNavigation>
  test: ComponentProps<typeof Composer>
  output: ComponentProps<typeof MessageThread>
}) {
  return (
    <AdminComposition id="ai-chat-app/agents/agent-editor">
      <Grid columns="two">
        <DetailNavigation {...settings} />
        <Stack>
          <Composer {...test} />
          <MessageThread {...output} />
        </Stack>
      </Grid>
    </AdminComposition>
  )
}
