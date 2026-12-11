"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { Grid } from "@/components/layout"
import { Panel } from "@/components/blocks/admin/surfaces"
export function Composition({
  brief,
  plan,
}: {
  brief: ComponentProps<typeof Panel>
  plan: ComponentProps<typeof Panel>
}) {
  return (
    <AdminComposition id="ai-chat-app/documents-and-research/research-brief">
      <Grid columns="two">
        <Panel {...brief} />
        <Panel {...plan} />
      </Grid>
    </AdminComposition>
  )
}
